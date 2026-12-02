// Dependency-free CDP driver for a locally running Electron/Chromium app.
// Node 22+ (global WebSocket + fetch).
//
//   node cdp.mjs targets
//   node cdp.mjs eval "document.title"
//   node cdp.mjs key ctrl+shift+p
//   node cdp.mjs type "Command Name"
//   node cdp.mjs typefile prompts/task.txt      # slow, human-looking typing
//   node cdp.mjs click 700 830
//   node cdp.mjs scroll 220 500 600             # x y deltaY
//
// Set CDP_PORT (default 9222) and CDP_MATCH (substring of target title or URL)
// to pick a target, e.g. CDP_MATCH=extensionId= when the app hosts webviews.
const PORT = process.env.CDP_PORT || "9222";

async function targets() {
  return (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
}

async function connect(url) {
  const ws = new WebSocket(url);
  await new Promise((resolve, reject) => {
    ws.onopen = resolve;
    ws.onerror = () => reject(new Error("websocket failed"));
  });
  let id = 0;
  const pending = new Map();
  ws.onmessage = (event) => {
    const msg = JSON.parse(event.data);
    const entry = msg.id && pending.get(msg.id);
    if (!entry) return;
    pending.delete(msg.id);
    msg.error ? entry.reject(new Error(JSON.stringify(msg.error))) : entry.resolve(msg.result);
  };
  const send = (method, params = {}) =>
    new Promise((resolve, reject) => {
      const messageId = ++id;
      const timer = setTimeout(() => {
        if (pending.has(messageId)) {
          pending.delete(messageId);
          reject(new Error(`timeout: ${method}`));
        }
      }, 30000);
      timer.unref?.();
      pending.set(messageId, {
        resolve: (value) => { clearTimeout(timer); resolve(value); },
        reject: (error) => { clearTimeout(timer); reject(error); },
      });
      ws.send(JSON.stringify({ id: messageId, method, params }));
    });
  return { send, close: () => ws.close() };
}

async function pickTarget() {
  const list = await targets();
  const pages = list.filter((t) => ["page", "webview", "iframe"].includes(t.type));
  const match = process.env.CDP_MATCH || "";
  if (!match) return pages[0];
  const found = pages.find((t) =>
    (t.title || "").toLowerCase().includes(match.toLowerCase()) || (t.url || "").includes(match));
  if (!found) throw new Error(`no target matching ${match}; have ${pages.map((p) => p.title).join(" | ")}`);
  return found;
}

const KEYMAP = { ctrl: 2, alt: 1, shift: 8, meta: 4 };
const CODES = {
  enter: { key: "Enter", code: "Enter", windowsVirtualKeyCode: 13, text: "\r" },
  escape: { key: "Escape", code: "Escape", windowsVirtualKeyCode: 27 },
  tab: { key: "Tab", code: "Tab", windowsVirtualKeyCode: 9 },
  backspace: { key: "Backspace", code: "Backspace", windowsVirtualKeyCode: 8 },
  arrowdown: { key: "ArrowDown", code: "ArrowDown", windowsVirtualKeyCode: 40 },
  arrowup: { key: "ArrowUp", code: "ArrowUp", windowsVirtualKeyCode: 38 },
  arrowleft: { key: "ArrowLeft", code: "ArrowLeft", windowsVirtualKeyCode: 37 },
  arrowright: { key: "ArrowRight", code: "ArrowRight", windowsVirtualKeyCode: 39 },
};

function parseKey(spec) {
  const parts = spec.toLowerCase().split("+");
  const raw = parts.pop();
  let modifiers = 0;
  for (const part of parts) modifiers |= KEYMAP[part] ?? 0;
  if (CODES[raw]) return { ...CODES[raw], modifiers };
  if (raw.length === 1) {
    const upper = raw.toUpperCase();
    return {
      key: raw,
      code: /[a-z]/i.test(raw) ? `Key${upper}` : /[0-9]/.test(raw) ? `Digit${raw}` : raw,
      text: modifiers & (KEYMAP.ctrl | KEYMAP.meta | KEYMAP.alt) ? undefined : raw,
      windowsVirtualKeyCode: upper.charCodeAt(0),
      modifiers,
    };
  }
  throw new Error(`unknown key ${spec}`);
}

const [, , command, ...rest] = process.argv;

try {
  if (command === "targets") {
    for (const t of await targets()) console.log(t.type, "|", t.title, "|", (t.url || "").slice(0, 90));
  } else {
    const target = await pickTarget();
    const { send, close } = await connect(target.webSocketDebuggerUrl);
    await send("Runtime.enable").catch(() => {});
    if (command === "eval") {
      const result = await send("Runtime.evaluate", {
        expression: rest.join(" "), awaitPromise: true, returnByValue: true,
      });
      console.log(JSON.stringify(result.result?.value ?? result, null, 1));
    } else if (command === "type") {
      await send("Input.insertText", { text: rest.join(" ") });
      console.log("typed");
    } else if (command === "typefile") {
      const { readFileSync } = await import("node:fs");
      const text = readFileSync(rest[0], "utf8").trim();
      for (const ch of text) {
        await send("Input.insertText", { text: ch });
        await new Promise((r) => setTimeout(r, 10));
      }
      console.log("typed", text.length, "chars from", rest[0]);
    } else if (command === "key") {
      const key = parseKey(rest[0]);
      await send("Input.dispatchKeyEvent", { type: "rawKeyDown", ...key });
      if (key.text) await send("Input.dispatchKeyEvent", { type: "char", ...key });
      await send("Input.dispatchKeyEvent", { type: "keyUp", ...key });
      console.log("key", rest[0]);
    } else if (command === "click") {
      const x = Number(rest[0]);
      const y = Number(rest[1]);
      await send("Input.dispatchMouseEvent", { type: "mousePressed", x, y, button: "left", clickCount: 1 });
      await send("Input.dispatchMouseEvent", { type: "mouseReleased", x, y, button: "left", clickCount: 1 });
      console.log("click", x, y);
    } else if (command === "scroll") {
      const x = Number(rest[0]);
      const y = Number(rest[1]);
      const deltaY = Number(rest[2] ?? 400);
      await send("Input.dispatchMouseEvent", { type: "mouseWheel", x, y, deltaX: 0, deltaY });
      console.log("scroll", deltaY);
    } else {
      throw new Error(`unknown command ${command}`);
    }
    close();
  }
} catch (error) {
  console.error("ERR", error.message);
  process.exitCode = 1;
}
