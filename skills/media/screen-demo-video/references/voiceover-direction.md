# Voiceover direction for demo cuts

## Script shape by phase

| Phase | What the voice does | Typical length |
|---|---|---|
| Hook | One relatable decision and the two bad options available today; no product name yet | 12-18 s |
| Why | The failure mode of the obvious alternative, one sentence | 8-12 s |
| Platform | Plain-language explainer of the market or protocol underneath: what is bought, who serves it, how payment settles, what proof returns | 18-25 s |
| Title | One sentence: what the product is, what it runs on, what repo/task it touches | 4-6 s |
| Task start | The exact action the viewer is watching: what is selected, which shortcut, what was typed | 5-9 s |
| Waiting | Label the speed change, then state process (what the system is doing) | 6-9 s |
| Review | Why nothing was written yet, then what accepting does | 5-8 s |
| Verification | Read the assertions aloud, close with Pass/Fail | 8-14 s |
| Architecture | Depth block on a static stretch: three concrete mechanisms, one sentence each | 20-35 s |
| Failure | What failed, how fast it surfaced, what state was left behind | 7-10 s |
| Cancellation | What stops, what is discarded, what is preserved | 6-9 s |
| Close | Product one-liner, no new claims | 3-5 s |

Hard rules: never speak over a click or a diff; never claim a check the verifier did not print; never invent a version, a benchmark or a cost; never mention a previous version or a previous cut of this video.

## Standing voice choice

Hero, submission and launch cuts: **ElevenLabs Brian** (`eleven_multilingual_v2`,
`stability 0.45`, `similarity_boost 0.8`, `style 0.12`, speaker boost on). The user chose
this as the documentary narrator for a technical demo and asks for it by name; do not
substitute a different library voice for a flagship cut.

Offline or internal cut: `en-US-BrianMultilingualNeural` at `+5%` to `+8%` from edge-tts.
It is the same character, free and instant, so it is the right fallback while iterating.
The user has already compared British and American male options on his own footage and
rejected `en-GB-ThomasNeural` and `en-GB-RyanNeural`; do not switch back on a guess.

- **Confirm the exact voice id exists before a full render.** `edge-tts --list-voices |
  grep -i brian` costs a second; a typo in the name fails at the first clip, after the
  capture and the rest of the plan are already built. Match the full id, not a nickname.
- **Narration lives in the build script, so a voice change is a rebuild, not a re-shoot.**
  Keep the capture file (JSONL of timed chunks) on disk: swapping voice or rate re-renders
  the whole cut from the same real session with no new paid run.

## Writing for a technical listener

- Name mechanisms, not adjectives: dependency graph, ignore-aware walker, budget ceiling, bearer token, `Host`/`Origin` checks.
- One mechanism per sentence, and the second clause explains the consequence.
- Numbers only when they are true: token budget, file count, hunks, elapsed error time.
- Cut any sentence that would still read fine in a sales deck.

## Edge TTS

```bash
edge-tts --voice en-US-BrianMultilingualNeural --rate "+0%" --text "..." --write-media out.mp3
edge-tts --list-voices | grep en-US
```

Useful voices: `en-US-BrianMultilingualNeural` (warm, technical), `en-US-AndrewMultilingualNeural`, `en-GB-RyanNeural`. Keep one voice for the whole cut.

## ElevenLabs

```python
POST https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128
headers: {"xi-api-key": KEY, "Content-Type": "application/json"}
body: {"text": ..., "model_id": "eleven_multilingual_v2",
       "voice_settings": {"stability": 0.45, "similarity_boost": 0.8,
                          "style": 0.12, "use_speaker_boost": True}}
```

- **Read the key from `~/.hermes/.env`, not from the process env.** The Hermes template
  ships `# ELEVENLABS_API_KEY=` commented out, so a grep that only looks for the name
  reports a key that was never set. Parse the file, skip `#` lines, and strip quotes.
- **Resolve the voice id by name from `GET /v1/voices`** and cache the result to
  `build/voices.json`. Ids are stable, but do not hardcode an id you half-remember: match
  the name, then a substring, then fail listing the available names.
- **Space calls about 1.2s apart.** Library-voice endpoints rate limit per plan, and a
  twelve-shot render is exactly the shape that trips it.
- **Put the engine in the clip filename** (`vo_eleven_03.mp3`, `vo_edge_03.mp3`). Otherwise
  a cached edge clip is silently reused under the new voice and the cut never changes.
- **ElevenLabs reads slower than edge-tts**, typically 15-25% more seconds for the same
  sentence. Recompute each shot as `max(min_dur, vo_dur + 0.8)` and trim the longest
  sentences before accepting a cut that has grown past about two minutes.
- **Finish the audio at 44.1/48 kHz stereo.** `amix` can emit 96 kHz mono, which some
  players and platforms handle badly: `-af aresample=48000 -ac 2 -c:a aac -b:a 160k`
  while copying the video stream.

## Fitting to the cut

Measure each clip with `ffprobe`; if it exceeds its window, raise the rate proportionally and re-synthesize:

```
rate += max(4, int((seconds / window - 1) * 100) + 2)
```

Six tries is enough. Anything still needing more than +25% means the text is too long: cut words, do not speed up further. Above +40% it stops sounding like a person.

Placement: `adelay=<ms>|<ms>` per clip, `amix=inputs=N:normalize=0`, then `loudnorm=I=-16:TP=-1.5`.

## Padding

If the intro or closing line has no room, freeze the first or last frame with
`tpad=start_duration=X:start_mode=clone` / `stop_duration=Y:stop_mode=clone` and shift every segment start by X. A judged video under four minutes usually has room for 3 s of head and 5 s of tail.

## Verify without listening

```bash
ffmpeg -hide_banner -ss 20 -t 3 -i out.mp4 -map 0:a -af volumedetect -f null - 2>&1 | grep mean_volume
```

-21 dB in speech segments is fine pre-normalisation; -91 dB means silence where a line should be, i.e. a timeline that drifted.
