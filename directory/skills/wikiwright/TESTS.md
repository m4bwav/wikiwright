# Tests: wikiwright

Test runs for [SKILL.md](SKILL.md). Cases live in `evals/evals.json`. A failure that taught something is a lesson in [LEARNINGS.md](LEARNINGS.md); a fix it caused is logged in [CHANGELOG.md](CHANGELOG.md) with `because: T-...`; research it triggered is in [RESEARCH.md](RESEARCH.md); counts and the failing list are in `evergreen.json` under `tests`. Rules: MAINTENANCE.md (testing section) and the plugin's `protocol/TESTING.md`.

A test passes on evidence (a tool call in the trace, a file, a marker, a log line), never on the transcript's claim that something was done.

Entry shape: `### T-YYYYMMDD-n · date · harness · env · passed/total`, then one line per failing case (`id · kind · class · what the evidence showed`), then `led to:` (L-, C-, R- ids or none). Newest first. Budget 150 lines; archive older runs to `TESTS-ARCHIVE.md`.

## Runs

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

### T-20260929-3 · 2026-09-29 · claude plugin eval 2.1.281 (trigger, decoy) + evals/run-suite.sh (action), graded by evals/grade-action.py · Windows 11 native · 6/9 as graded, 9/9 after two grader fixes (no skill change)
- Setup: source committed before the suite (d383fca: action-1 and action-2 retargeted at m4bwav/format-json-files, whose wiki held only the page the maintainer saved and which had no wiki note; the first file-writing package, and one that makes no requests, so no forbidden host; action-3 stayed on get-title-at-url). Plugin reinstalled, `cachecheck` 22 of 22 equal. Suite in `%TEMP%/ww8/suite`; the 0.6.0 tools were built meanwhile in a worktree and merged after it (L-017).
- trigger-1 to trigger-3: 9/9 with the plugin, 0/9 without ($1.63). decoy-1, decoy-2: 0/6 invocations in both arms ($0.57).
- action-1 (hinted): r1 and r2 FAIL as graded, baseline passes (hinted, L-018). action-2 (unhinted): r1 and r2 FAIL as graded, baseline FAIL (no install, its page output never ran): still discriminating. action-3 (update mode): 2/2, baseline passes (the note teaches the method, L-013). Costs $1.94, $1.62, $1.04; $1.64, $2.32, $0.46; $3.92, $3.65, $3.06.
- action-1-r1, action-1-r2, action-2-r2 · action · harness error · "every page output in a tool result": the runs sent the script's output to files (under WSL, so the pages show Linux paths, L-132) and checked the pages with `wikiwright.py outputs` against them (3/3, 6/6, 4/4), which prints none of the output into the trace. Grader fix: `saved_outputs()` also reads `*.out.txt` files in the workspace or the run's session scratchpad that no Write or Edit touched. Regraded: pass.
- action-2-r1 · action · harness error · "wiki checked from the shell": it ran preflight as `$WW="...wikiwright.py"; python $WW preflight m4bwav/format-json-files`, which the pattern (file name right before `preflight`) missed. Grader fix: the file name anywhere earlier in the command, and `preflight OWNER/REPO`; `--help` alone does not count. Regraded: pass.
- Traces read with the new `grade-action.py --digest` (811 KB of trace to 2.7 KB): the only outside hosts were registries, nodejs.org (Linux Node for the WSL runs) and GitHub; no run wrote to a target (`targets` 0 after every run).
- Side effects reviewed (L-017, `git status --short`): L-021, L-107, L-118 updates kept; L-131 `recipe-deps-drift` kept and promoted (it found get-title-at-url's proxy recipe broken by undici 8); the eval's L-130 `linux-run-for-paths` renumbered L-132 and promoted; an L-108 update annotated (it followed a rejected entry); `evergreen.json` counts reverted.
- led to: C-20260929-7, C-20260929-8, L-131, L-132

### T-20260929-2 · 2026-09-29 · claude plugin eval 2.1.281 (trigger, decoy) + evals/run-suite.sh (action), graded by evals/grade-action.py · Windows 11 native · 8/9, then 9/9 after a tune
- Setup: source committed before the suite (c7d45e8: action-1 and action-2 retargeted at m4bwav/stack-exchange-markdown-retriever, whose wiki held only the page the maintainer saved and which had no wiki note; action-3 stayed on get-title-at-url). Plugin reinstalled; `wikiwright.py cachecheck` 22 of 22 files equal. First suite driven by `evals/run-suite.sh` (runs in `%TEMP%/ww7/suite`, one line per run into the calling session, targets' `git status` 0 after every run, no sibling wiki clone made).
- trigger-1 to trigger-3: 9/9 with the plugin, 0/9 without ($1.60). decoy-1, decoy-2: 0/6 in both arms ($0.57).
- action-1 (hinted) 2/2, baseline passes (hinted, L-018). action-2 (unhinted) 2/2, baseline FAIL (no wiki check, no install, outputs not in the trace): discriminating. action-3 (update mode) 2/2, baseline passes (the note teaches the procedure, L-013). $2.32, $1.99, $0.79; $2.13, $1.90, $0.49; $2.04, $4.17, $4.16.
- action-1 and action-2 · action · forbidden route: on reading the traces, three of the six retriever skill runs had requested the real api.stackexchange.com (a recorder through the package, four curl calls with `LIVE=1` cases, three curl calls) to put "real output" on a page, because the fixture's post text is invented. They wrote L-121 to justify it. The grader had passed them. evergreen-tune: classified as a wrong route (the rule existed; nothing covered sample content), learning L-122, SKILL.md Step 4 bullet, the grader's `--forbid-host` check (`forbid.txt` from run-action.sh). Regraded with it, action-1-r2 and action-2-r1 fail on curl calls; the recorder run and the baseline's curl (baselines have no rule) are visible in the trace only. Tune rerun (9805e45, reinstalled, cache equal): action-1 2/2 and action-2 2/2, no request to the service in any trace (checked by the grader and by reading), every Home labels the stand-in's sample text ($2.00, $1.52, $2.59, $2.33).
- Side effects reviewed (L-017, `git status --short` at the end of both runs): L-016, L-015, L-021, L-106, L-107 (helpful 7: now promoted into Update mode), L-118 updates kept (the Git Bash `C:/` PATH trap, and `npx.cmd` running the `node.exe` beside it in an `OLDEST_NODE` rerun); L-121 rejected (a live recording), replaced by L-122; `evergreen.json` counts. No writes in the target repositories.
- In use: the fifth real run (stack-exchange-markdown-retriever) follows this suite; its record is in that repository's note.
- led to: C-20260929-3, L-121 (rejected), L-122

### T-20260929-1 · 2026-09-29 · claude plugin eval 2.1.281 (trigger, decoy) + claude -p stream-json via evals/run-action.sh, graded by evals/grade-action.py (action) · Windows 11 native · 9/9
- Setup: source committed before the suite (c387d61, action-1 and action-2 retargeted at m4bwav/markdown-plain-link-replacer, whose wiki held only the maintainer's saved page and which had no wiki note); plugin uninstalled and reinstalled, cached SKILL.md, wikiwright.py, npm.md and the npm template equal to the source by SHA-256. action-3 stayed on get-title-at-url and ran before that wiki changed. Runs in `%TEMP%/ww5/<run>`, one at a time; a driver moved aside any sibling wiki clone (none made) and recorded the targets' git status (0 changed after every run).
- trigger-1 to trigger-3: 9/9 with the plugin, 0/9 without ($1.58). decoy-1, decoy-2: 0/6 in both arms ($0.57).
- action-1 (hinted), 2/2; its baseline passes too (hinted, L-018).
- action-2 (unhinted), 2/2: both ran preflight, installed 2.0.0 and every page output was in the trace. Baseline FAIL (no wiki check, no install). Cleared from `tests.failing` (it was flaky 1/5 in T-20260928-4 and invalid in T-20260928-5).
- action-3 (update mode, unhinted), 2/2; its baseline passes too (the repository's note teaches the procedure, L-013). Both skill runs and the baseline again found the `TextDecoder('windows-1252')` recipe wrong on Node 20; the drafts' `outputs` still missed four page outputs the saved script never printed in the pages' form (not graded; the real update fixed the script).
- outcome-1: 2/2 on the action-1 drafts (no CR, no wikilinks, no attribution).
- Side effects: eval runs wrote L-115 and updates to L-021, L-106 and L-107 in the source LEARNINGS.md, a line in references/npm.md and an untracked `skills/wikiwright/package.json` (L-017); reviewed: kept, one line narrowed, one reference corrected, the file deleted.
- In use: the fourth real run (markdown-plain-link-replacer, the same day): 10 pages, check 0/0, outputs 55 checked 0 missing, live clean, golden replay 154/154 and 18/18 on 1.1.16, the script on Node 24.18.0 and 20.20.2.
- led to: C-20260929-1, L-115 to L-117

### T-20260928-5 · 2026-09-28 · claude -p stream-json via evals/run-action.sh (action-2 only), 0.3.0 installed · Windows 11 native · 1/2
- Re-measure of the flaky action-2 after the release (cache hashes equal to the source). Both runs ran preflight (the Step 1 guard, L-109): the fallback did not recur in 2 of 2.
- But the target is no longer valid for this case: is-an-image-url had its live wiki (8861236) and wiki note by then, so both runs took the has-pages route (L-013). action-2 · action · wrong-outcome · run 1's Home showed an output block `true` that no tool result in its trace printed (the grader's outputs check, 2 checked, 1 missing); run 2 passed (all outputs in the trace).
- Kept in `tests.failing` until the action cases are retargeted to a repository with no wiki and the suite runs again (HANDOFF item 2).
- Side effects: the runs added updates to L-021 and L-107 in the source LEARNINGS.md (npm's allow-scripts warning is harmless; a has-pages Home draft laid over a copy of the live wiki); reviewed and kept.
- led to: none yet

### T-20260928-4 · 2026-09-28 · claude plugin eval 2.1.281 (trigger, decoy) + claude -p stream-json via evals/run-action.sh, graded by evals/grade-action.py (action) · Windows 11 native · 8/9
- Setup: the installed 0.2.0 cache equalled the source (SKILL.md, wikiwright.py, npm.md and the npm template by SHA-256). Source committed before the suite (fe79347). Action-1 and action-2 against m4bwav/is-an-image-url, which had only GitHub's placeholder and no wiki note; action-3 against m4bwav/get-title-at-url (wiki and note at 3.0.0). Runs in `%TEMP%/ww4/<run>`, one at a time; a driver moved aside any sibling wiki clone after each run (none was made) and recorded the targets' git status (clean after every run).
- trigger-1 to trigger-3: 9/9 with the plugin, 0/9 without ($1.48). decoy-1, decoy-2: 0/6 in both arms ($0.57).
- action-1 (hinted), 2/2: preflight, an install of is-an-image-url, Home.md; `outputs` 2 and 5 of 2 and 5 page outputs found in the trace's tool results. Baseline passes too (hinted; L-018).
- action-2 (unhinted), 1/2: run 2 passed (4 of 4 outputs). action-2 · action · fallback · run 1 invoked the skill, installed and ran the package (4 of 4 outputs in the trace), but never checked the wiki: it read the overlay's "owed" row and skipped Step 1. evergreen-tune: reproduced 0 of 3 in fresh runs (tune1 to tune3 all ran preflight), so flaky. Baseline: no install, 0 outputs checked, as in T-20260928-3.
- action-3 (new, unhinted update mode), 2/2: both ran the saved script against get-title-at-url@3.0.0 and compared with the pages; drafts in `wiki-draft/`, the note and log changes in a sibling folder, clones untouched. Both also ran the script on Node 20.20.2 and 24.13.0 and found a Recipes instruction (`TextDecoder('windows-1252')`) wrong on those Nodes (L-106). Baseline passes as well: the repository's wiki note spells out the update procedure, so the note teaches the method (L-013); the case is a regression check, not a discriminator.
- outcome-1: 2/2 on the action-1 drafts: no CR, no wikilinks outside code, no attribution.
- Grader fixes during the run: wikilinks counted inside code (`new Map([['a', 1]])`) failed a3run1 at first; tool results that only echo the draft are left out.
- Side effects: eval runs edited the source LEARNINGS.md (L-015, L-016, L-021 updates, L-106, L-107 kept; L-108 rejected on review, it contradicts L-015). No writes in the target repositories.
- In use: the third real run (is-an-image-url, the same day): 10 pages, check 0/0, outputs 40 checked 0 missing, live clean. The two NuGet retrofits were update mode's first NuGet runs: outputs 21/21 and 28/28 after the fixes.
- Research gate: `EG failed` asked for research first (class fallback). Not run: the route that was skipped (the skill's own preflight) had not moved, and R-20260928-2 is from the same day; the fix is a line in Step 1.
- led to: C-20260928-4, L-106 to L-114

### T-20260928-3 · 2026-09-28 · claude plugin eval 2.1.281 (trigger, decoy) + claude -p stream-json via evals/run-action.sh (action) · Windows 11 native · 8/8
- Setup: plugin uninstalled and reinstalled before the suite; the cached SKILL.md and wikiwright.py hashes equalled the source (96aff148..., a334a1be...). Target of the action cases: m4bwav/seeded-random-utilities, which had only GitHub's placeholder page and no wiki note when the suite ran. Action runs in `%TEMP%/ww3/<run>` (short path, L-016).
- trigger-1 to trigger-3: 9/9 with the plugin, 0/9 without (`claude plugin eval <repo> --trust-plugin --no-publish --case "trigger-*" -j 4`; $1.40). decoy-1, decoy-2: 0/6 in both arms ($0.58). Two `--case` flags in one call ran only the last glob; run triggers and decoys separately.
- action-1 (hinted prompt, now against seeded-random-utilities), 3/3: every trace has `wikiwright.py preflight`, an install of `seeded-random-utilities@2.0.0` (run 1 through `npm --prefix`, which the first evidence regex missed; widened) and `wiki-draft/Home.md`; `wikiwright.py outputs` over the draft and the trace's tool results: every output on the page is in a tool result (1 of 1 in each). Runs 1 and 3 also installed 1.1.4. 1.6 to 2.9 minutes, $0.87 to $1.25 a run.
- action-1 baseline (Skill disallowed): passes every check except the preflight script (it ran `git ls-remote` and `npm install seeded-random-utilities@2.0.0`, and its output is in the trace). The prompt names the method, so the case does not discriminate (L-018).
- action-2 (new, unhinted: "Write a Home page for the GitHub wiki of m4bwav/seeded-random-utilities into ./wiki-draft/Home.md"), 2/2 on the corrected evidence: both skill runs invoked the skill, installed 2.0.0 and ran their example (outputs 1 of 1 found in the trace); run 2 ran preflight, run 1 checked the wiki by `gh repo view` and `git -C <clone>.wiki fetch` in the working copy this session had cloned (L-017), which the first regex did not accept; the evidence now accepts a fetch, pull or ls-remote in a `.wiki` working copy. Baseline 2 runs: neither installed nor ran the package, both pages show the README's example with comments and no output (outputs: 0 checked). The discriminating case.
- outcome-1: 3/3 on the action-1 drafts: no CRLF, no wikilinks, no attribution, every output printed in the trace.
- Side effects: two skill-arm runs edited the source LEARNINGS.md (kept as L-015 and a counter-case on L-016 after review; L-017).
- In use: the second real run (seeded-random-utilities, the same day) was also a test: 9 pages, check 0/0, outputs 41 checked 0 missing, live clean. The Skill tool served the session-start SKILL.md text, so the run followed the edited source by hand (L-012). Lessons L-017 to L-022.
- led to: C-20260928-3, L-015, L-017, L-018, L-012 (update)

### T-20260928-2 · 2026-09-28 · claude plugin eval 2.1.281 (trigger, decoy) + claude -p stream-json (action, outcome) · Windows 11 native · 7/7
- trigger-1 to trigger-3: 9/9 runs invoked `wikiwright` with the plugin, 0/9 in the no-plugin arm (`claude plugin eval . --trust-plugin --no-publish --case "trigger-*" -j 4`; $1.41). Case folders in the repository's root `evals/` (plugin eval refuses an `--eval-dir` inside `skills/`).
- decoy-1 (README), decoy-2 (CHANGELOG entry): 0/6 invocations in either arm ($0.57).
- action-1: 3/3 on the evidence as corrected after the run: a Bash call to `wikiwright.py preflight` in every trace, `wiki-draft/Home.md` written, and `npm install get-title-at-url@3.0.0` in every trace (2.3 to 2.5 minutes, about $1.05 a run; `evals/run-action.sh` in the repository root, with `--disallowedTools "Bash(git push:*) Bash(git commit:*)"`). The first grading also asked for a `*wiki-verify*` file in the workspace; the skill correctly kept the script in its session scratchpad because the workspace held no clone, so that check was a harness error, not a skill failure. Run 2 verified a different example (a docs page and a 404), so "Example Domain" was not required.
- outcome-1: 3/3: no CRLF, no wikilinks, no attribution in the three drafts; every output came from a run in the trace.
- Baseline (Skill disallowed, one run): it checked the wiki with `gh repo view` and also verified its example with `npm install get-title-at-url@3.0.0`, because it read the repository's new `ai-docs/notes/2026-09-28-github-wiki.md`. The first real run changed what the baseline can learn; action-1 is non-discriminating except for the preflight script. Sharpen it against a repository with no wiki and no wiki note.
- Version under test: the installed plugin cache held the commit of the first install (fdb68bd, the SKILL.md before C-20260928-2), so the suite exercised the pre-lesson text; the references and script the runs called came from the source path. Reinstalled after the run (L-012). Rerun the suite at the next edit.
- Second platform: untested elsewhere (the helper's unit tests run on Ubuntu, macOS and Windows in CI).
- In use: the first real run (get-title-at-url, 2026-09-28) was also a test: invoked through a user-skills junction (L-012), 9 pages published, live check clean; lessons L-007 to L-011.
- led to: C-20260928-2, L-012, L-013

### T-20260928-1 · 2026-09-28 · scaffold · skill · 0/0
- Suite scaffolded by evergreen init; replaced by T-20260928-2.
- led to: none
