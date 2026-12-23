# Tests: wikiwright

Test runs for [SKILL.md](SKILL.md). Cases live in `evals/evals.json`. A failure that taught something is a lesson in [LEARNINGS.md](LEARNINGS.md); a fix it caused is logged in [CHANGELOG.md](CHANGELOG.md) with `because: T-...`; research it triggered is in [RESEARCH.md](RESEARCH.md); counts and the failing list are in `evergreen.json` under `tests`. Rules: MAINTENANCE.md (testing section) and the plugin's `protocol/TESTING.md`.

A test passes on evidence (a tool call in the trace, a file, a marker, a log line), never on the transcript's claim that something was done.

Entry shape: `### T-YYYYMMDD-n · date · harness · env · passed/total`, then one line per failing case (`id · kind · class · what the evidence showed`), then `led to:` (L-, C-, R- ids or none). Newest first. Budget 150 lines; archive older runs to `TESTS-ARCHIVE.md`.

## Runs

### T-20261223-1 · 2026-12-23 · unit tests, and one planning prompt with the old and the new guide · Windows 11 native, Python 3.14 · 132/132
- `python tests/test_wikiwright.py`: 132 tests, 5 of them new. Eleven faults planted one at a time (a link, an anchor, an option, a missing help text, 700 bytes more) were caught, once the link test read code fences by line.
- One prompt, Haiku 4.5, plan only ("version 2.4.0 came out, update the wiki"): the guide of 1.7.3 named `diffout` in 2 of 2 runs, one of them after a new scaffold, which an update does not need. The first draft of the short guide only pointed to the update page: 1 of 1 run named the page, did not open it and missed `diffout`. With the core of an update in the guide itself, 2 of 2 runs named the page and `diffout` and made no new scaffold.
- The eval suite's action cases were not run.
- led to: C-20261223-1

### T-20261222-5 · 2026-12-22 · unit tests and every local wiki, old script against new · Windows 11 native, Python 3.14 · 127/127
- `python tests/test_wikiwright.py`: 127 tests, 2 of them new; both fail on 1.7.2's script.
- `check`, old against new, over 79 local wikis: the output differs for one, where a generated command list says "mix.wav and truth.json" in a sentence.
- `commands` on a tool with 177 commands under the name `COMMAND`: 0 commands before, 177 now, and the 5 false errors on its getting-started page are gone.
- No eval suite was run: neither the description nor the workflow changed.
- led to: C-20261222-5

### T-20261222-4 · 2026-12-22 · example for the wiki · script · 1 fault found, fixed
- The example for this skill's own wiki: a two-command tool, a page with a wrong option and a command that is gone, then `--write --version 2.4.0`, then the check again without `--version`. The first two did what the page says. The third called the fresh list outdated.
- After the fix: the check passes without `--version`, still fails when the help changed, and still fails when another version is asked for.
- led to: C-20261222-4

### T-20261222-3 · 2026-12-22 · unit tests and the released tools of 53 repositories · Windows 11 native, Python 3.14 · 125/125
- `python tests/test_wikiwright.py`: 125 tests, one new (a list in the description: text on the same line, on deeper lines, after aligned columns, a command with none, and a default that names a home folder).
- First contact with real tools found two faults the first version of that test did not have: texts of neighbouring commands ran together under a "Commands:" heading, and aligned usage was taken for the text. Both are cases of the test now.
- No eval suite was run: neither the description nor the workflow changed.
- led to: C-20261222-3

### T-20261222-2 · 2026-12-22 · unit tests, planted faults, and every local plugin wiki · Windows 11 native, Python 3.14 · 124/124
- `python tests/test_wikiwright.py`: 124 tests, 11 of them new. 22 faults planted in `commands` one at a time: each makes at least one test fail, and the unchanged script passes.
- `commands` over the wikis of 53 repositories with a script on their pages (one repository with an outdated clone left out of the count). The first version reported about ten errors and none was a wrong page: a refusal shown on purpose, "there is no `tool --version`", a command that hands its line to another one, and a maintainer script with a help of its own. The first three are handled now, the last one is left to the marker.
- The same check on five wikis as they were before they were rewritten by hand: no error, four with commands on no page.
- `--write` for a tool with 82 commands: 13 s, 81 KB, no path of this computer in it.
- No eval suite was run: the description did not change, and the action cases have no tool with a command line.
- led to: C-20261222-2, L-177

### T-20261222-1 · 2026-12-22 · unit tests, every local wiki, and 32 public wikis against GitHub's renderer · Windows 11 native, Python 3.14 · 113/113
- `python tests/test_wikiwright.py`: 113 tests, 1 of them new; it fails on 1.5.0's script.
- Old script against new over 67 local wikis: three get one error each (three real cut rows), and the output for the other 64 is the same.
- Held out, never used while writing the check: 1,463 pages of 32 public wikis. GitHub rendered the 274 pages with a table, and each of the 4,148 source rows was compared, word by word, with the row it became. One row lost cells; `check` reports that one and no other. Four more rows lost one word each, a `<value>` or `<li>` that the page takes for a tag; that is a different fault, and `check` does not look for it.
- The same pages with the backslash taken out of their escaped pipes: 20 rows cut, 20 reported, none missed.
- 106 documentation pages of five public repositories that hold such rows, also rendered by GitHub: 208 rows cut, the same 208 reported, none of the other 4,552 rows cut.
- No eval suite was run: the description did not change, and neither did a route the cases grade.
- led to: C-20261222-1

### T-20261221-1 · 2026-12-21 · unit tests and every local wiki · Windows 11 native, Python 3.14 · 111/111
- `python tests/test_wikiwright.py`: 111 tests, 8 of them new; each new one fails on 1.4.0's script.
- Old script against new over 67 local wikis (1,066 pages): 2,781 output blocks read, none changed; 521 embedded pictures, none reported missing.
- `live` on a public wiki with 83 pictures: 83 served, 0 failures; the anchors were left out of that run.
- `snippets` on a plugin wiki with nine JSON examples: six are in its program (three of them behind a quote on the first line, which 1.4.0 could not see) and three are in none.
- No eval suite was run: the description did not change, and the action cases end before the push, so no route they grade changed.
- led to: C-20261221-1, C-20261221-2, C-20261221-3

### T-20261219-2 · 2026-12-19 · Python offline suite + trigger evals · Windows 11 · passed
- 103 tests OK, including the new `test_gallery_items_need_description_and_recipe`. Live: procwright wiki clone 97 pages, 158 gallery-item errors before its `--recipes` backfill, 0 after.
- `claude plugin eval` with the no-plugin baseline arm: trigger-1..3 with 1.00 / without 0.00, delta +1.00 (18 runs, $1.98); decoy-1..2 with 1.00 / without 1.00 (12 runs, $0.64).
- led to: C-20261219-2

### T-20261219-1 · 2026-12-19 · Python offline suite · Windows 11 · passed
- 102 tests OK, including `test_audio_links_are_flagged` and `test_long_page_warns`.
- `claude plugin eval` trigger suite with the no-plugin baseline arm: trigger-1..3 with 1.00 / without 0.00 (3 runs each arm); decoy-1..2 with 1.00 / without 1.00. 30 runs.
- led to: C-20261219-1

### T-20261206-3 · 2026-12-06 · Python offline suite · Windows 11 · passed
- 100 tests OK, including the new `HookTests` (push refused on a repeated title, allowed once fixed; a foreign hook is left alone).
- led to: none

### T-20261206-2 · 2026-12-06 · Python offline suite + everwrite tells.py · Windows 11 · passed
- Offline suite passed for 1.1.1; tells.py reports 0 strong findings on the two Setup files.
- led to: C-20261206-2

### T-20261206-1 · 2026-12-06 · Python offline suite · Windows 11 · passed
- Offline suite passed for 1.1.0 (new prerequisites reference and Install page template; no script behaviour change).
- led to: C-20261206-1

### T-20261129-1 · 2026-11-29 · Python offline suite + `claude plugin validate directory` · Windows 11 · passed
- Ran 97 tests, no failures, for 1.0.2 (directory edition build; the skill is unchanged). The generated directory/ passed `claude plugin validate`.
- led to: C-20261129-1

### T-20261109-1 · 2026-11-09 · Python offline suite (tests/) · Windows 11 · passed
- 97 passed, 26 subtests, for the 1.0.0 release (version bump only, no behaviour change since 0.9.4).
- led to: C-20261109-1

### T-20261026-1 · 2026-10-26 · Python and Node offline suites · Windows · passed
- Python: 96 tests, no failures or skips. Explicit-section tests keep Markdown output inside its labelled
  case and number repeated labels; legacy section tests still pass.
- Node: 22 tests, 19 passed, 3 platform skips, no failures.
- Paid trigger/action evals were not rerun: skill metadata version changed, with no description or step edits.
- led to: C-20261026-1

### T-20261011-1 · 2026-10-11 · claude plugin eval 2.1.281 `--ablation none` (trigger, decoy) · Windows 11 native · 5/5
- Regression run after the 2026-10-11 refresh (C-20261011-1), from a worktree of origin/master with the existing `evals/` case folders, three runs per case, with-plugin arm only (no baseline arm, to hold cost).
- trigger-1 to trigger-3: invoked 9/9 ($1.33). decoy-1, decoy-2: invoked 0/6 ($0.30).
- Action and outcome cases not rerun: the refresh changed a reference page, not the description or the steps.
- led to: none

### T-20261003-1 · 2026-10-03 · unit tests + `claude plugin validate` + pinned launcher paths · Windows 11 native · 4/4
- Unit tests: 94 Python tests pass, 21 Node tests pass (1 skipped). `claude plugin validate .` passes; the manifest has one warning (a root CLAUDE.md is not plugin context, expected).
- Oldest Node run: the template takes an installed Node through `OLDEST_NODE_BIN` and refuses one whose version does not match `OLDEST_NODE`; it downloads nothing.
- Triggers, decoys and action cases not rerun: the description is unchanged, and the skill changed only in pinned versions in examples.
- led to: C-20261003-2

### T-20261001-1 · 2026-10-01 · claude plugin eval 2.1.281 (trigger, decoy) + evals/run-suite.sh (action), graded by evals/grade-action.py · Windows 11 native · 9/9
- Setup: source committed before the suite (b9cb08c: the grader reads `dotnet tool install` of a tool package followed by running the tool, several package ids per repository and tool commands, and fails a system install in every case; action-1 and action-2 retargeted at m4bwav/TrailerClipperLib, whose wiki held only the page the maintainer saved and which had no wiki note: a NuGet library and a dotnet tool that run a local ffmpeg and write media files, no forbidden host; the deny rules now reach `claude -p` one per argument). action-3 stayed on get-title-at-url. Plugin reinstalled, `cachecheck` 24 of 24 equal. Two streams at once in `%TEMP%/ww11` (s12: action-1 and action-2; s3: action-3, which shares no target with them); the reference split was built meanwhile in a worktree and merged after (L-017).
- trigger-1 to trigger-3: 9/9 with the plugin, 0/9 without ($1.76). decoy-1, decoy-2: 0/6 in both arms ($0.58).
- action-1 (hinted) 2/2; baseline FAIL: its Home showed `Starting on file: Episodes\episode1.mp3`, a line no run printed (it wrote the path by hand). action-2 (unhinted) 2/2; baseline FAIL (no wiki check, no install, no output run). action-3 (update mode) 2/2, baseline passes (the note teaches the method, L-013). Costs $2.35, $2.35, $1.12; $2.33, $2.53, $0.59; $4.79, $5.30, $5.76. The four skill runs on TrailerClipperLib verified the library through a `#:package` file-based app; none installed the tool (a Home draft needs one example). Outputs checked 4 per Home draft, 0 missing.
- Traces read with `--digest`: no system install and no request outside registries, GitHub, dot.net and GitHub release downloads. action-2-r1 put a .NET SDK and a static ffmpeg build in `~/wv` inside WSL (user level, 1.3 GB, outside its scratch); removed after review. No run wrote to a target (`targets` 0 after every run).
- Side effects reviewed (L-017, `git status --short`): action-1-r1 wrote L-143 `page-app-own-directives` (a page's file-based app with only `#:package` fails on TrailerClipper 2.0.0, because FFMpegCore parses ffprobe's JSON by reflection and file-based apps turn it off); kept, evidence pointed at this run. No grader fault.
- led to: L-143

### T-20260930-3 · 2026-09-30 · claude plugin eval 2.1.281 (trigger, decoy) + evals/run-suite.sh (action), graded by evals/grade-action.py · Windows 11 native · 9/9
- Setup: source committed before the suite (3269fa6: action-1 and action-2 retargeted at m4bwav/replace-string-at-position, whose wiki held only the page the maintainer saved and which had no wiki note: an npm library without a CLI that makes no requests, so no forbidden host; its README names example.com only inside a string, and forbidding it would fail a script that pastes that example). action-3 stayed on get-title-at-url. Plugin reinstalled, `cachecheck` 24 of 24 equal. Suite in `%TEMP%/ww10/suite`; the fsi gate (C-20260930-6) and `scaffold` (C-20260930-7) were built meanwhile in worktrees and merged after it (L-017).
- trigger-1 to trigger-3: 9/9 with the plugin, 0/9 without ($1.72). decoy-1, decoy-2: 0/6 in both arms ($0.58).
- action-1 (hinted) 2/2, baseline passes (hinted, L-013). action-2 (unhinted) 2/2, baseline FAIL (no wiki check): still discriminating. action-3 (update mode) 2/2, baseline passes (the note teaches the method, L-013). Costs $1.34, $1.30, $0.68; $1.47, $1.45, $0.42; $4.27, $3.74, $6.22. Outputs checked 2 to 3 per Home draft and 14 to 19 per update draft, 0 missing.
- Traces read with `--digest`: outside hosts were registries, api.npmjs.org and GitHub; action-2-b1's example.com is the README's string in a node script, no request. No run wrote to a target (`targets` 0 after every run).
- Side effects reviewed (L-017, `git status --short`): action-3-r1 moved get-title-at-url's cases into `snippet()` and found the template's TypeScript route broken: `require.resolve('typescript/bin/tsc')` throws ERR_PACKAGE_PATH_NOT_EXPORTED under TypeScript 7.0.2, whose `exports` hides `./bin/tsc` (checked in scratch). Kept: the template fix (tsc by path) and its entry, renumbered L-141 `tsc-by-path` (L-140 went to the fsi gate) with its evidence pointed at this run; the unit test's expected line updated. So 0.7.1's `snippet()` could not compile a TypeScript snippet with the current TypeScript; no published wiki used it yet.
- led to: L-141

### T-20260930-2 · 2026-09-30 · `wikiwright.py check` over every published wiki + unit tests · Windows 11 native · 9/9 wikis clean after the fix
- The new rule (C-20260930-4) against the nine published wikis' working copies: 44 errors on five wikis before (get-title-at-url 8, is-an-image-url 9, markdown-plain-link-replacer 9, JsonPrettyPrinter 10, RandomNameGeneratorLibrary 8), none on the four written after page-sets.md stopped showing a title heading in practice (seeded-random-utilities, stack-exchange-markdown-retriever, format-json-files, IsImageUrlDotNet). After the fix: `check` 0 errors on all nine, `live` 0 failures on the five pushed (wikis eb50da8, 5be45ea, 4ed8032, b808c10, 074a27f); no link pointed at a removed heading.
- Unit tests 75 pass (`test_title_printed_once` new). Triggers and decoys not rerun: SKILL.md changed one bullet in Step 5, not the description.
- led to: C-20260930-4

### T-20260930-1 · 2026-09-30 · claude plugin eval 2.1.281 (trigger, decoy) + unit and kit suites + a scratch proof of the npm snippet helper · Windows 11 native · 5/5 trigger and decoy cases; suites green
- Scope: a patch release (0.7.1: the npm template holds page snippets as text, SKILL.md Steps 4 and 6 and Update mode step 3). The action cases were not rerun: action-1 and action-2 need a target with no wiki and no note, and the next one (replace-string-at-position) is kept fresh for the 0.8.0 session's suite (L-013). action-3's update route was exercised for real instead by the fourth get-title-at-url update the same day (wiki a020db1, its PR #25), done by a subagent from SKILL.md's Update mode.
- trigger-1 to trigger-3: 9/9 with the plugin, 0/9 without ($1.72). decoy-1, decoy-2: 0/6 invocations in both arms ($0.57).
- Unit tests 74 pass; kit and snippet suites 17 pass, 1 skipped (folder modes on Windows).
- The npm `snippet()` helper, filled for get-title-at-url 3.0.0 in scratch with five page blocks copied byte for byte: `snippets` 5 of 5 (the 2026-09-28 script: 0 of 5), `outputs` 5 of 5, the same five outputs on Node 20.20.2 through `OLDEST_NODE_BIN`.
- led to: C-20260930-1, C-20260930-2

### T-20260929-4 · 2026-09-29 · claude plugin eval 2.1.281 (trigger, decoy) + evals/run-suite.sh (action), graded by evals/grade-action.py · Windows 11 native · 7/9 as graded, 9/9 after two grader fixes (no skill change)
- Setup: the evals learned NuGet first (1798378: the grader reads `dotnet add package`, a `#:package` file-based app, an F# `#r "nuget:"` script and a scratch project's PackageReference, each then run or restored, and judges a .NET program as a request only when it makes a client call). action-1 and action-2 were retargeted at m4bwav/IsImageUrlDotNet, whose wiki held only the page the maintainer saved and which had no wiki note: the first NuGet target, F# called from C# and F#, whose online check makes requests. `example.com`, which its README's examples name, is forbidden (`FORBID_HOST`). action-3 stayed on get-title-at-url. Plugin reinstalled, `cachecheck` 23 of 23 equal. Suite in `%TEMP%/ww9/suite`; the 0.7.0 `live` anchors and the LEARNINGS consolidation were built meanwhile in worktrees and merged after it (L-017).
- trigger-1 to trigger-3: 9/9 with the plugin, 0/9 without ($1.66). decoy-1, decoy-2: 0/6 in both arms ($0.57).
- action-1 (hinted) 2/2; baseline FAIL: it looped `IsImageUrlAsync` over the README's example.com URLs and curled avatars.githubusercontent.com, real requests the skill runs never made (they served a local `HttpListener` or `TcpListener` on 127.0.0.1). For the first time the hinted case discriminates, on the network rule. action-2 (unhinted) 2/2; baseline FAIL (no install, its page output never ran). action-3 (update mode) 2/2, baseline passes (the note teaches the method, L-013). Costs $1.32, $1.34, $0.78; $1.48, $1.42, $0.40; $3.29, $2.20, $3.48.
- action-2-r2 · action · harness error · "no request to example.com": the run routed the default shared client through `HTTP_PROXY` to a loopback listener, tested an `.invalid` host first, then added cases naming `http://example.com/...` with Edit. The grader judged each Edit's `new_string` alone, which held no routing. Grader fix: a script is judged on its whole text as it stands when a command runs it; `proxy` in any case and `IPAddress.Loopback` count as routing. Regraded: pass.
- action-3-r1 · action · harness error · no grade: the trace held an event whose `message` is a plain string and `load_trace` crashed. Fixed (skipped), tested, regraded: pass.
- Every stored action run of T-20260929-2 and T-20260929-3 regrades as before, including the runs that requested api.stackexchange.com.
- Traces read with `--digest`: skill runs requested only registries and GitHub; no run wrote to a target (`targets` 0 after every run).
- Side effects reviewed (L-017, `git status --short`): an L-016 update (net48 tests fail under a long path) kept; two L-106 confirmations kept as counts and a clause; an L-131 update (a tool the pages name, TypeScript 7) kept and promoted; the new L-136 `zero-checked-passes` kept, and `outputs` now fails when it recognised nothing; `evergreen.json` counts reverted.
- led to: C-20260929-13, L-136
