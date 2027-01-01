# Changelog: wikiwright

Every change to [SKILL.md](SKILL.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: MAINTENANCE.md.

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:` (IDs or "user request"), `files:` (file and section), and a sentence on what changed. Cite section headings, not line numbers.

### C-20270101-1 · 2027-01-01 · An update counts from the oldest version on any page; examples run without real credentials (unreleased)
- because: L-179 `footer-proves-nothing`, L-180 `throwaway-home-keeps-the-token`
- files: references/updating.md (Update mode), references/verify-examples.md (Rules for each case), LEARNINGS.md, directory/

### C-20261225-1 · 2026-12-25 · The npm template passes a page's shell snippet on without losing backslashes (unreleased)
- because: Git Bash halves doubled backslashes in a command it gets as an argument (quirkwright 0.6.0, references/escapes.md), so on Windows a snippet such as `grep 'x\\y'` was checked as another command than the page shows
- files: templates/npm/wiki-verify.template.mjs (`shell`), ../../tests/test_wikiwright.py, directory/
- The snippet travels in an environment variable that bash evaluates.

### C-20261224-1 · 2026-12-24 · `outputs` names the data blocks it did not read as output (unreleased)
- because: L-178 `unread-blocks-named`
- files: scripts/wikiwright.py (`unread_data_blocks`, `cmd_outputs`), references/checks.md, ../../tests/test_wikiwright.py, directory/
- One `note:` line per page; the exit code is unchanged, since a data block may be an input file.

### C-20261223-1 · 2026-12-23 · SKILL.md is a short guide to the eight steps, the details are on reference pages (1.8.0)
- because: the file had grown to 28,181 bytes and is loaded whole at every use. Antigravity cuts a loaded skill at 24,000 bytes (https://antigravity.google/docs/skills/, read 2026-12-22): there update mode, which stood at the end, was gone, and an update is the most frequent use.
- files: SKILL.md, references/verify-examples.md, writing-pages.md, checks.md, updating.md (new), publishing.md, page-sets.md, scripts/wikiwright.py (three help texts), tests/test_wikiwright.py (GuideTests), directory/
- SKILL.md is 12,711 bytes. Each step keeps its rule, its command and the name of the page to open; the long text moved unchanged, every old line to exactly one place. The core of an update stands in the guide as well: a small model named the update page without opening it (T-20261223-1). Tests keep the size, the links, the flags the pages name and a page for every command.

### C-20261222-5 · 2026-12-22 · `commands` reads a command group that has a name of its own (1.7.3)
- because: a tool whose usage ends in `COMMAND ...` (argparse's `metavar` for the group) was read as a tool without commands, so every command line of its wiki counted as an error and the list came out empty.
- `check` no longer calls a sound file that a sentence only names ("writes mix.wav and truth.json") a broken player. Links, addresses and tags are flagged as before.
- files: scripts/wikiwright.py (`under_placeholder`, `help_verbs`, `passes_on`, `audio_problems`), ../../tests/test_wikiwright.py, version fields.

### C-20261222-4 · 2026-12-22 · `commands` without `--version` compares a saved list under the version it names (1.7.2)
- because: T-20261222-4. Without `--version`, a list saved a second ago was called "behind the tool's help", only because its first line names a version.
- `releasecheck` also reads the version in the root `plugin.json`, which this release had almost left behind.
- files: scripts/wikiwright.py (`cmd_commands`, `cmd_releasecheck`), ../../tests/test_wikiwright.py, version fields. `--write` without `--version` still writes a page that names no version.

### C-20261222-3 · 2026-12-22 · `commands` reads the list in a tool's own description and names paths of this computer (1.7.1)
- because: T-20261222-3. Of the 75 tools named on the wikis of 53 repositories, 42 left commands without a one-line text. Some of them print the texts in their description, and the generated table had empty cells all the same.
- files: scripts/wikiwright.py (`described`, `help_verbs`, `own_paths`), references/page-sets-cli.md, ../../tests/test_wikiwright.py, version fields.

### C-20261222-2 · 2026-12-22 · `commands` compares a wiki with the tool's own help and writes the full command list (1.7.0)
- because: L-177 `wikis-fall-behind-by-omission`, T-20261222-2.
- files: scripts/wikiwright.py (`cmd_commands` and its helpers, `cmd_outputs`, `cmd_check`), SKILL.md (Step 6, Update mode), references/page-sets-cli.md ("The command list"), references/plugin-cli.md, README.md, ../../tests/test_wikiwright.py.
- An error is a command or an option on a page that the tool no longer has, or a saved list that is behind the help. A warning counts the commands and options no page names, and the commands the help itself says nothing about.
- `--write` saves the help as `Command-List.md`. The wiki of a tool with 82 commands gets all of them in 13 seconds, and the next release renews the page with the same line.

### C-20261222-1 · 2026-12-22 · `check` fails a table row that loses its last cells (1.6.0)
- because: L-176 `pipe-in-code-cuts-the-row`, R-20261222-1, T-20261222-1.
- files: scripts/wikiwright.py (`table_cells`, `table_problems`, `cmd_check`), SKILL.md (Step 6), README.md, ../../tests/test_wikiwright.py.
- A table keeps as many cells as its header has and drops the rest of a row without a message. A pipe inside a cell starts a new one, in backticks too, unless a backslash stands right before it. So the row of an options table that named `--rng python|splitmix` lost the second value and both flags after it.
- `check` names the line and the text that would be missing. A page that still holds `<BS>` is read the way `unbs` will leave it.

### C-20261221-3 · 2026-12-21 · Learnings consolidated (1.5.0)
- because: 30 active entries against a limit of 25, and 31 more that had been promoted but still stood in the file.
- files: LEARNINGS.md (L-175 `named-fix-is-owed` new), LEARNINGS-ARCHIVE.md.
- Each entry carries where its rule lives now. LEARNINGS.md went from 68 KB to 2 KB.

### C-20261221-2 · 2026-12-21 · Plugins and tools without a registry have a reference (1.5.0)
- because: L-148, L-153, L-156, L-157, L-159, L-160, L-163, L-166, L-167, L-168 (ten plugin wikis written with rules that stood only in LEARNINGS.md); L-014, L-016, L-151, L-152, L-154 and L-170 had no home in a reference either.
- files: references/plugin-cli.md (new), SKILL.md (Steps 3, 4, 6, 7), references/page-sets.md, publishing.md, nuget.md, npm-requests.md.
- The new page says what counts as the published copy when no registry has one, which pages to write (counted over 46 plugin wikis), how to write the verification program, and how to run a tool that reads a keyed service, the maintainer's computer or live public data. publishing.md's `no-wiki-repo` row now says what SKILL.md Step 1 has said since 1.0.0: make the first page in the browser, and ask only when that is not possible.

### C-20261221-1 · 2026-12-21 · Pictures are checked before and after the push, and four gaps closed (1.5.0)
- because: L-161 `wiki-images-unchecked`, L-149 `intro-window-crosses-sentence`, L-153 `python-cli-console-pages`, L-158 and L-164 (triple quotes), L-165 `data-blocks-unchecked`, the log entry of 2026-12-11 (a hook left with a dead path), T-20261221-1.
- files: scripts/wikiwright.py (`image_targets`, `exact_file`, `check_images`, `lasting_path`, `install_hook`, `is_intro`, `cmd_check`, `cmd_live`, `cmd_snippets`), ../../tests/test_wikiwright.py.
- `check` fails a page that embeds a picture the wiki does not hold, or holds under another spelling (Windows accepts `Real.png` for `real.png`; the host does not).
- `live` requests every embedded picture. github.com answers 302 for a missing one too, so it follows the redirect to the raw file (`--no-images` skips this).
- A pre-push hook installed from a git worktree names the main clone's script, since a worktree is deleted after its merge; a hook whose script is gone says so and how to install it again, where it used to blame the pages.
- `outputs` no longer reads a YAML or JSON example as output because of a word in the sentence before the one that introduces it.
- `snippets` finds page code in a triple-quoted string wherever the quotes stand, counts the input data blocks a program holds, names those none holds, and says when a page set has no program code to check.

### C-20261219-2 · 2026-12-19 · Gallery items need a description before and a recipe after (1.4.0)
- because: user request, L-174 `gallery-item-recipe`, T-20261219-2.
- files: SKILL.md (Step 5, Gallery items), scripts/wikiwright.py (`gallery_item_problems`, `cmd_check`), LEARNINGS.md, ../../tests/test_wikiwright.py, version fields.
- On any page whose name contains "gallery", `check` errors when an image line or user-attachment player has no prose line before it (back to the previous item, heading or code block) or no code block after it (before the next item or heading). Linked index thumbnails are not items.

### C-20261219-1 · 2026-12-19 · Audio as synced MP4 attachments; split long pages (1.3.0)
- because: user request (two owner rules), L-172 `wiki-audio-is-synced-mp4`, L-173 `split-long-pages`, T-20261219-1.
- files: SKILL.md (Step 5), references/audio-players.md (make the MP4, upload, check), scripts/wikiwright.py (`audio_problems`, `cmd_check` length warning, `--max-lines`, `--max-examples`), LEARNINGS.md, ../../tests/test_wikiwright.py, version fields.
- `check` errors on `.mp3`/`.wav`/`.ogg` and similar links, `<audio>`/`<video>` tags and MP4 links that are not user attachments, and warns when a page passes 250 non-blank lines or 15 images and players. The audio reference now requires a video that highlights each part as it plays and adds the PR comment-box upload route.

### C-20261206-5 · 2026-12-06 · The push runs check: pre-push hook (1.2.0)
- because: L-171 `check-runs-on-push` (a hand-edited wiki page shipped a repeated title although L-169 already said to run check).
- files: scripts/wikiwright.py (`install_hook`, `cmd_hook`, preflight clone paths, `hook` parser), SKILL.md (Step 7), LEARNINGS.md, ../../tests/test_wikiwright.py (`HookTests`), version fields.
- New `hook DIR [--full] [--remove]` writes a pre-push hook that runs `check --partial` (or the full check) and refuses the push on errors; preflight installs it in every clone it makes. A clone's own pre-push hook is left alone.

### C-20261206-4 · 2026-12-06 · Linked images are files, not pages (1.1.3)
- because: in use on the pixelwright wiki, `check` reported 18 "link to missing page images/effects/*.gif" errors for a gallery of linked images (`[![alt](img.gif)](#anchor)`) whose files exist.
- files: scripts/wikiwright.py (`cmd_check`, link loop), ../../tests/test_wikiwright.py, version fields.
- A link target ending in an image extension is checked as a file under the wiki folder ("image file not found" when absent) and never as a page.

### C-20261206-3 · 2026-12-06 · Template Linux heading passes the checker (1.1.2)
- because: in use on the artwright wiki, `wikiwright.py check` warned that the template's "Linux (Debian and Ubuntu)" heading looks like Title Case.
- files: templates/pages/Install-Tool.template.md, version fields.
- The heading is now "Linux", with the distributions named in the first line under it.

### C-20261206-2 · 2026-12-06 · Prose fixes in the Setup pages (1.1.1)
- because: everwrite tells.py found two strong bold-label findings after 1.1.0 shipped.
- files: references/prerequisites.md, templates/pages/Install-Tool.template.md, version fields.
- One list item and the template's error line no longer use a bold label with a colon.

### C-20261206-1 · 2026-12-06 · Setup pages for prerequisites (1.1.0)
- because: user request: README lines like "install Python 3.11" stop new users; every plugin wiki should walk them from a bare machine to a first run.
- files: references/prerequisites.md (new), templates/pages/Install-Tool.template.md (new), SKILL.md (Step 5), version fields.
- Wikis gain a Setup set (Getting-Started, Install-<Tool> per prerequisite with Windows/macOS/Linux steps, check and verify commands, official sources only, Troubleshooting), and README requirements link to it.

### C-20261129-2 · 2026-11-29 · No download-and-run steps (1.0.3)
- because: the Claude plugin directory refused 1.0.2: "a set-up step downloads and runs your code without pinning both its version and a checksum".
- files: templates/npm/wiki-verify.template.mjs (the oldest-Node section), references/npm.md, npm-files.md, npm-requests.md, TESTS.md, MAINTENANCE.md, RESEARCH.md, ../../README.md (Privacy), ../../tests/snippet.test.mjs, version fields.
- `OLDEST_NODE` no longer asks npx for a Node: it needs `OLDEST_NODE_BIN`, an installed binary whose `--version` must match. The references name the tools to install (by their own instructions) instead of showing npx, npm pack and corepack commands that fetch and run them.

### C-20261129-1 · 2026-11-29 · Directory edition build (1.0.2)
- because: the Claude plugin directory refuses code files, AGENTS.md and CLAUDE.md from non-Verified organizations, so the repository root could not be submitted.
- files: ../../dev/build_directory.py (new), ../../directory/ (generated), version fields.
- `python dev/build_directory.py` writes directory/: the skill's Markdown and JSON files, plugin.json with a description pointing at the GitHub repository for the CLI and the .mjs/.cs templates, the icon, LICENSE and the README with a note. It fails over 512 files or on a file over 250 KB. Submit directory/ to the Claude directory; the skill itself is unchanged.

### C-20261127-1 · 2026-11-27 · Wiki note links the per-event log folder (1.0.1)
- because: everlast 0.8.0 replaced ai-docs/log.md with ai-docs/log/, one file per event, so open PRs stop conflicting on the log.
- files: templates/wiki-note.template.md (Related line).
- The note's Related line links ../log/ instead of ../log.md.

### C-20261119-1 · 2026-11-19 · First wiki page by browser automation, not by asking (`browser-first-page`)
- because: user request (L-170).
- files: SKILL.md Step 1, LEARNINGS.md L-170.
- The agent now saves the first page itself at /wiki/_new and asks only when no browser tool is available.

### C-20261115-1 · 2026-11-15 · Learnings consolidation: 26 to 25 active (`consolidate-1115`)
- Merged L-155 `live-public-api-dated` into L-160 `live-public-sources` (same lesson: verify live against keyless public APIs; the `{{CASE:name}}` fill rule carried over). L-155's full text is in LEARNINGS-ARCHIVE.md.

### C-20261109-1 · 2026-11-09 · Release 1.0.0: stable
- because: user request
- files: SKILL.md (version), evergreen.json, scripts/wikiwright.py (VERSION), ../../plugin.json, ../../.claude-plugin/plugin.json
- No behaviour change from 0.9.4. The commands, page sets and release checks are now treated as stable; breaking changes will need a 2.0.

### C-20261026-2 · 2026-10-26 · Release 0.9.4: diffout accepts open `=== label` markers
- because: user request; m4bwav/wikiwright issue #10
- files: scripts/wikiwright.py (sections, VERSION), tests/test_wikiwright.py (DiffoutTests),
  references/page-sets.md (verification transcripts), evergreen.json, SKILL.md (version), ../../plugin.json,
  ../../.claude-plugin/plugin.json
- The closing `===` on a section marker is now optional, so verifiers that print `=== label` (editwright's)
  split by case instead of on `##` headings inside command output. Lines of bare `=` are not markers.

### C-20261026-1 · 2026-10-26 · Release 0.9.3: explicit transcript sections and graphics-wiki lessons
- because: user request; L-163, L-166 to L-168; R-20261026-1
- files: scripts/wikiwright.py (sections, VERSION), tests/test_wikiwright.py (DiffoutTests), LEARNINGS.md,
  references/page-sets.md (verification transcripts), RESEARCH.md, evergreen.json, SKILL.md (version),
  ../../plugin.json, ../../.claude-plugin/plugin.json
- diffout recognises `=== label ===` sections and keeps payload Markdown headings inside them. Legacy
  transcripts still split on `## label`. Lessons cover tag archives, persistent replay scratch and process
  ownership; preflight remains the first check. The research refresh reconfirms GitHub's documented wiki mechanics.

### C-20261011-1 · 2026-10-11 · Wikis of small repositories are not indexed by search engines (`wiki-search-indexing`)
- because: R-20261011-1
- files: references/publishing.md (The wiki is a git repository), RESEARCH.md (Current understanding, Search plan)
- The publishing reference now says a wiki under 500 stars is not indexed, so the README links it and keeps what searchers need; also the 5,000-file soft limit.

### C-20261009-2 · 2026-10-09 · The footer names live catalog listings (`footer-catalog-link`)
- because: user request
- files: references/page-sets.md (Sidebar and footer)
- A plugin or skill listed in a catalog gets a footer sentence linking the listing once it is live. everwrite's wiki got it by hand the same day (wiki 582dc2f).

### C-20261009-1 · 2026-10-09 · The footer links the registry page (`footer-registry-link`)
- because: user request
- files: templates/pages/_Footer.md, references/page-sets.md (Sidebar and footer)
- The registry page was linked only from the sidebar and Home. The footer's last sentence now names it, so every page carries it; several packages or registries are each named. The six NuGet wikis got the line by hand the same day.

### C-20261005-1 · 2026-10-05 · Release 0.9.2: root plugin.json for GitHub Copilot CLI and awesome-copilot (`copilot-manifest`)
- because: user request (list the plugin in github/awesome-copilot, whose intake gates never read `.claude-plugin/`)
- files: ../../plugin.json (new), .claude-plugin/plugin.json, SKILL.md metadata, evergreen.json and scripts/wikiwright.py (version 0.9.2)
- No behaviour change. Copilot CLI 1.0.92 installs the skill from the root manifest and `vally lint` passes; the release tag v0.9.2 is the ref awesome-copilot pins.

### C-20261003-2 · 2026-10-03 · Release 0.9.1: ready for the Claude plugin directory, launcher packages pinned (`directory-prep`)
- because: user request (submission to the Claude plugin directory and its pre-submission checklist); T-20261003-1
- files: .claude-plugin/plugin.json (version; documentationUrl to the wiki, supportUrl, privacyPolicyUrl), ../../README.md (Privacy), references/npm.md (the oldest Node in engines; TypeScript), templates/npm/wiki-verify.template.mjs (OLDEST_NODE comments), SKILL.md (Step 3 oldest-Node line; `metadata.version`), MAINTENANCE.md and RESEARCH.md (the skills.sh lookup), scripts/wikiwright.py (`VERSION`), evergreen.json (version), ../../ai-docs/decisions (the 92-character decision file name shortened to `2026-09-28-wikiwright-own-plugin.md`)
- The directory wants every package a launcher runs pinned: the docs now pass `OLDEST_NODE` an exact version (20.20.2; the template already accepted one, and a bare major still works), and name TypeScript 7.0.2 and skills 1.7.0. The README's Privacy section lists every route the skill and script use. The long decision file name broke Windows clones under deep paths (Filename too long). 0.9.1 also carries C-20261003-1 and C-20261004-1.

### C-20261004-1 · 2026-10-04 · Ignore EPIPE on child stdin in the npm templates (`stdin-epipe-guard`)
- because: L-150; CI on PR #3 failed on windows-latest 3.13 with an unhandled EPIPE
- files: templates/npm/wiki-verify.template.mjs (`run()`, `cli()`), templates/npm/host-fixture.mjs (`child()`), tests/host-fixture.test.mjs
- A stdin 'error' listener drops EPIPE from a child that exits before reading its input; any other error still throws. Local suite: 94 Python tests and 21 Node tests pass on Windows.

### C-20261003-1 · 2026-10-03 · Two lessons from the everwrite wiki: a page set for an agent-skill repository, and the `outputs` intro window (`everwrite-wiki-lessons`)
- because: the everwrite wiki run (2026-10-03, wiki a86ebc1); L-148, L-149
- files: LEARNINGS.md (L-148 `agent-skill-page-set`, L-149 `intro-window-crosses-sentence`)
- Lessons only; SKILL.md, the references and the script are unchanged. LEARNINGS.md goes from 197 to 211 lines, over the 200-line budget: the next consolidation is due.

### C-20261001-7 · 2026-10-01 · Release 0.9.0: the ninth and tenth runs, references by package kind, `scaffold nuget`, the command-line tool set tested (`release-0.9.0`)
- because: user request (the TrailerClipperLib and CachingServiceWithAOPSupport kickoff); C-20261001-1 to C-20261001-6; T-20261001-1; L-143 to L-147
- files: .claude-plugin/plugin.json, scripts/wikiwright.py (`VERSION`), SKILL.md (`metadata.version`; Steps 3 and 4 route to the new references and to `scaffold nuget`), evergreen.json (version, counts, tests, history), README.md (tested page sets, `scaffold nuget`)
- 0.9.0 gathers the entries below. `wikiwright.py releasecheck 0.9.0` checks the four version fields, this entry and T-20261001-1.
- The ninth real run (TrailerClipperLib: TrailerClipper 2.0.0 and the dotnet tool TrailerClipper.Tool, headless, installed code): 11 pages with Commands and Configuration, wiki 72e35c3, check 0 errors, outputs 104 of 104, snippets 37 of 37, net10.0, net8.0 and net48 on Windows and net10.0 in WSL, golden 148 of 148 for 1.1.0 today on net48 (2.0.0 121 and 113, every difference a named exception), repository tests 193 and 193; $14.68, 40 minutes, 193 turns. It found a crash in `tclipper -o <folder>`, fifteen inaccuracies in the shipped docs and fifteen places the skill was wrong or missing (C-20261001-3, C-20261001-4). The command-line tool sketch held with the library set in union and became a tested set.
- The tenth run (CachingServiceWithAOPSupport 2.0.0): 9 pages, wiki cfef18b, outputs 45 of 45, snippets 34 of 34, Autofac 6.5.0 and 9.3.4 on net10.0, net8.0 and net48 and net10.0 in WSL, expiry shown with margins two runs agreed on (56 of 56 sections), golden 158 of 158 for 1.0.1 today on both runtimes, API list 46 of 46, tests 48, 49, 3 and 3, consumers 6 of 6; $11.01, 28 minutes, 151 turns. Four inaccuracies, sixteen skill gaps (C-20261001-3 to C-20261001-5).
- Both runs opened only the reference files for their traits, except that the files trait pointed a NuGet run at npm-files.md (now programs-and-media.md).
- Token measurements (bytes a NuGet run reads: SKILL.md, the references it is routed to and the verification file it starts from; 0.8.0 read the whole 23,932-byte template):

| NuGet kind | 0.8.0 | 0.9.0 | Change |
|---|---:|---:|---:|
| Library, no traits | 80,970 | 63,217 | -22% |
| Children, golden, time (CachingServiceWithAOPSupport) | 80,970 | 89,009 | +10% |
| Library and tool, children, golden, programs and media (TrailerClipperLib) | 80,970 | 100,723 | +24% |
| Requests and children (IsImageUrlDotNet) | 80,970 | 91,615 | +13% |

  The kinds that grew now get the child builder, the tool section, the time and media guidance and the golden notes that both runs wrote by hand (the tenth run rewrote the child machinery the template hid inside its requests block). The requests scaffold (34,059 bytes) is larger than the old whole template: trimming it is open work. npm runs read 17% to 29% less (C-20261001-1). LEARNINGS.md went from 37,314 bytes and about 229 lines at 0.8.0 to 36,606 bytes and 197 lines with five more lessons.
- Tests: 94 unit tests, the node kit and snippet suites, and the suite T-20261001-1.

### C-20261001-6 · 2026-10-01 · LEARNINGS.md under budget again after the runs' lessons (`learnings-consolidation-3`)
- because: L-143 to L-147 took LEARNINGS.md to 222 lines; the 200-line budget
- files: LEARNINGS.md (L-013, L-015, L-120, L-144 to L-147 shortened on promotion; L-143 merged into L-144), LEARNINGS-ARCHIVE.md (a section with the full text of the eight entries, copied before the change)
- Each promoted entry keeps its Rule, Evidence and a Status naming where the rule now lives (the NuGet template's `children` and `tool` sections, nuget.md, programs-and-media.md, time-and-state.md, golden-captures.md, `check --partial`, run-action.sh). 222 lines to 197; backslashes in both files 12 before and after, no CR.

### C-20261001-5 · 2026-10-01 · `check` reads names the prose capitalizes as names, not Title Case (`proper-noun-headings`)
- because: the tenth run's report (CachingServiceWithAOPSupport, item 12): `check` warned "Title Case" on "Runs on .NET Framework, .NET 8 and Linux", a sentence-case heading of proper nouns, and the run reworded a correct heading to clear it
- files: scripts/wikiwright.py (`is_title_case()`, new `proper_nouns()`, `cmd_check`); tests/test_wikiwright.py (`test_proper_nouns_are_not_title_case`)
- A heading warns only when its later long words are all capitalized and at least one of them is not a word the same page's prose capitalizes mid-sentence (outside headings, code and inline code; not after `.`, `!`, `?` or `:`). "Which Runtimes Were Tested" still warns. The four NuGet and npm wikis checked today (CachingServiceWithAOPSupport, TrailerClipperLib, get-title-at-url, IsImageUrlDotNet) stay at 0 warnings. 88 unit tests.

### C-20261001-4 · 2026-10-01 · The command-line tool set tested, programs and media, time and state, two-package repositories (`ninth-tenth-run-references`)
- because: the ninth and tenth real runs (2026-09-30), TrailerClipperLib (a NuGet library and the dotnet tool `tclipper`, which run ffmpeg and write media files; report items tc 1, 5, 6, 8, 9, 10, 12, 13, 15 and its "Command-line tool sketch" section) and CachingServiceWithAOPSupport (Autofac and Castle caching with time-dependent output; cs 5, 6, 9, 11); L-120 `bisect-the-harness`, L-132 `linux-run-for-paths`
- files: references/page-sets-cli.md (Command-line tool: now a tested set with its page table and the sketch's gaps; Library with a command line: the Linux-run exception); references/programs-and-media.md (new); references/time-and-state.md (new); references/golden-captures.md (the NuGet paragraph: "usually" one recording per runtime, and a new paragraph on the two NuGet captures); references/page-sets.md (intro list, kinds table, the trait list, Not yet covered, conventions, the `outputs` markers, Related)
- What changed: the Command-line tool section was an untested sketch; TrailerClipper.Tool's run tested it and named what it lacked: the union with the library set for a repository that ships both, Configuration covering how the tool finds an external program and how it differs from the library, side-effect commands verified only through the code's own seams, tool-path install, list and uninstall with the package's contents, and no completion section when the tool has none. The Linux-run rule gained its exception for a Windows-only runtime or old version (tc 9). Two trait files are new, each from one run, because no reference covered an external program, media output or a NuGet package that writes files (tc 1, 5, 6, 13, 15), or time-dependent output and process-global state (cs 5, 6). golden-captures.md now covers a capture that prints one recording, TEMP redirection, NU1605, the hard-coded header, the Framework reference on net48, comparing by group and name, the bisected 1.1.0-on-net10.0 case and both runs' numbers (tc 10, cs 9). page-sets.md lists twelve wikis, drops the command-line tool from "Not yet covered", adds the two-package footer, sidebar and `registry` rule (tc 8) and the usage-synopsis skip marker (tc 12). SKILL.md, nuget.md, nuget-requests.md, npm*.md, the templates and the script are unchanged; the routing lines for SKILL.md Steps 3 and 4 are left for a separate change.
- Bytes (`wc -c`, before and after): page-sets.md 14,984 to 16,839; page-sets-cli.md 2,998 to 6,464; golden-captures.md 8,722 to 10,901; programs-and-media.md new, 3,216; time-and-state.md new, 2,427; this file 76,034 to 79,967 with this entry. SKILL.md (23,329) and nuget.md (6,875) unchanged.
- What a run reads, SKILL.md plus the references its traits call for, tokens at 4 bytes each. The tool run's "before" is what the routing sent the ninth run to (npm-files.md); "after" assumes the recommended routing, with programs-and-media.md in its place:

| Kind | Before bytes | Before tokens | After bytes | After tokens | Change |
|---|---:|---:|---:|---:|---:|
| NuGet library (page-sets, nuget) | 45,188 | 11,297 | 47,043 | 11,760 | +4.1% |
| NuGet library with golden captures (adds golden-captures) | 53,910 | 13,477 | 57,944 | 14,486 | +7.5% |
| NuGet tool that runs a program and writes media, with golden (page-sets, page-sets-cli, nuget, golden-captures, npm-files then programs-and-media) | 61,986 | 15,496 | 67,624 | 16,906 | +9.1% |
| NuGet time-dependent library with golden (adds time-and-state) | 53,910 | 13,477 | 60,371 | 15,092 | +12.0% |

- Tests: `python tests/test_wikiwright.py`, 87 of 87 passed; a scratch link check of SKILL.md and the thirteen references (122 relative links and anchors, GitHub slugs, 0 broken); everwrite tells.py 0 strong on the five changed or new references and this file. No version bump.

### C-20261001-3 · 2026-10-01 · The NuGet template in sections, `scaffold nuget`, children without requests, a tool section (`nuget-sections`)
- because: the ninth run's report (TrailerClipperLib, a library and the dotnet tool `tclipper`; items tc 2, 3, 4, 11, 13, and tc 5, 6, 7, 15 in part) and the tenth run's report (CachingServiceWithAOPSupport, Autofac and Castle; items cs 1, 2, 3, 4, 5, 7, 8, 10), both 2026-09-30; L-137, L-143
- files: templates/nuget/wiki-verify.template.cs (sections children, requests, fsharp, tool; core Run, Start, Mask, Installed); scripts/wikiwright.py (`scaffold nuget`, usage text); tests/test_wikiwright.py (TemplateTests' NuGet tests rewritten for the markers, `test_nuget_template_children_and_tool`, ScaffoldNugetTests); references/nuget.md ("The verification program", Traps); references/nuget-requests.md (the requests section, the harness gate, the F# gate's section)
- What changed: the NuGet template has the npm template's nesting `// ===== section: NAME =====` / `// ===== end: NAME =====` markers, so `trim_sections()` cuts it. `wikiwright.py scaffold nuget ID VERSION --namespace NS --type T [--children net48,net8.0] [--requests] [--fsharp] [--tool ID:COMMAND]` writes `wiki-verify.cs` filled in and cut, refuses to overwrite without `--force`, and leaves the gate's calls as `TODO_` names that do not compile. The child builder moved out of the requests blocks into a children section a package without requests keeps (tc 2, cs 1). Each example is a whole program, its own file in a child app through `#:include`, statements wrapped in a method and types kept global, so printed type names carry no wrapper namespace (cs 3, 4). Examples that declare one type name go to separate apps, a page's own file-based app runs with its own `#:` lines (L-143), and each example runs in its own process (cs 5). A config is a framework plus extra `#:` lines, so the ends of a dependency range each get a config (cs 7). `installed` lines print each named dependency's informational and file versions and its lib folder from `TargetFrameworkAttribute` (cs 7, 8). `Run()` closes stdin (tc 3). `Mask()` takes regular expressions and per-call pairs (tc 13). The tool section installs with `--tool-path` into scratch, lists, uninstalls from a second folder, lists the package's files, and has `Term()`, `Fresh()` and `Listing()` (tc 4, and tc 5, 6, 7 in part). The requests route is unchanged except that the .NET Framework proxy is set in each child's module initializer. nuget.md gained the run facts: TEMP and the runfile folder, Git Bash backslashes, invariant globalization before the first dotnet call (tc 11, cs 10), Assembly.Location (cs 8), dependency ranges, and `Deterministic=false` against Smart App Control.
- Why one process and `#:include`: one process per example is what stops `MemoryCache.Default` carrying over. One file per example keeps each example's using lines to itself, and global types keep printed names as the page's. `#:include` ran on SDK 10.0.401 (2026-10-01).
- Proved in scratch (one `dotnet run` at a time, restores from nuget.org only): (a) CachingServiceWithAOPSupport 2.0.0 with `--children net48,net8.0` and a config pinning Autofac 9.3.4, two examples from that run's pages declaring an interface and classes. It printed `Shelf;Find;...` with no wrapper namespace on net10.0, net48, net8.0 and Autofac 9.3.4, and per child the runtime and the versions and lib folders (Autofac 6.5.0 or 9.3.4, DynamicProxy 7.1.0, Castle.Core 5.1.1, net48's Castle.Core from lib net462). Two runs were identical (diffout 13 of 13 sections). (b) TrailerClipper 2.0.0 with `--tool TrailerClipper.Tool:tclipper`: install, list and uninstall transcripts, the store listing, `tclipper -h`, and one clip of a 3-second `ffmpeg -f lavfi -i sine=d=3` tone (3.000000 s in, 2.000000 s out, `<cwd>` masked), all through `Term()`, never `-g` or `--install-ffmpeg`. (c) IsImageUrlDotNet 2.0.0 with `--requests --children net48`: the gate passed on net10.0 and net48 (4 throws, 4 refusals each), two examples answered from `images.test`, and the stand-in saw only `gate.invalid` and `images.test`. A further check covered a repeated type name (a second child app), a page's file-based app, one that does not build (its CS0103 printed as the output) and a file-scoped namespace.
- Measured with `wc -c`: the template went from 23,932 bytes (one file, read whole and cut by hand) to 42,477 with every section. Scaffolded: core alone 10,199; `--fsharp` 10,883; `--tool` 14,650 (TrailerClipper); `--children net48,net8.0` 22,833 (CachingServiceWithAOPSupport); `--requests --children net48` 34,245 (IsImageUrlDotNet); every section 41,548. A NuGet library without requests now reads 10 to 23 KB of program where both runs read 24 KB, about 15 KB of it requests machinery.
- Smart App Control refused an Autofac 9.3.4 child and once the program itself; `#:property Deterministic=false` (a config line, or in the program) gave new bytes and cleared both. FFMpegCore reports informational version 1.0.0 with file version 5.0.0.0, hence the file version on every `installed` line.
- Left: SKILL.md Step 4's template sentence (recommended text in the session report), time-dependent output (cs 6), a NuGet golden comparator (cs 9, tc 10), per-config Linux comparison (cs 11), and tc 1, 8, 9, 12, 14, cs 12 to 16. Tests: 93 unit tests (86 before). No version bump.

### C-20261001-2 · 2026-10-01 · LEARNINGS.md back under budget (`learnings-consolidation-2`)
- because: ai-docs/HANDOFF.md open work item 8; the 200-line budget for active learnings (MAINTENANCE.md "Links and budgets"), which LEARNINGS.md passed at 228 lines
- files: LEARNINGS.md (header; L-002, L-011, L-110, L-130, L-137, L-141, L-142; L-109, L-132, L-136, L-138 and L-140 removed as merged); LEARNINGS-ARCHIVE.md (header; new "Merged (2026-10-01)" list; new "Full text of shortened and merged entries (2026-10-01 consolidation)"; the `Related:` line moved to the end of the file); evergreen.json (`counts.learnings`)
- What changed, entry by entry, following C-20260929-12 (the full text of each of the 12 entries touched went to the archive first, copied from the file in binary mode as it stood at 6404dfe):
  - Merged entries that state the same rule or cover the same mechanism, each survivor naming what it absorbed: L-109 `record-is-not-state` into L-002 `first-page-click` (run preflight whatever the overlay says); L-136 `zero-checked-passes` into L-110 `outputs-in-comments` (what `outputs` recognises, and its count); L-138 `refuse-by-answering` and L-140 `fsi-resolution-cache` into L-137 `dotnet-request-route` (the .NET stand-in route, its refusal and the fsi warm-up, all in nuget-requests.md and the NuGet template); L-132 `linux-run-for-paths` into L-130 `file-writing-package` (npm-files.md, the same run). Helpful counts were added together.
  - Shortened promoted entries to their Rule, Evidence (where the rule now lives) and Status: L-142 (Trigger, Hypothesis and Scope to the archive) and L-141, promoted in bookkeeping only (its rule has been in the template's `runSnippet` since C-20260930-8 while its status still said active). L-011's 2026-09-30 Update became one clause of its Rule, with golden-captures.md ("Synchronous golden captures") in its Evidence.
  - Retired nothing. L-143 (newest) is whole; the eight active entries (L-012 to L-017, L-120, L-143) are unchanged. No ID was renumbered.
  - Evidence pointers checked against the split references (C-20261001-1): every section an Evidence line names exists in the file it names; the merged entries' evidence now names nuget-requests.md, nuget.md (Traps), page-sets.md ("How `wikiwright.py outputs` reads a page") and golden-captures.md.
- Numbers, before and after (`wc -l`, `wc -c`):
  - LEARNINGS.md: 228 lines and 38,838 bytes, now 194 lines and 36,251 bytes. Entries 37 (9 active, 28 promoted), now 32 (8 active, 24 promoted); `counts.learnings` 36 (one behind) to 32.
  - LEARNINGS-ARCHIVE.md: 588 lines and 97,826 bytes, now 676 lines and 110,306 bytes.
  - Backslashes: 1 and 11 before, 0 and 12 after (L-142's Trigger, which quotes an escaped check mark, moved to the archive byte for byte); 12 in total both times. CR bytes: 0 in both files before and after.
- Checks: every ID and code name of the 37 entries resolves in LEARNINGS.md or the archive, each merged ID in its survivor's "Merges" list and in the archive's merged list; every L- citation in the repository resolves (the two exceptions predate this change: TESTS.md T-20260929-3's deliberate renumbering note and the log's package-modernize:L-025). `python tests/test_wikiwright.py` passes. No version bump.

### C-20261001-1 · 2026-10-01 · References split by package kind (`references-by-kind`)
- because: ai-docs/HANDOFF.md open work item 1; the eighth run's measurement (about 60% of npm.md and page-sets.md, 43 KB read, did not apply to an npm library without requests or files); C-20260930-10
- files: references/npm.md (core: registry facts, the scratch project, the CLI against the fixture, the oldest Node, complementary tools, other runtimes, traps); references/npm-requests.md (new: Rules for requests, Packages that request by host name through their dependencies, Golden captures that record through a proxy with TLS); references/npm-files.md (new: Packages that write files); references/golden-captures.md (new: page-sets.md's Golden captures, npm.md's golden replay paragraph and Synchronous golden captures, the golden trap); references/page-sets.md (core: the runs and kinds table, Why a wiki, Library, Not yet covered, conventions, how `outputs` and `snippets` read a page, sidebar and footer); references/page-sets-cli.md (new: Library with a command line, Command-line tool); references/page-sets-seeded.md (new: Deterministic or seeded output); references/nuget.md (core) and references/nuget-requests.md (new: Packages that make requests); SKILL.md (Steps 2, 3, 4 and 6 name the file per trait; the golden bullet points to golden-captures.md); templates/npm/wiki-verify.template.mjs, file-tree.mjs, host-fixture.mjs, templates/nuget/wiki-verify.template.cs (comment pointers); LEARNINGS.md (evidence pointers of L-011, L-019, L-116, L-120, L-130, L-131, L-132, L-140); AGENTS.md (what `references/` holds)
- What changed: text moved, not rewritten. Each core file names the trait files under its heading, and each new file opens with one line saying when to read it and ends with a `Related:` line. The links that had to change after a move now point at the new file and anchor (the four proxy changes are `npm-requests.md#golden-captures-that-record-through-a-proxy-with-tls`). The npm "CLI against the fixture" bullet became a core section, since a CLI without requests needs `term()` and the closed stdin too. SKILL.md went from 3,561 to 3,554 words (23,170 to 23,329 bytes, the longer link paths). The scaffold's printed next steps name no reference, so they are unchanged.
- Measured with `wc -c`, counting SKILL.md and every reference a run of that kind is told to read (hosts.md and publishing.md left out, as they are read only on another host or when preflight says so); tokens at 4 bytes each:

| Kind | Before bytes | Before tokens | After bytes | After tokens | Change |
|---|---:|---:|---:|---:|---:|
| (a) npm library, no CLI, requests or files | 74,614 | 18,654 | 52,846 | 13,212 | -29% |
| (b) npm library with a CLI | 74,614 | 18,654 | 55,844 | 13,961 | -25% |
| (c) npm package that makes requests | 74,614 | 18,654 | 59,451 | 14,863 | -20% |
| (d) npm package that writes files (with the CLI page set) | 74,614 | 18,654 | 60,922 | 15,230 | -18% |
| (e) npm with a golden capture | 74,614 | 18,654 | 61,568 | 15,392 | -17% |
| (f) NuGet library | 57,038 | 14,260 | 45,188 | 11,297 | -21% |
| (g) NuGet library that makes requests | 57,038 | 14,260 | 48,888 | 12,222 | -14% |
| (h) command-line tool (dotnet tool) | 57,038 | 14,260 | 48,186 | 12,046 | -16% |
| (i) npm seeded library with golden (seeded-random-utilities) | 74,614 | 18,654 | 62,818 | 15,704 | -16% |
| (j) npm CLI, requests by host, golden (markdown-plain-link-replacer) | 74,614 | 18,654 | 71,171 | 17,793 | -5% |
| (k) every npm trait at once | 74,614 | 18,654 | 77,499 | 19,375 | +4% |

- For kind (a) the references alone went from 51,444 bytes (npm.md 27,726, page-sets.md 23,718) to 29,517 (14,533 and 14,984), 43% less. The split costs about 2.9 KB of headings, when-to-read lines and `Related:` lines, so a package with every trait reads 4% more than before. nuget.md went from 10,150 to 6,875 bytes, nuget-requests.md is 3,700. The npm template went from 25,524 to 25,516 bytes (comment pointers only, in its requests and golden sections), so the no-flag scaffold is unchanged.
- Tests: 86 unit tests; a scratch link check of SKILL.md, the references, LEARNINGS.md and this file (113 relative links and anchors, GitHub slugs, 0 broken); everwrite tells.py 0 strong on SKILL.md and the nine changed or new references. No version bump.

### C-20260930-10 · 2026-09-30 · Release 0.8.0: the eighth run, `scaffold`, both golden formats, a TypeScript matrix, the fsi gate (`release-0.8.0`)
- because: user request (the 0.8.0 kickoff); C-20260930-6 to C-20260930-9; T-20260930-3; L-140 to L-142, L-131
- files: .claude-plugin/plugin.json, scripts/wikiwright.py (`VERSION`), SKILL.md (`metadata.version`), evergreen.json (version, counts, tests, history)
- 0.8.0 gathers the entries below. `wikiwright.py releasecheck 0.8.0` checks the four version fields, this entry and T-20260930-3.
- The eighth real run (replace-string-at-position 2.0.0, headless, installed code with `scaffold`): 9 pages, wiki 21af852, check 0 errors, outputs 48 of 48 on Node 24 and 20, snippets 34 of 34 (the first npm wiki the gate covers), golden 71 of 71 on 1.0.4 today and 26 identical against 2.0.0, live 9 pages and 18 anchor links clean, repository tests 177 of 177. It listed twelve places where the skill was wrong or missing; items 1 to 5 and 8 became C-20260930-8, items 6, 7 and 9 to 12 C-20260930-9. Its mutation test: `snippets` caught 4 of 4 changed code blocks that `outputs` missed.
- The suite found a template bug before the run could: under TypeScript 7.0.2 `snippet()`'s `require.resolve('typescript/bin/tsc')` threw, so 0.7.1 and 0.7.2 could not compile a TypeScript snippet with the current TypeScript (L-141; a test now fails on the 0.7.2 template).
- Token savings, measured:
  - `scaffold`: a run reads a 12,722-byte script (about 3,200 tokens) for a library without requests or files, where it read the 25,524-byte template (about 6,400); 18,552 with `--golden`. It skips the copy, two placeholder edits and five section deletions, whose `old_string` alone was about 9 KB.
  - The eighth run: $7.37, 18 minutes, 128 turns (the seventh $10.13, 34 minutes, 145 turns; the sixth $15.59, 49 minutes, 229 turns). Its 1,821,639-byte trace was read as an 8,396-byte digest.
  - `registry` prints last week's downloads per version in one more line (+107 bytes on replace-string-at-position), where the run fetched api.npmjs.org by hand.
  - The suite: nine action runs $20.89, triggers and decoys $2.30, ten lines into the session. Four subagents built the changes in worktrees, about 725,000 tokens of their own kept out of the main context.
  - What grew: references/npm.md 20,220 to 27,726 bytes (TypeScript 7, synchronous captures, the scaffold flags); page-sets.md 21,258 to 23,718; nuget.md 8,338 to 10,150; SKILL.md 3,448 to 3,561 words; the npm template 20,170 to 25,524 (which `scaffold` now trims). The run measured that about 60% of the two references it read did not apply to its package: splitting them by package kind is the next saving.
- Tests: the unit tests and the three node suites on the three systems.

### C-20260930-9 · 2026-09-30 · Registry downloads per version, a grader that writes UTF-8, and the eighth run's docs (`eighth-run-docs`)
- because: the eighth run's report (replace-string-at-position 2.0.0) items 6, 7, 9, 10, 11 and 12, and its `--digest` crash; L-011, L-142
- files: scripts/wikiwright.py (`registry`: `npm_survey`, `by_version_line()`, `render_npm`, the usage text; `Reader` closes HTTPError responses); evals/grade-action.py (`utf8_streams()`); tests/test_wikiwright.py (`RegistryTests`, `test_grader_digest_writes_utf8_to_a_pipe`); templates/wiki-note.template.md (How it was published; Updating the wiki later, step 3); SKILL.md (Step 4, the golden bullet; Step 8); references/page-sets.md (intro list, the kinds table, Library, Golden captures, Not yet covered); references/npm.md (Registry facts for the survey; the scaffold measurement in The scratch project; Synchronous golden captures, new; Other runtimes and package managers); LEARNINGS.md (L-011 updated, L-142)
- What changed and why:
  - `registry` for npm prints one more line: last week's downloads per version, most first, eight versions then the rest summed and how many had none. page-sets.md asks Versions and upgrading for each old version's downloads, and the eighth run read `api.npmjs.org/versions/<name>/last-week` by hand (item 7). The endpoint leaves out versions with no downloads and needs a scoped name encoded whole; a failure prints its HTTP status.
  - The grader reconfigures stdout and stderr to UTF-8: with stdout redirected on Windows and `PYTHONIOENCODING` unset, `--digest` died on a check mark in the trace. `diffout` had the same crash on 2026-09-29 (L-142).
  - The note template's update step 3 names `snippets` beside `outputs`, and "How it was published" has wording for a run told to commit and not push: whoever pushes runs `live` (item 6). Step 8 says so in one clause.
  - Golden guidance (item 11): compare by parsed value, never bytes (an older capture holds raw UTF-8, package-modernize's current template writes ASCII escapes); leave the header (`captured`, `node`) out and compare `quirks` apart; report unnamed cases by index and arguments; a synchronous capture replays against the new major with no patches, so the four changes in npm.md are for requesting captures only. The comparator itself is the npm template's (a separate change).
  - page-sets.md records replace-string-at-position as the second npm library without a CLI and the first npm wiki gated by `snippets`, and states what the gates do not check: prose, tables hand-copied from output, and which output belongs to which block (item 12).
  - npm.md's scaffold figures say what was measured and when (no flags, before the eighth run; 14,274 bytes with `--golden 1.0.4`), so they cannot read as the eighth run's record (item 9); npm 11.16's `allowScripts` blocks deno's postinstall and the binary still works (item 10).
- Measured: `registry` output for replace-string-at-position went from 892 to 999 bytes and for get-title-at-url from 1,191 to 1,361 (three requests in place of two). The new grader test fails on the 0.7.2 grader with the eighth run's `UnicodeEncodeError` and passes now. 84 unit tests.

### C-20260930-8 · 2026-09-30 · The npm template does what the eighth run added by hand: both golden formats, old versions and a TypeScript matrix in snippet(), no DEP0190 (`eighth-run-template`)
- because: the eighth run's report (replace-string-at-position 2.0.0, a synchronous golden capture of 1.0.4), items 1 to 5 and 8 of "Where the skill's instructions, template or references were wrong, missing or confusing"; L-017, L-113, L-131, L-141
- files: templates/npm/wiki-verify.template.mjs (header; `run()` comment; `runSnippet()`: `dir`, `ext`, `typescript`, `--noEmit`; the Old majors comment; the golden section: required files, `compareResults()`, `compareViews()`; the `OLDEST_NODE` npx call); scripts/wikiwright.py (`scaffold` writes package.json; its usage text and next steps); tests/snippet.test.mjs (stand-in compilers, the matrix, `dir`, DEP0190); tests/test_wikiwright.py (`ScaffoldTests`: package.json and both golden formats end to end; the golden signs; the snippet-helper pieces); references/npm.md (The scratch project, The oldest Node in engines, Traps)
- What changed and why:
  - Item 1: the header still said `npm init -y`, which L-017 forbids. `scaffold` now writes `{"private": true}` as package.json beside the script when the folder has none, and never replaces one. Every run needs that file, and a folder without one makes `npm install` install into the nearest parent holding `package.json` or `node_modules` (`npm prefix` in an empty subfolder printed its parent). The header says so, and says to use the editor for a copy made by hand.
  - Items 2 and 3: the golden comparison read only the network format and threw a TypeError on package-modernize's synchronous one. The golden section now has two comparators and picks one at run time from the golden file's shape (a case with `results` is synchronous); a `--golden` flag variant could not tell, since the scaffold never reads the repository. The synchronous one matches cases by index, method and encoded arguments, compares results as parsed values (an older capture holds raw UTF-8, the current capture template writes ASCII escapes), leaves out `captured` and `node`, and prints each other header field and each quirk on its own line. `HELPERS` is gone: the section reads the capture's `require('./...')` lines, follows them through the helpers, skips a require with no file in GOLDEN (`capture-proxy.cjs` in a capture without fixtures) and prints the list.
  - Item 4: `snippet()` takes `dir`, the folder the file is written to and run from, so the page's own import resolves against `OLD/node_modules` and one page text runs against both versions.
  - Item 5: `type: 'typescript'` takes `ext` (`.mts`, `.cts`, `.ts`), `typescript` (the compiler's folder in node_modules, for an alias such as `typescript6@npm:typescript@6`) and treats `--noEmit` in `tsc` as type-check only. The first line is now `tsc <version>: exit <code>`, so a matrix names each compiler. The run's `tsCase()` became options, not a second helper. npm.md records what TypeScript 7.0.2 refuses (TS5108 for `node10` and `esModuleInterop: false`, with or without `--ignoreDeprecations`) and that it still emits the JavaScript after refusing.
  - Item 8: the `OLDEST_NODE` npx call is one command string with `shell: true` and an empty argument array (after a check that `OLDEST_NODE` is a version), which Node 24 does not warn about. `run()`'s comment says the same for other shims.
- Measured: the template went from 21,246 to 25,524 bytes; the scaffold for replace-string-at-position 2.0.0 from 11,303 to 12,722 bytes with no flags and from 14,274 to 18,552 with `--golden 1.0.4`; npm.md from 21,691 to 25,339. Scaffolded with `--golden 1.0.4` and filled with three page texts (ESM, a CommonJS page run from `OLD/snippets` and from `snippets`, a TypeScript page in four setups under 7.0.2 and 6.0.3), the unadapted comparator printed `results: 71 identical, 0 differ` for 1.0.4 today and `results: 26 identical, 45 differ` (13 RangeError, 32 TypeError, three quirks changed) for 2.0.0, the run's numbers, with `codec.cjs` found from the capture. TypeScript 7.0.2 exited 2 with TS5108 on `node10` and on `esModuleInterop false`, 6.0.3 exited 0 on both; `nodenext` and `bundler --noEmit` exited 0 on both. With `OLDEST_NODE=20` stderr was empty where the old template printed DEP0190, and the Node 20.20.2 rerun exited 0 with the same golden counts.
- Tests: 84 unit tests; `node --test` over the three kit and snippet files, 21 pass and 1 skipped on Windows. Each new test fails on the old template.

### C-20260930-7 · 2026-09-30 · `wikiwright.py scaffold` writes the npm script filled in and cut to the package's sections (`scaffold`)
- because: user request (the 0.8.0 kickoff: save tokens in Step 4)
- files: scripts/wikiwright.py (`scaffold`, `trim_sections()`); templates/npm/wiki-verify.template.mjs (section markers; the bin guard; `closers` moved into the fixture-server section); tests/test_wikiwright.py (`ScaffoldTests`); SKILL.md (Step 4); references/npm.md (The scratch project); AGENTS.md; README.md
- A run used to read the 20 KB template, fill `{{PACKAGE}}` and `{{VERSION}}` by hand and delete the sections its package did not need, one Edit call each. The template now marks its optional sections (`bin`, `requests`, `by-host`, `files`, `golden`, `example`) with nesting `// ===== section: NAME =====` lines and still runs unchanged. `scaffold npm PACKAGE VERSION` keeps the core plus the sections its flags name, switches the by-host block on, fills the placeholders, copies `host-fixture.mjs` or `file-tree.mjs` beside the script and refuses to overwrite without `--force`. The planned `--oldest-node` flag was left out: that section does nothing unless `OLDEST_NODE` is set, and Step 4 wants the rerun for every package, so it stays in the core. `cli()` and `term()` went behind `--bin`: they are 1,916 bytes (about 480 tokens), and a `typeof cli === 'undefined'` guard stops a script scaffolded without `--bin` for a package that has one.
- Measured: the template was 20,170 bytes and is 21,140 with its markers; the no-flag script for replace-string-at-position 2.0.0 is 11,197 bytes, about 2,800 tokens against 5,000 for the template read before. With two README snippets added it printed `'232'`, `'See https://example.com and <link>.'` and `232` (CommonJS). That run needed none of the seven calls the old route made (a copy, two placeholder fills, five section deletions) and none of the roughly 9 KB of deleted text those deletions sent as `old_string`. The `--requests`, `--files`, `--golden 1.0.0` and all-flags scripts pass `node --check`, and the `--requests` and all-flags ones ran to exit 0 (the all-flags guard refused 4 of 4 requests to `.invalid` hosts).

### C-20260930-6 · 2026-09-30 · The fsi `.invalid` gate is code in the NuGet template, run for real (`fsx-gate`)
- because: user request (the F# route's gate existed only as a comment and had never run); L-137, L-138; L-140
- files: templates/nuget/wiki-verify.template.cs (header; requests block 1: `gateCalls`, the delimited F# section with the warm-up, the fsi gate and `fsSnippets`; `Fsi()` beside `Run()`; `Run()` trims stderr; requests block 2: `RunFsx()`, `Gate()`; the pages' F# example uses `Fsi()`); references/nuget.md (the F# bullet, Packages that make requests, Traps); tests/test_wikiwright.py (`test_nuget_template_fsi_gate`, the request-route test checks `Gate()`); LEARNINGS.md (L-140; L-137 confirmed)
- What changed and why:
  - The F# lines were comments that could not compile (they named `warmFsx` and `fsx`, defined nowhere or later), and the gate for fsi was a sentence. The F# section is now code between `// ----- F# (dotnet fsi)` and `// ----- end of F# -----`: a warm-up (the `#r` line and a `printfn`) without the proxy variables, then an `.fsx` gate under the proxy asking `http://gate.invalid/` and `https://gate.invalid/` on the default client and on `new HttpClient()`, then the pages' F# that requests. A run with no such F# deletes the section.
  - Both routes go through one `Gate()`: every call threw, and the stand-in logged exactly `gateCalls` requests (4, or 2 for a call that takes no client), all to `gate.invalid`, or exit 1. The old check counted only `gate.invalid` lines, so a restore that reached the stand-in did not fail it.
  - `Fsi()` writes `<scratch>/fsx/<name>.fsx` with LF and runs `dotnet fsi --quiet` from that folder, so warnings name the file without a path. `Run()` trims stderr: fsi pads its errors with blank lines.
  - fsi quirks found, now in nuget.md and the comments: fsi reads `HTTP_PROXY`/`HTTPS_PROXY`; it caches each resolved `#r` set in `~/.packagemanagement/nuget/Cache` and never restores it again (L-140); an https route from F# needs its own client trusting the stand-in's thumbprint (the F# line is in a comment); Smart App Control can refuse a freshly built DLL, and the gate fails closed on it.
- Measured: filled for IsImageUrlDotNet 2.0.0 from nuget.org (C# gate on net10.0, fsi gate, an F# case on `http://api.test/item`, an F# harness row on `https://secure.test/item`, a C# redirect case): exit 0, both gates 4 throws and 4 stand-in lines, two runs byte-identical. Negative variants: fsi gate without the proxy variables, exit 1 ("stand-in: no request"); no warm-up with a new set and empty package and HTTP caches, exit 1 (6 refused CONNECTs to api.nuget.org, NU1301); the same with the warm-up, exit 0. With the F# section cut, and with both requests blocks cut, the filled copy builds and runs. The template grew from 20,869 to 23,953 bytes (the F# section is 1,977), its header from 1,837 to 1,847; nuget.md from 8,338 to 10,150.
- Tests: 76 unit tests.

### C-20260930-5 · 2026-09-30 · Release 0.7.2: the page title is printed once (`release-0.7.2`)
- because: C-20260930-4; T-20260930-2
- files: .claude-plugin/plugin.json, scripts/wikiwright.py (`VERSION`), SKILL.md (`metadata.version`), evergreen.json (version, counts, history)
- `wikiwright.py releasecheck 0.7.2` checks the four version fields, this entry and T-20260930-2.

### C-20260930-4 · 2026-09-30 · A page never repeats the title the host prints (`title-printed-once`)
- because: user request (on get-title-at-url's wiki: "Getting Started" printed by GitHub, then the page's own "Getting started"; "saying the same thing twice exactly is a mistake most humans wouldn't make"); L-139
- files: scripts/wikiwright.py (`check`: a first heading with the file-name title's words, and a heading straight under one with the same words, are errors; `same_words_key()`); tests/test_wikiwright.py (`test_title_printed_once`; the fixtures no longer open with their title); references/page-sets.md (Conventions: the rule, which used to allow a `#` heading repeating the title); SKILL.md (Step 5); LEARNINGS.md (L-139; L-136 to L-138 shortened to their rule, full text in LEARNINGS-ARCHIVE.md); everwrite's checker gained the same tell (`repeated-heading`, `--wiki`; its C-20260930-1)
- page-sets.md had said a page may start "with a `#` heading that repeats the title", so five of the nine wikis did: 44 pages across get-title-at-url, is-an-image-url, markdown-plain-link-replacer, JsonPrettyPrinter and RandomNameGeneratorLibrary. Each wiki was fixed the same day (the first heading and its blank line removed, the footer date moved) and passed `check` and `live`.

### C-20260930-3 · 2026-09-30 · Release 0.7.1: npm snippets as text (`release-0.7.1`)
- because: user request ("keep going" after 0.7.0); C-20260930-1, C-20260930-2; T-20260930-1
- files: .claude-plugin/plugin.json, scripts/wikiwright.py (`VERSION`), SKILL.md (`metadata.version`), evergreen.json (version, counts, tests, history)
- 0.7.1 gathers the two entries below. `wikiwright.py releasecheck 0.7.1` checks the four version fields, this entry and T-20260930-1.
- Measured: `snippets` on get-title-at-url's pages went from 0 of 5 blocks with the saved 0.7.0-era script to 5 of 5 with the helper; the npm template grew from 16,225 to 20,170 bytes, its header from 1,512 to 1,647. The fourth get-title-at-url update was one subagent (about 115,000 tokens) and a 4-line page diff.

### C-20260930-2 · 2026-09-30 · Print the version of every tool a page names (`print-tool-versions`)
- because: the fourth get-title-at-url update (wiki a020db1, its PR #25); L-131; L-106
- files: SKILL.md (Update mode step 3); LEARNINGS.md (L-131, L-106)
- The saved script diffed 121 of 121 sections the same while the pages named TypeScript 6 and `npm install typescript` gave 7.0.2: the script never printed the version, so diffout had nothing to compare. Update mode now asks for each tool's version in the output. The same update hit the Git Bash `C:/` PATH trap again (L-106).

### C-20260930-1 · 2026-09-30 · The npm template holds each page example as text and runs it, so `snippets` is a gate for npm (`snippets-as-text`)
- because: user request (0.7.1, HANDOFF open work item 2); C-20260929-16 (`snippets` found 1 of 22 blocks on get-title-at-url and 7 of 14 on format-json-files, because the npm scripts ran their cases as their own code)
- files: templates/npm/wiki-verify.template.mjs (header, the page examples section, the fixture and host-name sections, the cases; `example()` removed); tests/snippet.test.mjs (new); tests/test_wikiwright.py (a template-literal snippet, the helper and its escaping note); .github/workflows/tests.yml; AGENTS.md (the tests); SKILL.md (Step 4, Step 6); references/npm.md (The scratch project, Traps); references/page-sets.md (How `wikiwright.py snippets` reads a page); ai-docs/HANDOFF.md
- `snippet(label, code, options)` holds a page's code block in a template literal exactly as the page shows it, writes it to `snippets/<label>.mjs` (`.cjs`; `.mts` compiled by the scratch project's `tsc`), runs it as a child with the script's Node (so `OLDEST_NODE` covers it) and prints its stdout, then stderr and a non-zero exit code. A `//=>` line prints the statement above it as the REPL does. Options: `before` and `after` (the import a page leaves out, a call to a function it only defines), `replace` (the pages' `https://example.com` becomes the fixture address in the written file only), `env` (the host-name kit sets `fx.env`), `args` (`--import` for a fetch router), `cwd` (a file-tree root; `runSnippet()` returns the text for `inTree()`), `runtime`. `capture()` and `show()` stay for checks no page shows.
- Escaping: inside the literal a backslash is `\\`, a backtick `` \` `` and `${` is `\${`; `snippets` already reads the program with those three undone (tested now). `String.raw` was rejected: it keeps the backslash before a backtick and `${`, so the written file would differ from the page.
- Measured: a scratch fill for get-title-at-url 3.0.0 with five blocks copied from Getting started (ESM, CommonJS, TypeScript) and Recipes (a pool of requests, a markdown link with two `//=>` values), against the published package and the local fixture only: `snippets` 5 checked, 0 missing; `outputs` 5 checked, 0 missing. The 2026-09-28 script found 0 of the same 5. The rerun under Node 20.20.2 printed the same five outputs. The template grew from 16,225 to 20,170 bytes (the section is 3,654) and its header from 1,512 to 1,647.
- Tests: 74 unit tests; the node suites 18 tests, 17 passed, 1 skipped on Windows (folder modes), including the four new snippet tests.

### C-20260929-18 · 2026-09-29 · Release 0.7.0: NuGet end to end, `live` checks anchors, LEARNINGS consolidated, `registry` and `snippets` (`release-0.7.0`)
- because: user request (the 0.7.0 kickoff); C-20260929-11 to C-20260929-17; T-20260929-4
- files: .claude-plugin/plugin.json, scripts/wikiwright.py (`VERSION`), SKILL.md (`metadata.version`), evergreen.json (version, counts, tests, history), README
- 0.7.0 gathers the entries below. `wikiwright.py releasecheck 0.7.0` checks the four version fields, this entry and T-20260929-4.
- Token savings, measured before and after:
  - LEARNINGS.md, read whenever a lesson is captured: 91,316 bytes (about 22,800 tokens, 503 lines) at 0.6.0, 32,655 bytes (about 8,200 tokens, 200 lines) now, with every shortened entry's full text in LEARNINGS-ARCHIVE.md.
  - The registry survey: `wikiwright.py registry` prints 1,490 bytes for IsImageUrlDotNet where the raw JSON and the package listing were 13,656 (9x), and 1,163 for get-title-at-url against a 76,633-byte packument (66x), in one tool call instead of three or four.
  - The .NET request route: the seventh run wrote a 51 KB program, most of it a stand-in proxy, its gate and per-framework children. The NuGet template now carries them (4,936 to 20,869 bytes); a run reads its 1,837-byte header and the requests blocks only for a package that makes requests, and deletes them otherwise.
  - `snippets` replaces the checker the seventh run wrote for itself; `live` checks 20 to 25 anchor links per wiki with no extra request.
  - The suite: nine action runs $15.71, triggers and decoys $2.23, twelve lines into the session. Five subagents built the 0.7.0 tools in worktrees and kept about 850,000 tokens of their own out of the main context.
  - What grew: SKILL.md 3,192 to 3,410 words (the .NET route, `snippets`, the NuGet golden replay, tools a page names); references/nuget.md 4,406 to 8,338 bytes; page-sets.md 17,435 to 20,942.
- Tests: 72 unit tests and the two kit suites, on the three systems.

### C-20260929-17 · 2026-09-29 · Lessons of the seventh run (IsImageUrlDotNet), the first NuGet wiki written by the skill (`seventh-run-lessons`)
- because: the seventh real run (wiki commit 737a3d2, the repository's PR #10); its report (sixteen items); L-011, L-137, L-138
- files: SKILL.md (Step 4 the .NET route and NuGet capture projects, Step 6 `snippets` scoped, the hand-over text, learnings when a request forbids editing the skill); references/page-sets.md (the ninth wiki, the NuGet set tested through the skill, NuGet golden capture projects, the sidebar's Commands line); templates/pages/_Sidebar.md (no Commands line); templates/wiki-note.template.md (update steps per framework and for the golden replay); LEARNINGS.md (L-011); package-modernize's SKILL.md (the same hand-over text, its PR #24)
- What changed and why:
  - The run passed every check (check 0/0, outputs 38 of 38 from four saved outputs, golden 117 of 117 answers and requests on three recordings, repository tests 232 passed, live 9 pages and 25 anchor links clean). It listed sixteen places where the skill was wrong, missing or confusing for a NuGet package. Items 1 to 7, 13, 14 and 16 became C-20260929-15 (the .NET request route and the reference), item 12 became C-20260929-16 (`snippets`), and the rest are here.
  - The golden guidance was npm-shaped: install the old version in a folder, the four npm patches, a timing dimension. A NuGet capture is a project pinned to the old version with one recording per runtime and OS; page-sets.md and Step 4 now say how to replay it, and the hand-over text (in both skills) no longer promises `tests/Golden/upgrade/` reports every NuGet repository has.
  - The sidebar template carried a Commands line every library deleted by hand; `check` already fails a page the sidebar leaves out, so a CLI wiki cannot forget it.
  - The note template's update step named only `OLDEST_NODE`; it now names each framework's run and the golden replay.
- Measured: the seventh run was one headless session, $10.13, 34 minutes, 145 turns (the sixth: $15.59, 49 minutes, 229 turns); its 3.2 MB trace was read as a 9 KB digest and its report was 17 KB. It wrote a 51 KB program, most of it the request route the template now carries.

### C-20260929-16 · 2026-09-29 · `wikiwright.py snippets`: every code block on the pages is in the verification program (`snippets-in-program`)
- because: user request; the seventh run's report, item 12 (IsImageUrlDotNet: `outputs` proved each output came from the saved run, but nothing proved the page's code was what ran, so the run wrote its own checker and found 18 of 18 C# and F# blocks in the program)
- files: scripts/wikiwright.py (`snippets`, `code_line`, `string_snippets`, `is_command_block`; `fences()` reads the new marker); tests/test_wikiwright.py (`SnippetsTests`, 71 tests); references/page-sets.md ("How `wikiwright.py snippets` reads a page"); SKILL.md (Step 6); AGENTS.md; README.md
- What changed and why:
  - `snippets <wiki dir> <program>...` looks for every `csharp`, `fsharp`, `js`, `ts`, `python`, `powershell` and `sh` block (not `_Sidebar` or `_Footer`) in the program files as a run of lines. Lines are stripped, and blank lines and whole-line comments drop out on both sides, so indentation inside the program and output comments on the page do not matter. A trailing value comment is dropped. The program is also read with template-literal escapes undone, and each one-line string literal holding `\n` counts as a snippet (format-json-files writes its app files that way). Raw strings and here-strings need nothing undone.
  - A shell block that only runs commands (`dotnet add package X`, `npm ci`) is counted as a command, not checked. `<!-- snippets: skip (reason) -->` skips a block, and `fences()` does not take the marker for the prose line before a block, so `outputs` reads the intro above it as before. Code on the pages with nothing checked exits 1 (L-136 `zero-checked-passes`), and a block in a language it does not read is named.
  - Whole-line comments are ignored rather than only output comments, because get-title-at-url's retry recipe was in its program with `// eslint-disable-next-line` lines between the page's lines.
- Measured on 2026-09-29:
  - IsImageUrlDotNet (the program `2026-09-29-wiki-verify.cs`): 9 pages, 18 blocks checked, 0 missing, 3 commands. The run's own checker found the same 18.
  - format-json-files (both `.mjs` files in its notes): 14 checked, 7 missing, 7 commands. Missing: three TypeScript signatures and types on API reference, which no program runs (skip markers); Home's example logs `formatJsonFiles('data')` while the program's app file assigns it to `report` first (the page's code is not what ran); the `check` example calls the program's own alias `format`; two recipes are not in the program.
  - get-title-at-url (`2026-09-28-wiki-verify.mjs`): 22 checked, 21 missing, 6 commands. The script loads the package with `await import()` and wraps each case in a call of its own, so only the retry recipe is found as written; three API reference signatures (`getTitleAtUrl`, `GetTitleError`, `extractTitle`) need skip markers. Passing on npm wikis needs the script to hold each snippet as a string it writes to a file and runs, as the NuGet program does with raw strings.

### C-20260929-15 · 2026-09-29 · A .NET request route in the NuGet template: stand-in proxy, the gate, child apps per framework (`dotnet-request-route`)
- because: user request (the 0.7.0 kickoff); the seventh real run (IsImageUrlDotNet 2.0.0), report items 1 to 7, 13, 14 and 16 under "Where the skill was wrong": no .NET request route, a closing stand-in made HttpClient retry, "a net48 project", fsi restores at run time, `Run()` had no environment or folder and could deadlock, no help for request order or masking, `--address ''` unsaid, no Linux notes for .NET, no labelled stand-in rule; L-137, L-138
- files: templates/nuget/wiki-verify.template.cs (header, two `requests` blocks, `Run()`, `Mask()`, `Masks`); references/nuget.md ("The verification program", its host list, new "Packages that make requests"); tests/test_wikiwright.py (`TemplateTests.test_nuget_template_request_route`, 67 tests); LEARNINGS.md (L-137, L-138)
- What changed and why:
  - The template has an optional requests route in two delimited blocks, distilled from the run's 51 KB program. `StandIn` is a proxy on 127.0.0.1 that answers the `.test` routes (http absolute-form; https by CONNECT and TLS with a throwaway certificate that only the child's `StandInClient()` trusts), refuses every other host by answering (a non-HTTP reply, or 403 to CONNECT), never opens a socket and logs each request line with its host.
  - The pages' request snippets run in child file-based apps, one per framework (`#:property TargetFramework=net48` runs the package's net4x build, `net8.0` its netstandard2.0 build), built without proxy variables and run with `HTTP_PROXY`/`HTTPS_PROXY`; the Framework child sets `WebRequest.DefaultWebProxy`. Before any case, each child's default client and a caller's `new HttpClient()` ask `http://` and `https://gate.invalid/`: 4 calls that must throw and be logged exactly once each, or the program exits 1.
  - `Run()` takes an environment (null removes a variable) and a working folder and reads stderr while stdout drains. `Mask()` hides the scratch folder, NuGet cache, temp, home and the stand-in's port; the comments cover a distinctive `TMPDIR` on Linux and sorting concurrent requests. The run line builds first, because a first plain `dotnet run` printed its build warnings into the output.
  - nuget.md: the new section, the fsi warm-up, the net48 file-based app in place of "a net48 project", a Linux in WSL bullet, and `outputs --address ''`.
- Measured on 2026-09-29: the template went from 4,936 to 20,869 bytes; its header (to the first `using`) from 1,517 to 1,837. With both blocks cut, the filled program is 7,203 bytes and still builds and runs. Filled for IsImageUrlDotNet 2.0.0 (the gate plus two cases, net10.0 and net48), two runs printed the same 1,432 bytes after CRLF was normalised (24 CRs each). Two negative variants stopped at the gate: without the Framework proxy line the net48 gate printed "stand-in: no request", and a stand-in that closed instead of answering logged 4 GETs per http call on .NET 10.


### C-20260929-14 · 2026-09-29 · `wikiwright.py registry`: the Step 2 registry survey as one fact per line (`registry-survey`)
- because: user request (the 0.7.0 kickoff: token savings); every run fetched raw registry JSON in Step 2 and parsed it by hand
- files: scripts/wikiwright.py (`registry`, `Reader`, `nuget_survey`, `npm_survey`, `nupkg_listing`); tests/test_wikiwright.py (`RegistryTests`, FakeHost serves bytes; 66 tests); references/nuget.md and references/npm.md ("Registry facts for the survey"); SKILL.md (Step 2, one clause); AGENTS.md; README.md
- What changed and why:
  - `registry NAME [--nuget|--npm]` reads the registry and prints what a wiki needs. NuGet: every version with its date, listing, downloads, deprecation (reasons, message, alternate) and vulnerabilities, then the latest (or `--version`) package: `.nupkg` size, README and icon, nuspec license and repository commit, `lib/` and `ref/` folders with their files, dependency groups. npm: versions by date (same-day releases share a line), dist-tags, deprecations, then `engines`, entry points, dependencies, unpacked size, file count, provenance, `gitHead`, and last week's downloads. The last line says when it was read and how many bytes came in. `--json` prints the full structure.
  - The registration index is decoded from gzip (Accept-Encoding: gzip is sent, and a gzip body is decoded whatever the header says), and a paged index has each page fetched. A name with capitals goes to NuGet and a scoped name to npm. A lower-case name tries npm first, then NuGet.
  - The references lead with the command and keep shortened curl and npm lines as the fallback.
- Measured on 2026-09-29 (bytes an agent reads today, the decoded JSON plus an `unzip -l` listing, against the command's output):
  - IsImageUrlDotNet: 13,656 bytes (registration 11,257, search 1,507, listing 892), now 1,490 bytes in 20 lines (9.2 times less).
  - JsonPrettyPrinter: 20,404 bytes (17,711, 1,904, 789), now 1,471 bytes in 22 lines (13.9 times less).
  - get-title-at-url: 76,633 bytes (packument 76,547, downloads 86), now 1,163 bytes in 28 lines (65.9 times less).
  - format-json-files: 35,895 bytes (35,808, 87), now 1,035 bytes in 15 lines (34.7 times less).
  - Wall time is about the same, 0.25 to 0.5 seconds against 0.12 to 0.48 seconds for the raw fetches in one process. The command replaces three or four tool calls with one.

### C-20260929-13 · 2026-09-29 · The evals speak NuGet; two grader faults; `outputs` fails when it read nothing; tools a page names (`evals-speak-nuget`)
- because: user request (the 0.7.0 kickoff: the evals looked for `npm install` only); T-20260929-4; L-131; L-136
- files: evals/grade-action.py (`installs()`, `.cs`/`.fsx` programs in `live_requests()`, the whole-file judgement, `load_trace()` guard, the digest's `nuget` flag); evals/run-action.sh (IsImageUrlDotNet by default, `FORBID_HOST=example.com`); evals/action-1/prompt.md; evals/evals.json (action-1, action-2); scripts/wikiwright.py (`outputs`); tests/test_wikiwright.py (61 tests); SKILL.md (Step 6, Update mode step 3); LEARNINGS.md (L-016, L-106, L-131, L-136)
- What changed and why:
  - The grader counted only npm installs, so a NuGet target could not pass. It now reads the four NuGet forms, each followed by a dotnet run, fsi, build or restore, and matches the id without regard to case. A .NET program that names a forbidden host counts as a request only when it makes a client call (`HttpClient`, `...UrlAsync`), because the offline check of the same URL sends nothing.
  - Two grader faults found by the suite, each now a test: an Edit was judged on its fragment, so a run that routed through `HTTP_PROXY` to a loopback listener looked unrouted; and a trace event with a plain-string `message` crashed the grader.
  - `outputs` printed "0 outputs checked, 0 missing" and exited 0 on an eval draft whose output fence it could not recognise (L-136). It now exits 1 when the pages hold code blocks and nothing was recognised.
  - Update mode also installs every tool a page names at `latest`: get-title-at-url's pages still say TypeScript 6 after 7 shipped (L-131).
- Measured: the suite printed 12 lines into the session for nine action runs; the digests of the runs reviewed were 1 to 2 KB each.

### C-20260929-12 · 2026-09-29 · LEARNINGS.md consolidated under its budget: merge, retire, promote, tighten (`learnings-consolidation`)
- because: user request (the 0.7.0 kickoff); the evergreen-protocol budget (active learnings under 200 lines; MAINTENANCE.md "Learnings" and "Links and budgets"), which LEARNINGS.md passed at 503 lines
- files: LEARNINGS.md (header, every entry); LEARNINGS-ARCHIVE.md (new); evergreen.json (`counts.learnings`)
- What changed and why, entry by entry (each entry edited on its own, not regenerated):
  - Merged near-duplicates, each survivor naming what it absorbed: L-003 and L-010 into L-002; L-004 and L-005 into L-105; L-008 and L-022 into L-019; L-020 and L-113 into L-011; L-018 into L-013; L-134 into L-017; L-118 and L-119 into L-106; L-103 into L-110; L-112, L-115, L-117, L-127 and L-129 into L-116; L-128 into L-120; L-124 and L-126 into L-123; L-114 and L-135 into L-125 (L-135 had corrected L-125's Forgejo slug); L-133 into L-130.
  - Retired the two rejected entries, L-108 and L-121 (harmful 1 > helpful 0 each), to the archive with their reasons.
  - Promoted in bookkeeping only: L-007, L-009, L-011, L-019, L-021, L-106 and L-109 were already folded into SKILL.md or a reference by C-20260928-2 to C-20260928-4 while their status still said active; each now says `promoted:` with that change. SKILL.md is unchanged.
  - Shortened every promoted entry to its heading, a `Rule:` line, an `Evidence:` line naming where the rule now lives, and its Status; tightened the seven active entries (L-012 to L-017, L-120). Headings and code names are unchanged.
  - Nothing is lost: LEARNINGS-ARCHIVE.md holds the retired entries, a list of the 24 merged ones with their survivors, and the full text of all 53 shortened or merged entries as they stood at 1798378. Every L- citation in SKILL.md, references, templates, scripts, evals, tests, TESTS.md, RESEARCH.md, README, AGENTS.md and ai-docs (47 ids, 59 with a code name) resolves in one of the two files with a matching code name. One citation names another entry's code name on purpose: TESTS.md T-20260929-3 records that the eval-written L-130 was renumbered L-132, and stays.
- Numbers, before and after:
  - LEARNINGS.md: 503 lines and 91,316 bytes, now 175 lines and 28,308 bytes.
  - Entries in LEARNINGS.md: 53 (22 with status active, 31 promoted; plus the 2 rejected), now 29 (7 active, 22 promoted). `counts.learnings` 53 to 29.
  - LEARNINGS-ARCHIVE.md: none, now 560 lines (94,650 bytes); it is read only when an ID is looked up or a search reaches it.
  - What an agent reads at capture time (the whole of LEARNINGS.md, checked before writing an entry): about 22,800 tokens, now about 7,100 (bytes / 4).
- `evergreen.py lint` no longer reports "LEARNINGS.md: over 200 lines", nor four "referenced but never defined" learning ids that belong to package-modernize (now written qualified, or kept only in the archive's full text, which the link check does not scan for references).

### C-20260929-11 · 2026-09-29 · `live` checks every anchor link against the ids the host rendered (`live-anchors`)
- because: L-135 `forgejo-slug-punctuation` (`live` checked status codes only, so an anchor wrong on one host passed it); user request (the 0.7.0 kickoff, HANDOFF item 2)
- files: scripts/wikiwright.py (`anchor_links()`, `check_anchors()`, `ANCHOR_ID`; `live` keeps each page's HTML and takes `--no-anchors`; the GitHub branch builds its base from the argument and reuses `render_probes()`); tests/test_wikiwright.py (60 tests: `LiveAnchorTests` for a good anchor, a wrong one, one fetch per page, a page outside the working copy, Forgejo's ids; GitLab reports anchors as not checked); SKILL.md (Step 7); references/publishing.md ("Push and check" item 5); references/hosts.md (intro, anchors row)
- What changed and why:
  - `check` computes slugs with `slug()`. A rule that is wrong for a host passes `check`, and a status check never sees it; on Forgejo, `#the-recording-of-106-replayed` passed both. `live` now collects every link with a `#fragment` to a wiki page: `Page#anchor`, same-page `#anchor`, and those in the sidebar and footer. Each one must find `id="user-content-<anchor>"` on the target page as rendered, compared percent-decoded and ignoring case, as `check` does. Each broken link prints one line (page, link, expected id), and `live` exits 1.
  - Measured first: GitHub puts the id on the permalink after each heading (`<a id="user-content-install" class="anchor" href="#install">`), `#` titles included. It keeps non-ASCII letters (`...-u00e9-become-é`) and leading hyphens (`user-content---check`). `slug()` matched 166 of 166 ids on the format-json-files and get-title-at-url wikis. Gitea and Forgejo use the same `user-content-` prefix (hosts.md). GitLab and Azure DevOps render their pages in JavaScript and their id form is unmeasured, so `live` prints "anchors not checked on <host>: id form unmeasured" there instead of guessing.
  - No new requests for pages `live` already fetches. Home's ids come from the wiki root it redirects to; a linked page outside the working copy is fetched once. A bare `#anchor` in the sidebar or footer has no single target and is counted, not checked.
- Measured cost (read-only, three interleaved runs each, 2026-09-29): format-json-files, 20 anchor links to 6 pages, 11 requests before and after, 2.61 to 5.29 s before and 2.71 to 2.76 s after; get-title-at-url, 20 links to 7 pages, 10 requests before and after, 2.35 to 5.00 s before and 2.39 to 2.43 s after. The spread is the network; the check adds no requests. No broken anchor on either wiki. Injecting Forgejo's form of the L-135 link (`#the-recording-of-1-0-6-replayed`) into a scratch copy made `live` fail against the real GitHub pages with that one line.

### C-20260929-10 · 2026-09-29 · Release 0.6.0: a file-writing package, a grader that sees a recorder, the first wiki on another host (`release-0.6.0`)
- because: user request (the 0.6.0 kickoff); C-20260929-7 to C-20260929-9; T-20260929-3; R-20260929-2
- files: .claude-plugin/plugin.json, scripts/wikiwright.py (`VERSION`), SKILL.md (`metadata.version`), evergreen.json (version, counts, tests, history), README
- 0.6.0 gathers the entries below. `wikiwright.py releasecheck 0.6.0` checks the four version fields, this entry and T-20260929-3.
- Token savings, measured before and after:
  - Reading a run's trace, which L-122 asks for: the grader's `--digest` turned the 811 KB recorder trace into 2.7 KB, the nine suite traces into about 3 KB each, and the sixth run's 4.6 MB trace into 16 KB.
  - A Node 20 diff: `diffout` counts the 103 `shell node:` lines instead of listing 103 changed sections, and it finds the L-118 trap that masking hid.
  - The kit a file-writing run reads is a 2,913-byte header; runs of other packages read none of it. The template grew by 2,797 bytes over 0.5.0 (13,428 to 16,225) for `inTree()`, `term()` and `OLDEST_NODE_BIN`, which the sixth run had written itself.
  - The suite cost $17.65 for nine action runs and $2.20 for triggers and decoys; the sixth run $15.59 in 49 minutes, reported in 13 KB; the get-title-at-url and Forgejo subagents kept about 270,000 tokens out of the main context.
- Four grader or checker faults surfaced by real use rather than by their tests (saved outputs, preflight through a variable, the recorder, Forgejo's anchors) are each now a test.
- CI on macOS failed the kit's `chdir` test: the temp folder is under `/var`, a link to `/private/var`, so `process.cwd()` in a tree was not the path the kit printed as `<tree>`. The kit now resolves the tree's real path.

### C-20260929-9 · 2026-09-29 · The first real wiki on another host: Forgejo's anchors corrected (`forgejo-first-wiki`)
- because: R-20260929-2; L-135
- files: scripts/wikiwright.py (`slug()` for Forgejo); tests/test_wikiwright.py (five measured headings); references/hosts.md (the intro, the anchors row, `--seed` then a fast-forward, pushing with `http.extraHeader`, sidebar and footer as pages, case-sensitive paths); references/page-sets.md (hosts row); LEARNINGS.md (L-135)
- The pages published on a local Forgejo 16.0.5 passed `check --host forgejo` and `live`, yet one anchor link was broken there: the rule from 0.5.0's single probe heading was wrong. `slug()` now matches 99 of 99 ids of the published pages, and `check --host forgejo` reports the broken link.

### C-20260929-8 · 2026-09-29 · Lessons of the sixth run (format-json-files) and of the suite's side effects (`sixth-run-lessons`)
- because: the sixth real run (wiki commit c9f5fe5, the repository's PR #4); its report (eleven skill items, six kit items); T-20260929-3 (eval-written L-131, L-132); the get-title-at-url third update (wiki 1e449b2, its PR #24); L-001, L-106, L-118, L-130 to L-134
- files: scripts/wikiwright.py (`diffout` counts `shell node:` lines, masks them, warns on a mixed output, `--keep-node`; the help says exit 1 means differences); tests/test_wikiwright.py (54 tests); templates/npm/wiki-verify.template.mjs (`term()`, `OLDEST_NODE_BIN`, the per-platform `alone` folder and output name, a file-writing capture's golden note); templates/npm/file-tree.mjs (hard links, folder modes, `hide`, `limit`, escaped paths, trimmed link targets) and tests/file-tree.test.mjs (12 tests); templates/wiki-note.template.md (every saved output in the update steps); references/npm.md (the scratch project's `npm init` trap, the stand-in proxy refuses other targets and handles undici 8, transcripts, paths follow the platform with Node from the registry, drvfs, golden captures that write files, the oldest Node's folder and diffout's count); references/page-sets.md (the eighth wiki, the CLI set tested a fifth time, a file-writing package's rules); SKILL.md (Step 2 decoded escapes in shipped docs; Step 4 the Linux run; Update mode a recipe's dependencies at `latest`, diffout's exit); LEARNINGS.md (L-133, L-134; updates to L-001, L-106, L-118, L-130 to L-132)
- What changed and why:
  - The run passed every check (outputs 114 of 114 from four saved outputs, check 0/0, repository tests 141 pass, 4 skipped). It also listed seventeen places where the skill or the kit was wrong, missing or confusing. Each became a change above or a learning, except two it could not act on: the prompt's rule against editing the skill, and the overlay's "move to done", both left to this session.
  - The largest: a file-writing package prints paths, so the pages need a Linux run (L-132, promoted from three eval runs and confirmed by the real one), and the Linux Node now comes from the registry with `OLDEST_NODE_BIN`. A terminal transcript needs both streams in order (`term()`). A diffout of a Node 20 rerun listed every shell case as changed until its `shell node:` lines were masked, and masking hid the L-118 trap that struck again. diffout now counts them and warns on a mix: on the run's outputs it prints `v24.18.0 x103; v20.20.2 x103` and 12 changed sections.
  - The suite's eval runs found get-title-at-url's proxy recipe broken by undici 8 while 3.0.0 stood still (L-131). Update mode now installs a recipe's dependencies at `latest`, and the live page was fixed.
- Measured: the sixth run was one headless session, $15.59, 49 minutes, 229 turns; its report reached this session at 13 KB, and its 4.6 MB trace was read as a 16 KB digest. The template grew from 14,864 to 16,225 bytes (`term()`, `OLDEST_NODE_BIN`); the kit's header, the part a run reads, from 2,480 to 2,913 bytes. SKILL.md: 3,086 words at C-20260929-7, 3,192 now.

### C-20260929-7 · 2026-09-29 · 0.6.0, step 1: the file-tree kit, a grader that sees a recorder, a trace digest, two grader fixes (`files-and-grader`)
- because: user request (the 0.6.0 kickoff: a file-writing package, the recorder the grader cannot see); L-122; L-130; T-20260929-3
- files: templates/npm/file-tree.mjs (new) and tests/file-tree.test.mjs (new, 9 tests, in CI); templates/npm/wiki-verify.template.mjs (`cli()` takes `{cwd, env}` as its last argument; the "files on disk" section and `inTree()`); references/npm.md ("Packages that write files"); SKILL.md Step 4; evals/grade-action.py (`FETCH_WRAPPER`, `ROUTES_LOCALLY`, `digest()` and `--digest`, `saved_outputs()`, the wiki-check pattern); tests/test_wikiwright.py (53 tests: the template's files section, the grader); README; AGENTS.md; .github/workflows/tests.yml; LEARNINGS.md (L-130)
- What changed and why:
  - Files on disk. The template had no way to run a case in a scratch tree, and nothing showed a file before and after. `file-tree.mjs` builds a fresh copy of each case's tree, sets fixed modification times, runs the case and prints one line per file (not written, written with the same bytes, changed, created, deleted), then each written file's contents before and after under a header of size, UTF-8, BOM, line endings and final newline, the facts the text hides and `outputs` folds away. The tree's path prints as `<tree>`; read-only files and symbolic links are handled, and unavailable links are listed.
  - The recorder (L-122). A cheap trace signal exists: a file written with a `globalThis.fetch =` wrapper that has no local routing in it (no loopback address, no `*_BASE` variable, no refusal of other origins), then run. The grader now fails that as a request to the real service. Over every stored trace (ww3 to ww7 suites) it flags exactly the T-20260929-2 recorder run the old grader passed, and nothing else.
  - `grade-action.py <run> --digest` prints one line per tool call worth reading (installs, requests with their hosts, node runs, fetch wrappers, git, writes outside the workspace). Reading a trace, which L-122 requires, went from 811 KB to 2.7 KB on the recorder run.
  - Two grader errors found by T-20260929-3: outputs a run saved to files and checked with `outputs` never reached the trace, and preflight through a variable (`python $WW preflight OWNER/REPO`) was not seen as a wiki check. Both fixed and tested; four runs regraded to pass.
- Measured load: the template grew from 13,428 to 14,864 bytes; the kit is 9,938 bytes, of which a run reads the 2,480-byte header, and only for a file-writing package. SKILL.md: 3,028 words before, 3,086 after (Step 4's bullet).

### C-20260929-6 · 2026-09-29 · Release 0.5.0: tools that save tokens, a tuned network rule, other hosts, the fifth real run (`release-0.5.0`)
- because: user request (the 0.5.0 kickoff); C-20260929-2 to C-20260929-5; T-20260929-2; R-20260929-1
- files: .claude-plugin/plugin.json, scripts/wikiwright.py (`VERSION`), SKILL.md (`metadata.version`), evergreen.json (version, counts, tests, history), README
- 0.5.0 gathers the entries below. `wikiwright.py releasecheck 0.5.0` checks the four version fields, this entry and T-20260929-2.
- Measured load, before and after:
  - SKILL.md: 3,059 words before, 2,834 after the trim. The tune, the draft-only paragraph and the other hosts added 194, for 3,028 in the release.
  - The npm template: 15,606 bytes before, 13,428 after. The host-name code moved to the 10,793-byte kit, and a run reads only its 2,648-byte header.
  - A nine-run action suite now prints 1,363 bytes into the calling session. The full grades are 7,953 bytes, and the 0.4.0 session also read its driver's output by hand.
  - `cachecheck` and `releasecheck` each replace a hand check with one line.
  - The fifth run was one headless session: $11.35, 32 minutes, 158 turns. Its report reached this session at 11 KB. The subagents that measured the hosts kept about 530,000 tokens of their own out of the main context.
- The fifth run's script was 47.7 KB, against 48.9 KB for the fourth. It imported the kit instead of rebuilding the proxy, and spent its size on more cases: 93 page outputs, against 55.

### C-20260929-5 · 2026-09-29 · Lessons of the fifth run, stack-exchange-markdown-retriever (`fifth-run-lessons`)
- because: the fifth real run (wiki commit 348a628, the repository's PR #23); its report; L-128, L-129; L-018 (the four-change note)
- files: templates/npm/host-fixture.mjs (`runtimeEnv` without `NODE_OPTIONS` for Deno and Bun, the `.invalid` gate, the npx warm-up, the connect-retry leak, `close()` closes this process's agent); templates/npm/wiki-verify.template.mjs (`cli()` takes `CLI_ENV`; the golden section counts answers, timing and requests apart); templates/pages/_Sidebar.md (a Commands slot); SKILL.md Step 6 (`--address ''`); references/npm.md (package-modernize's template now removes all four patches); references/page-sets.md (the seventh wiki, the CLI set tested a fourth time); references/hosts.md (three bold labels the prose checker flagged); tests (51 unit tests; the kit test checks `runtimeEnv` and `NO_PROXY`); LEARNINGS.md (L-128, L-129)
- The run passed every check (outputs 93 of 93, golden replay 90 of 90 and 20 of 20 on 1.1.7, Node 20 run). It also listed eleven places where the skill was wrong, missing or confusing. Each one is now a kit or template change, a line of guidance, or a learning. The exception is Step 8's push and overlay update, which the request had overridden.

### C-20260929-4 · 2026-09-29 · Other hosts measured without an account; preflight, check and live learn Gitea, Forgejo, GitLab and Azure DevOps (`other-hosts-measured`)
- because: user request (0.5.0 kickoff: verify every host claim that can be verified without an account); R-20260929-1; L-123 to L-127; package-modernize L-125 (NO_PROXY); T-20260929-2 (L-118's `npx.cmd` addendum)
- files: scripts/wikiwright.py (`parse_remote` with ports and Azure's ssh form, `detect_kind`, `preflight` for Gitea and Forgejo with `--seed`, GitLab, Azure DevOps, `--kind`; `check --host`; `live` for each host; page names quoted; probes compared without whitespace); tests/test_wikiwright.py (50 tests: a local fake host with the measured status codes, no network); references/hosts.md (rewritten from measurements); RESEARCH.md (R-20260929-1, the open question answered); SKILL.md (Steps 1 and 3); references/page-sets.md; templates/npm/host-fixture.mjs (`NO_PROXY` names the loopback); templates/npm/wiki-verify.template.mjs (the `npx.cmd` note); README; LEARNINGS.md (L-123 to L-127)
- What changed and why:
  - hosts.md was docs-only. Local Gitea 1.27.3, Forgejo 16.0.5 and GitLab CE 19.4.1, plus anonymous reads of Codeberg, gitlab.com and Azure DevOps, measured every claim. Three contradicted the docs. Forgejo does not hide `_` files. Anonymous GitLab project JSON has no wiki fields. A pushed GitLab file keeps its spaces.
  - The biggest difference from GitHub: on Gitea and Forgejo a push never creates the wiki, but one API call does, with no browser. `preflight --seed` makes that call.
  - `preflight` used to stop at any non-GitHub remote. It now reports each host's state, and it ran against the local instances (`no-wiki-repo`, `has-pages`, `--seed` answering 201), Codeberg, gitlab.com and Azure DevOps.
  - `check --host` applies each host's navigation files, wikilink tolerance, file-name limits and anchor slugs.
  - `live` checks pages through each host's API as well as the web. Gitea and Forgejo answer 200 before a first page and 303 for a missing page, and GitLab renders pages in the browser.
  - What still needs an account (writes on Azure DevOps, gitlab.com write behaviour, a footer on GitLab) is marked unverified.
  - The kit set `NO_PROXY` empty. package-modernize found that this sends a client's connection to the stand-in proxy through the proxy under `NODE_USE_ENV_PROXY=1`, so the kit now names the loopback.

### C-20260929-3 · 2026-09-29 · Tune after T-20260929-2: sample content, never a live recording; draft-only updates in SKILL.md (`sample-content-not-live`)
- because: T-20260929-2 (three of six skill runs against stack-exchange-markdown-retriever requested the real API); L-121 (rejected), L-122; L-107 (helpful 7, promoted)
- files: SKILL.md (Step 4, a bullet on remote content; Update mode, draft-only requests); evals/grade-action.py (`--forbid-host`, `live_requests`); evals/run-action.sh (`forbid.txt` for the retriever); LEARNINGS.md (L-121 rejected, L-122, L-107 promoted)
- The runs put a post's real markdown on the page by recording a live answer, because the fixture's content is invented. Step 4 now says what to do instead: show the stand-in's output labelled as sample content and link the real post. The grader fails a run that calls the package's service. L-107's draft-only layout, missed by every update-mode eval run because only LEARNINGS.md had it, is now a paragraph of Update mode.

### C-20260929-2 · 2026-09-29 · 0.5.0, step 1: suite driver, cachecheck, releasecheck, the host-fixture kit, the 0.4.1 fixes (`tools-before-suite`)
- because: user request (the 0.5.0 kickoff: token-saving tools before the suite); L-012, L-017, L-116 to L-119
- files: evals/run-suite.sh (new); scripts/wikiwright.py (`cachecheck`, `releasecheck`, `outputs` node markers and `--node`, `diffout` path masks and `--keep-paths`, UTF-8 stdout); tests/test_wikiwright.py (41 tests); templates/npm/host-fixture.mjs (new) and tests/host-fixture.test.mjs (new, run in CI with Node 24); templates/npm/wiki-verify.template.mjs ("by host name" is an import, `OLDEST_NODE` copies the binary alone, `shell()`); SKILL.md (intro, Step 4, Step 6, Update mode step 3); references/page-sets.md (new section "How `wikiwright.py outputs` reads a page", moved from SKILL.md Step 6); references/npm.md (the kit, the oldest Node); AGENTS.md; .github/workflows/tests.yml
- What changed and why:
  - The 0.4.0 session drove its suite by hand and read each grade into its context. `evals/run-suite.sh` runs the action cases one at a time with and without the skill, moves aside any `<target>.wiki` clone a run makes, records the targets' `git status`, prints one line per run and ends with the plugin source's `git status --short`, so eval-written files cannot hide (L-017).
  - A stale plugin cache ran old text twice (L-012); `cachecheck` compares every tracked file under `skills/` and `.claude-plugin/` with the installed copy by SHA-256. On its first use it found three files changed since the 0.4.0 install. `releasecheck X.Y.Z` checks the four version fields, a CHANGELOG entry naming the version, a TESTS run the last tag did not have, and that the tag is free.
  - L-118: `OLDEST_NODE` put the npm `node` package's bin folder first on PATH, which Git Bash skips; it now copies the binary alone into its own folder, and the template's `shell()` prints the Node each shell case ran.
  - L-119: `diffout` crashed on a cp1252 console and saved local paths; it now writes UTF-8 with replacement and masks the new output's folder, the temp folder and the home folder (`<scratch>`, `<temp>`, `<home>`; `--keep-paths` turns it off). `outputs` reads `<!-- outputs: node>=22 -->` and checks such a block only against outputs from those Node lines, so the oldest Node's output can be checked without false misses.
  - The fourth run's script rebuilt the proxy, the CA, the guard, the route preload and the probe inline (about 150 lines of a 48 KB script). They are now one module, `templates/npm/host-fixture.mjs`, that also tests the guard before anything runs (L-117) and refuses to start when Node 20 has no undici; the template imports it.
  - Token measure (before, after): SKILL.md 3,059 words (19,869 bytes), now 2,834 (18,591); the npm template 15,606 bytes, now 12,560 plus a 9,343-byte kit a run reads only for requests by host name, and then only its 2 KB header.

### C-20260929-1 · 2026-09-29 · 0.4.0: diffout, the oldest Node in the template, requests by host name, proxy-recorded captures (`diffout-and-fourth-run`)
- because: user request (wikiwright 0.4.0 kickoff); the fourth real run (markdown-plain-link-replacer 2.0.0 wiki, commit ab33614); T-20260929-1; L-106, L-113, L-115 to L-117; L-007 and L-017 updates
- files: scripts/wikiwright.py (`diffout`); tests/test_wikiwright.py (27 tests, DiffoutTests); SKILL.md (intro, Step 4, Update mode step 3); templates/npm/wiki-verify.template.mjs (`run()` and `cli()` close stdin, the "by host name" section, `OLDEST_NODE`, the golden note, closing every server); templates/wiki-note.template.md (update step 2); references/npm.md (requests by host name, captures recorded through a proxy with TLS, the oldest Node, the CLI's stdin, Deno's `npm:` resolution); references/page-sets.md (the sixth wiki, the CLI set tested a third time, what a host-named fixture needs, lacking kinds as of 0.4.0); README; LEARNINGS.md (L-116, L-117; eval-written L-115 and updates reviewed)
- What changed and why:
  - Update mode's diff was "replace the port and diff by hand". `wikiwright.py diffout OLD NEW` splits two script outputs at their `## label` lines, normalises line endings, trailing spaces and local ports, and prints every changed, added and removed section; `--skip` leaves out sections that print tool versions, `--mask` blanks machine-dependent text, `--save` writes the normalised output to save over the old. On this run it showed the Node 20 output differing from Node 24's in exactly four sections.
  - L-106 depended on memory. The npm template's `OLDEST_NODE=<major>` reruns the whole script under that Node with its folder first on PATH and saves the output beside the main one; SKILL.md Step 4 and the note template name it. First run: Node 20.20.2 and 24.18.0 differed only where Node 20 lacks `NODE_USE_ENV_PROXY`.
  - A package whose requests go through its dependencies to the hosts its input names cannot use the fixture address: its output names the site. The template's new "by host name" section and references/npm.md record what worked: a CONNECT proxy routing by port to a plain and a TLS server, a throwaway CA (Deno refused a self-signed CA certificate as the server's own), `NODE_USE_ENV_PROXY` on Node 24 and undici's `EnvHttpProxyAgent` on Node 20, variables set before each child starts, forward slashes in `NODE_OPTIONS`, a probe to an `.invalid` host (L-116).
  - The socket guard every capture and script used read `args[0].host`, but `net.connect()` passes its arguments as one array, so plain http reached the internet in the first Node 20 run (no page output came from it). The template's guard reads the array (L-117); package-modernize carries the same fix (its L-124).
  - The first replay of a capture that records through its own proxy with TLS needed four patched copies against 2.0.0; references/npm.md and page-sets.md list them, and package-modernize's capture template now makes the first two unnecessary (its C-20260929-1).
  - `run()` and `cli()` close standard input: a CLI that reads stdin without an argument waited for ever.
  - Eval runs wrote L-115 (a `fetch` wrapper that routes by header), updates to L-021, L-106 and L-107, a line in references/npm.md and a stray `package.json`; reviewed: kept, the Deno line narrowed, the `package.json` deleted.

### C-20260928-5 · 2026-09-28 · The hand-over paragraph shared with package-modernize (`pm-handover`)
- because: user request (the JsonPrettyPrinter retrofit kickoff: make Phase 7 and wikiwright say the same thing); package-modernize:C-20260928-7
- files: SKILL.md (new section "Hand-over with package-modernize", before Update mode)
- The paragraph is word for word the one in package-modernize's SKILL.md: when a run reaches the wiki (after the registry verification, or against the latest published version in a retrofit without a release), adoption of a hand-written wiki before its update, and where Versions and upgrading takes its evidence (npm `test/golden/`, NuGet `tests/Golden/` and `tests/Golden/upgrade/`). Documentation only; no release.

### C-20260928-4 · 2026-09-28 · 0.3.0: outputs reads the NuGet forms, update-mode retrofits, golden replay for requesting packages, update-mode eval (`nuget-outputs-and-third-run`)
- because: user request (wikiwright 0.3.0 kickoff); the third real run (is-an-image-url 2.0.0 wiki, commit 8861236); the retrofits of the JsonPrettyPrinter (wiki a8c5574) and RandomNameGeneratorLibrary (wiki f0bb65b) wikis to the saved-output rule; T-20260928-4; L-103 to L-114
- files: scripts/wikiwright.py (outputs: input and output pairs, code followed by output, comment values, closing comment runs, the six-word intro window, a command hint; check: heading anchors with inline code); tests/test_wikiwright.py (24 tests); SKILL.md (intro, Step 1, Step 4, Step 5, Step 6, Update mode); references/page-sets.md (fifth wiki, the CLI set tested twice, golden captures with their own fixture server, the command-line-tool sketch marked untested); references/npm.md (proxy CONNECT, Deno without permission, tool versions, typeRoots); references/nuget.md (saved output, snippets from the program, how pages show output); templates/nuget/wiki-verify.template.cs (saved-output note, `Run`, `Possible`, `Captured`); templates/npm/wiki-verify.template.mjs (`chdir`, `run`, a golden-replay section); evals (action-3, update mode, unhinted, with a baseline; evals/grade-action.py); LEARNINGS.md (L-103 to L-105 promoted, L-106 to L-114)
- What changed and why:
  - `outputs` 0.2.0 could not see how the NuGet wikis show output: it checked 6 of JsonPrettyPrinter's blocks (all inputs) and none of RandomNameGeneratorLibrary's 28 values. It now reads an untagged block right after its input or code block, a value in a comment (quoted, JSON-like, a number or literal, after a print call or on a PowerShell expression line, and comment lines closing a block), `# =>`, and a colon-less connective ("becomes"); an intro word counts only within six words of the colon. On the two npm wikis the counts did not drop (33 and 41). A command read as output gets a hint to tag its fence (L-103, L-110).
  - `check` blanked inline code before slugging headings, so an anchor to "## Deno answers `false` for every URL" failed (L-114).
  - Update mode says how to adopt a wiki written before its script was saved, as both NuGet retrofits did: one page sentence was wrong (RandomNameGeneratorLibrary's longest last name), everything else matched once printed (L-104).
  - Step 4 runs other hosts' snippets from the script, prints random examples only after a membership check, replays a golden capture that starts its own fixture server as a child process, and runs the npm script on the oldest Node in `engines` too (L-106, L-111, L-113). Both templates carry the helpers so the next run does not rebuild them.
  - Step 1 runs preflight even when the overlay lists the wiki as owed: one eval run took the record for the state (L-109; flaky, 1 of 5).
  - The page sets record the CLI set as tested twice; applications, monorepos, command-line tools and other hosts stay lacking, with TrailerClipper.Tool named as the candidate for the command-line set.
  - Update mode has an unhinted eval case (action-3) with a baseline, and the action grader lives in the repository (`evals/grade-action.py`), ignoring code when it counts wikilinks and ignoring tool results that only echo the draft.

### C-20260928-3 · 2026-09-28 · 0.2.0: output check, enable-wiki answer, golden captures, update-mode fixes, other hosts (`output-check-and-second-run`)
- because: user request (wikiwright 0.2.0 kickoff); the second run (seeded-random-utilities 2.0.0 wiki, commit 7980d4b); the update-mode rehearsal on get-title-at-url (wiki commit 2807e56); T-20260928-3; R-20260928-2; L-002 (resolved), L-012 (update), L-015, L-017 to L-022
- files: scripts/wikiwright.py (outputs, preflight host detection and elapsed seconds, check --partial, placeholder message); tests/test_wikiwright.py (17 tests); SKILL.md (Step 1, Step 3, Step 4, Step 6, Step 8, Update mode, intro); references/hosts.md (new); references/publishing.md (the four runs, the enable answer); references/page-sets.md (tested kinds table, npm library without a CLI, deterministic output, golden captures); references/npm.md (runtimes from npm, yarn Plug'n'Play, console.log form, time zones); templates/npm/wiki-verify.template.mjs (`example()`, saved output); templates/wiki-note.template.md (saved output, outputs step); evals (action-1 against seeded-random-utilities, new action-2, run-action.sh parameterised by REPO and CASE); LEARNINGS.md (duplicate L-013 renumbered to L-016; L-017 to L-022)
- What changed and why:
  - `wikiwright.py outputs <wiki dir> <verify output>` finds every block a page presents as output (a `text`, `console` or `output` fence, or an untagged or data fence after "Output:", "is:", "gives", "prints" and the like; `$ ` transcripts checked per command; `//=>` values matched as whole lines) and reports each one missing from the verification output, reading the fixture's `http://127.0.0.1:<port>` as `https://example.com`. It makes L-008 and L-009 checkable. On its first real use it found five page outputs on the published get-title-at-url wiki that the saved script never printed in the pages' form (L-019).
  - Update mode now diffs against a saved output. The rehearsal showed the old procedure ("compare with the pages") had no saved output and could not notice hand-converted outputs.
  - Preflight answers the open question: enabling the wiki does not create the repository (61 seconds without it, then 11 seconds after the maintainer's first-page save). It prints elapsed seconds, takes a URL or a clone, and stops with `STATE: other-host` for GitLab, Gitea, Forgejo, Azure DevOps or an unknown host instead of failing inside `gh`. The placeholder line no longer says "force-push allowed" (L-010).
  - Page sets record "npm library without a CLI" and "deterministic or seeded output" as tested, and say how a golden capture feeds Versions and upgrading (replay the capture script against the old and new versions, L-020).
  - `check --partial` for a draft of a few pages (L-015). references/hosts.md from primary docs, marked unverified; applications and monorepos are still listed as lacking.

### C-20260928-2 · 2026-09-28 · Lessons of the first run, get-title-at-url (`first-run-lessons`)
- because: L-007 `async-cli-with-fixture`, L-008 `print-as-the-page-shows`, L-009 `claims-audit`, L-010 `placeholder-fast-forward`, L-011 `run-the-old-majors`, L-012 `midsession-skill-load`; the first run of the skill (get-title-at-url 3.0.0 wiki, commit b271157; the repository's ai-docs/notes/2026-09-28-github-wiki.md)
- files: SKILL.md (Step 4: print as the page shows, run the old majors; Step 6: claims audit; Step 7: plain push over a cloned placeholder), references/publishing.md (placeholder row, push step), references/page-sets.md (Versions row), templates/npm/wiki-verify.template.mjs (asynchronous `cli()`, old-major hint), LEARNINGS.md (L-007 to L-012)
- The first real run found one template bug before it bit, one wrong instruction (the force-push), and three inferred sentences in a draft page; each is now a step or a template fix.

### C-20260928-1 · 2026-09-28 · Created as an evergreen unit
- because: user request
- files: SKILL.md, RESEARCH.md, LEARNINGS.md, evergreen.json (skills: also TESTS.md and evals/evals.json)
- Initial version. Tier `fast`, interval 14d. See R-20260928-1 for the research basis; the first test run, for a skill, is logged in TESTS.md.
