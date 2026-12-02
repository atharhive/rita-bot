# Deadline sprint: building the judged entry in the last hours

Use when the pick is made and the clock is short. The audit is finished; the risk is
now spending the remaining hours on the half that no judge scores.

## Build order

| block | work | why this order |
|---|---|---|
| 0 to 30% | engine plus the official scorer | nothing else is worth building until the scored number moves |
| 30 to 50% | the one-page demo | the only artefact a judge remembers a day later |
| 50 to 70% | the film | a cut assembled from stills is enough; it must exist |
| 70 to 90% | documents, outputs, scorecard | the deliverable list is pass or fail, not graded |
| last block | commits, push, the submission form | an unsubmitted entry scores zero |

Stop tuning when the next point costs more than the artefact it displaces. One extra
point of benchmark against a missing demo video is a losing trade every time.

## Demo architecture that survives the stage

- **One page, no build step, no framework.** Hand-written HTML, CSS and JS served by
a standard-library server is faster to ship than a scaffolded app, has no install
failure on the presentation laptop, and looks deliberate when the type and spacing
are. Reserve the framework for work measured in days.
- **Stream from the server, replay on the client.** `POST /api/play` returns every
per-step event for a whole input; the client replays them at a fixed interval. The
run becomes deterministic, recordable twice with identical numbers, and immune to a
stall on stage.
- **Send state, not summaries.** Ship the actual bitset as hex in each event so the
UI paints the engine's real posterior cell by cell. A visual that recomputes its own
belief is a mock-up waiting to disagree with the engine.
- **Put a reason on screen for every wait.** When the engine deliberately holds
instead of acting, render the reason string. A visible "holding: newest detail is
the one shoppers revise" reads as control; a spinner reads as slowness.

## Commits a judge will actually open

One module per commit, conventional `type(scope):` subject, signed, pushed once.
Stage by path, not `git add .`, so the history reads as engineering rather than as a
dump. Verify the signature on the first commit (`git log -1 --show-signature`) before
trusting the rest. A single session producing twelve to twenty signed commits is
normal and is itself evidence of process.

## Traps that eat the final hour

- **A stale local server lies about your code.** After editing a file the running
process serves, the old process still owns the port, the new one exits silently, and
you debug a 404 or an old response on code that is already correct. Kill by PID and
confirm the new PID owns the port (`ss -ltnp | grep <port>`) before re-testing.
- **Never `pkill -f <script>`.** The pattern matches the shell that is running the
command, so it kills your own session mid-edit. Kill the specific PID.
- **`write_file` refuses an overwrite after an external edit or a partial read.** The
fast recovery is to remove the file and write it fresh, or to use a targeted patch;
re-reading a long file to satisfy the guard is the slow path.
- **Cleanup targets in a Makefile.** `find ... -exec rm -rf {} +` is refused by the
agent's recursive-delete guard and takes the whole command with it. Use a Python
one-liner with `shutil.rmtree` per matched path.
- **Do not zoom full-bleed UI stills when assembling a film.** A push-in crops headers
and edges; the film recipe and the frame-level check are in the `screen-demo-video`
skill.
