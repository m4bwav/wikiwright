# Writing the pages: special cases

The conventions for every page are in SKILL.md, Step 5; the page sets in [page-sets.md](page-sets.md). This page has what only some wikis need.

Contents: [the two lists](#the-two-lists-of-a-run) · [setup pages](#setup-pages) · [audio](#audio) · [gallery items](#gallery-items) · [page length](#page-length) · [backslashes](#backslashes)

## The two lists of a run

Keep a running list of two things from here to the end, because they are half of what the run is worth: **facts the README does not state**, and **places where the shipped docs are wrong** (both earlier runs found several: a README claim about comments that the printer breaks, a changelog escape that System.Text.Json never writes, a thread-safety sentence true on one runtime only).

Docs written with agent tools can carry L-001's damage: format-json-files' README says `"é"` is written as `"é"`, where it meant the six-character escape; look for an example that says nothing because an escape was decoded.

## Setup pages

Anything the user must install first (Python, Node, Git, ComfyUI, ffmpeg, a model, an API key) gets a Setup page set: Getting-Started, one Install page per prerequisite with per-OS steps a beginner can follow, and Troubleshooting, each README requirement linking to its page ([references/prerequisites.md](prerequisites.md)).

## Audio

**Audio.** A GitHub wiki plays no audio file: `<audio>` and `<video>` are stripped and raw `.mp3`, `.wav` or committed `.mp4` links serve octet-stream (checked 2026-12-19). Every audio example (chords, rhythm, melody, sound effects) ships as an H.264+AAC MP4 whose video highlights each note, chord, beat or step as it plays (playhead and lit cells drawn from the same event list as the sound; a waveform gets a moving playhead with the played part tinted), uploaded as a user attachment through a PR or issue comment box without posting, its URL alone on a line, then checked on the live page. `check` flags audio links, media tags and non-attachment MP4 links (L-172 `wiki-audio-is-synced-mp4`).

How: [references/audio-players.md](audio-players.md).

## Gallery items

**Gallery items.** Every image or player on a Gallery page has, at minimum, a brief description before it (a sentence or two on what it shows, or a bold label for a player) and, after it, a copyable code block with what made it: the exact command with its seed and flags, or the prompt used (with model and seed for generated media). A reader must be able to rebuild any item from the page alone. Index thumbnails that link to a sub-page are exempt. `check` errors on a gallery item missing either (L-174 `gallery-item-recipe`).

## Page length

**Page length (rule of thumb).** A reader should not scroll more than a few screens. When a Gallery, Recipes or other long page passes about 3-5 examples per topic, split it into category sub-pages behind a short index page (a thumbnail and one line each), each sub-page in the sidebar. `check` warns past 250 lines or 15 images and players (`--max-lines`, `--max-examples`; L-173 `split-long-pages`).

## Backslashes

**Backslashes.** Some agent file-writing tools decode `\u` escapes and shell heredocs drop backslashes (L-001 `backslash-placeholder`). Write every backslash in a page as `<BS>` when it would otherwise be mangled (regular expressions, Windows paths, JSON escapes), then run `WW unbs <files>`. `WW check` fails while any `<BS>` remains.

Related: builds on [../SKILL.md](../SKILL.md); see also [prerequisites.md](prerequisites.md), [audio-players.md](audio-players.md), [checks.md](checks.md).
