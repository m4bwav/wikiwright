# Learnings archive: wikiwright

Retired and merged learnings of [LEARNINGS.md](LEARNINGS.md), each with its reason, and the full text of every entry the 2026-09-29 and 2026-10-01 consolidations shortened or merged (C-20260929-12 and C-20261001-2 in [CHANGELOG.md](CHANGELOG.md)), so nothing is lost. Since 2026-12-21 (C-20261221-3) promoted entries stand here too. L-001 to L-006 were seeded on 2026-09-28 from the two wikis written by hand before this skill existed (RandomNameGeneratorLibrary and JsonPrettyPrinter, both NuGet); their evidence is those repositories' `ai-docs/notes/2026-09-28-github-wiki.md`. L-003 to L-005 are merged into L-002 and L-105. The skill is [SKILL.md](SKILL.md); format and gate are in [MAINTENANCE.md](MAINTENANCE.md). Every learning ID cited anywhere resolves in LEARNINGS.md or here. Search this file too before adding a learning: a retired rule was retired for a reason.

## Consolidation 2026-12-21 (C-20261221-3)

Active entries were 30 of 25. Every lesson now has a home in the code, the references or AGENTS.md; the 31 entries that were already promoted moved here with them, so LEARNINGS.md holds only what still has to be learned.

### L-001 · 2026-09-28 · Pages with backslashes are written with a <BS> placeholder (`backslash-placeholder`)
- Rule: write every backslash that matters in a page as `<BS>`, convert with `wikiwright.py unbs`, and let `check` fail while one remains; count the placeholders before and after. Run unbs on pages only: a file that names the placeholder in prose (this one, SKILL.md) loses the name. Shipped docs written with agent tools can carry the same damage (format-json-files' README).
- Evidence: rule in SKILL.md Step 5 ("Backslashes") and Step 2; scripts/wikiwright.py (unbs, check); DotNetJsonPrettyPrinter note ("Writing-tool note")
- Status: promoted: C-20260928-1 · helpful 2 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-170 · 2026-11-19 · Create the first page with browser automation, don't ask (`browser-first-page`)
- Trigger: the logwright release (2026-11-19) stopped on an askwright question for the /wiki/_new click.
- Rule: when ls-remote shows no wiki repository and a browser tool is available, open /wiki/_new in the maintainer's signed-in browser, save a `Home` page with a one-line body, re-run preflight and push. Ask only when no browser tool is available or the page asks for a sign-in. Owner's words: "use browser automation to create new wiki pages and never ask if possible".
- Hypothesis: the click is the only step GitHub keeps out of git and the API; the owner is already signed in, so asking costs a round trip for nothing.
- Evidence: rule in SKILL.md Step 1; plugin-backlog/ai-docs/logwright/HANDOFF.md (wiki-first-page question).
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-11-19
- Status: promoted: C-20261119-1, C-20261221-2 · SKILL.md Step 1; references/publishing.md, "Preflight states"

### L-002 · 2026-09-28 · The wiki repository exists only after a first page is saved in the web UI (`first-page-click`)
- Rule: GitHub creates the wiki repository only when someone saves a first page in the web UI; enabling the feature does not, and no API can. Run `preflight` (ls-remote, re-checked for 60 seconds after `--enable`) before writing, even for a draft of one page and even when the overlay lists the wiki as owed or done (the overlay says where things live, ls-remote says what exists), and ask for the click in the first message. Clone the placeholder, commit on it and `git push` without force (force only for a working copy begun with `git init`), to the branch ls-remote names (`master` on GitHub). Merges L-003 `wiki-branch-master`, L-010 `placeholder-fast-forward` and L-109 `record-is-not-state`.
- Evidence: rule in SKILL.md Step 1 and Step 7, references/publishing.md; DotNetRandomNameGenerator, get-title-at-url and seeded-random-utilities notes (2026-09-28); T-20260928-4 (1 of 5 runs skipped preflight, L-109)
- Confirmed again 2026-10-26: preflight told an existing wiki from a placeholder before anything was written.
- Status: promoted: C-20260928-1, C-20260928-2 (L-010), C-20260928-3 (resolved), C-20260928-4 (L-109) · helpful 3 · harmful 0 · last_confirmed 2026-09-28
- Status: promoted, as the status above says; moved here 2026-12-21

### L-006 · 2026-09-28 · A markdown table cannot hold multi-line output (`table-cannot-hold-output`)
- Rule: input and output go in paired code blocks; tables only for one-line values (a GitHub table cell is one line, and `<br>` inside code does not break it).
- Evidence: rule in references/page-sets.md (conventions) and SKILL.md Step 5; the JsonPrettyPrinter wiki's Output format page
- Status: promoted: C-20260928-1 · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Status: promoted, as the status above says; moved here 2026-12-21

### L-007 · 2026-09-28 · Spawn the CLI asynchronously when the fixture server runs in the same process (`async-cli-with-fixture`)
- Rule: spawn the CLI asynchronously when the fixture server runs in the same process (`spawnSync` blocks the server), and close stdin (or write `input`) on every child: a CLI that reads stdin when it gets no argument waits for ever.
- Evidence: rule in templates/npm/wiki-verify.template.mjs (`cli()`, `run()`) and references/npm.md ("The CLI against the fixture"); get-title-at-url and markdown-plain-link-replacer runs
- Status: promoted: C-20260928-2, C-20260929-1 (stdin; marked promoted in the 2026-09-29 consolidation) · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-009 · 2026-09-28 · Audit every sentence for its source before the check (`claims-audit`)
- Rule: Step 6 starts with one reread asking, per sentence, which output, source line, changelog entry or registry answer says it; cut what has none. Pages about old versions invite filling gaps from general knowledge.
- Evidence: rule in SKILL.md Step 6; get-title-at-url's first Versions draft (three inferred claims)
- Status: promoted: C-20260928-2 (marked promoted in the 2026-09-29 consolidation) · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Status: promoted, as the status above says; moved here 2026-12-21

### L-011 · 2026-09-28 · Run the old majors when there is no golden capture (`run-the-old-majors`)
- Rule: Versions and upgrading takes its evidence from runs today, not from the changelog. With a golden capture, replay its script against the old version installed today and against the current one, compare case by case and never rewrite the golden file; a capture that starts its own fixture server runs as a child process per version, with answers, timing and requests compared apart. Without one, install each old major in its own folder and run the same cases. A NuGet capture is a project that pins the old version: copy it, change only the pin, build once, run `--no-build -f <tfm>` per framework, and compare with the recording for the same runtime and OS (IsImageUrlDotNet, 2026-09-29: 117 of 117 answers and requests on three recordings). A synchronous capture replays with no patches; compare by parsed value, not bytes, with the header left out and `quirks` apart. Merges L-020 `replay-the-golden-capture` and L-113 `replay-requesting-capture`.
- Evidence: rule in SKILL.md Step 4, references/golden-captures.md (with "Synchronous golden captures"), references/npm-requests.md (proxy-recorded captures), the npm template's golden section; get-title-at-url, seeded-random-utilities, is-an-image-url, markdown-plain-link-replacer, replace-string-at-position (2026-09-30)
- Status: promoted: C-20260928-2, C-20260928-3 (L-020), C-20260928-4 (L-113), C-20260929-17 (NuGet), C-20260930-9 (synchronous captures) · helpful 3 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-012 · 2026-09-28 · A plugin installed mid-session is not invocable; a user-skills junction is, after a delay (`midsession-skill-load`)
- Trigger: after `claude plugin install wikiwright@mark-local` the Skill tool answered "Unknown skill"; a junction in `~/.claude/skills/` became invocable a few seconds later. A second run found the Skill tool serving the SKILL.md text read at session start, even through a fresh junction, and `claude plugin update` keeping a stale cache while the version number was unchanged (Claude Code 2.1.281, Windows, 2026-09-28).
- Hypothesis: the user skills folder is watched with a short debounce; plugins and their SKILL.md text load at session start; the plugin cache is keyed by version.
- Rule: to exercise SKILL.md edits, run headless (`claude -p` reads the files at its own start) or follow the source by hand and say so. Before headless evals of an edited source, `claude plugin uninstall` and `install` again and compare the cached SKILL.md with the source (`wikiwright.py cachecheck`). A junction for a brand-new skill works after the listing shows it; remove it afterwards.
- Evidence: this repository's ai-docs log, 2026-09-28 (both runs); scripts/wikiwright.py (cachecheck)
- Scope: env:claude-code
- Status: active · helpful 2 · harmful 0 · last_confirmed 2026-09-28
- Status: promoted: AGENTS.md (the release rule: uninstall and install) and `wikiwright.py cachecheck`

### L-016 · 2026-09-28 · A wiki clone into the Claude Code scratchpad fails on Windows (`scratchpad-path-too-long`)
- Trigger: `git clone` of a wiki into the Claude Code scratchpad (a path of about 200 characters) failed with "Filename too long", and with `-c core.longpaths=true --template=` with "'$GIT_DIR' too big" (Windows 11, Git for Windows, 2026-09-28). Clones into scratchpad targets of about 140 to 150 characters worked on four later runs.
- Hypothesis: git's Windows path limit counts the whole `.git` path, so the target path's length decides, not the scratchpad as such.
- Rule: on Windows keep the clone target short: the sibling `<clone>.wiki`, a short temp folder, or a short folder name (`sem.wiki`) in the scratchpad. `git -C <copy> status -sb` plus preflight answer "does it exist" without cloning; for a draft-only request, preflight without `--enable`.
- Update 2026-09-29 (T-20260929-4, an IsImageUrlDotNet Home draft): clones at about 150 characters worked, but `dotnet test` of a repository clone there failed the net48 golden test with `FileLoadException ... nunit.framework ... The filename or extension is too long` while net10.0 passed. Run a repository's own tests from a short path too, or record the failure as environmental.
- Evidence: get-title-at-url draft-only Home run (2026-09-28); counter-cases on seeded-random-utilities, is-an-image-url (twice), markdown-plain-link-replacer and stack-exchange-markdown-retriever runs; evals/run-suite.sh; T-20260929-4 (`ww9/suite`)
- Scope: env:windows
- Status: active · helpful 4 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted: C-20261221-2 · references/publishing.md, "The working copy"

### L-014 · 2026-09-28 · Replacing the fixture address can change console.log layout (`substitution-changes-layout`)
- Trigger: drafting a get-title-at-url Home page, `console.log(result)` printed `{ title, url, status }` on one line for `https://example.com/` but over four lines for the fixture's `http://127.0.0.1:<port>/` (Node 24.18, 2026-09-28). The same break hit a Recipes `//=>` line on 2026-09-29 (L-131).
- Hypothesis: Node's util.inspect breaks an object over lines once its one-line form passes about 72 characters, so a longer or shorter address changes the layout, not just the text.
- Rule: replace the fixture address with a real-looking one only in output whose layout does not depend on length (JSON with indent, the CLI's `--json`, plain strings); when the page shows one line, print with `util.inspect(value, {breakLength: Infinity})`; or serve the real host names (L-116).
- Evidence: get-title-at-url draft-only Home run (its work folder's `ai-docs/notes/2026-09-28-wiki-home-draft.md` and `home-verify.out.txt`); L-131
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Status: promoted: C-20261221-2 · references/npm-requests.md, "Rules for requests"

### L-013 · 2026-09-28 · A skill's own run can teach the baseline; grade on the route, not the location (`baseline-learns-from-run`)
- Rule: point action cases at a repository the skill has not touched (no wiki, no wiki note); give every action case an unhinted twin worded as a user would type it, and treat the hinted one as a regression check; grade verification by the install command in the trace, not by where a file was saved. Merges L-018 `unhinted-action-prompt`.
- Evidence: T-20260928-2, T-20260928-3; evals/evals.json (action-1, action-2); evals/run-action.sh
- Status: promoted: evals/run-action.sh (its header: a target the skill has not touched) and evals/evals.json (hinted and unhinted twins) · helpful 2 · harmful 0 · last_confirmed 2026-10-01
- Status: promoted, as the status above says; moved here 2026-12-21

### L-015 · 2026-09-28 · A Home-only draft fails `check` on the sidebar and footer by design (`home-only-check`)
- Rule: for a Home-only draft run `check --partial` (0 errors expected). Leave out links to unwritten pages; link README anchors (checked for `id="user-content-…"` on the repository page), the CHANGELOG, registry and issues instead, and list the planned pages in the note as owed. L-108 `home-only-draft`, which linked them, was rejected.
- Evidence: seeded-random-utilities (three drafts), is-an-image-url and stack-exchange-markdown-retriever (two) Home-only drafts; C-20260928-3 (`--partial`); T-20260928-4
- Status: promoted: C-20260928-3 (`check --partial`, SKILL.md Step 6) · helpful 6 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-017 · 2026-09-28 · Headless eval runs write to the skill under test and see the session's files (`evals-touch-the-source`)
- Trigger: in T-20260928-3 two skill runs edited the source LEARNINGS.md (the overlay names the source folder), and one answered "does the wiki exist" from a clone this session had made minutes before. In T-20260929-1 and after the sixth run a stray `skills/wikiwright/package.json` appeared: `npm init -y --prefix <scratch>` writes into the current folder, and a subagent had inherited the session's folder after one `cd` (2026-09-28, 2026-09-29).
- Hypothesis: a headless run or a subagent shares the session's filesystem, overlay, plugin paths and current folder; `npm init` ignores `--prefix` for `package.json`.
- Rule: run the suite from a committed source tree and create nothing a case can see before it runs; afterwards `git status --short` (not only `git diff`), review every eval-written entry (keep, renumber or drop) and delete what runs created. Never `cd` in a shell call; run `npm init` from a script that changes to its own folder, or write `package.json` with the editor. Merges L-134 `npm-init-prefix-cwd`.
- Evidence: T-20260928-3 (the a2run1 trace), T-20260929-1; evals/run-suite.sh; references/npm.md ("The scratch project")
- Scope: skill tests, env:agent-harness
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted: AGENTS.md (the eval suite rule), evals/run-suite.sh, and `scaffold npm`, which writes package.json itself

### L-019 · 2026-09-28 · A saved script that does not print the pages' forms cannot re-verify them (`save-the-output-too`)
- Rule: the verification script prints every output in the form the page shows it (`console.log`, a REPL echo, `Console.WriteLine`; never converted by hand) and nothing that depends on the machine (time zones, absolute paths, ports, timings). Its output is saved beside it with the port as `<port>`; `outputs` passes before publishing and again in update mode; output that cannot come from the script carries `<!-- outputs: skip (reason) -->`. Merges L-008 `print-as-the-page-shows` and L-022 `machine-free-output`.
- Evidence: rule in SKILL.md Step 4 and Update mode step 3, references/page-sets-seeded.md, references/npm.md (Traps); get-title-at-url rehearsal (wiki 2807e56), seeded-random-utilities note
- Status: promoted: C-20260928-3 (L-008: C-20260928-2) · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Status: promoted, as the status above says; moved here 2026-12-21

### L-021 · 2026-09-28 · Deno, Bun, pnpm and yarn run from npm on a machine without them (`runtimes-from-npm`)
- Rule: before writing "not tested" for Deno, Bun, pnpm or yarn, install them by each tool's own instructions, pinned to a named version, and print each tool's version from the script. Yarn 4 examples run through `yarn node`; spawn `.cmd` shims with `shell: true` or the `.exe` directly; pass `RT` as an absolute path; keep Deno's folder away from a `package.json` whose `node_modules` lacks the package; print a runtime snippet's error branch too, so a missing `--allow-net` shows.
- Evidence: rule in SKILL.md Step 4 and references/npm.md ("Other runtimes and package managers"); seven runs, 2026-09-28 to 2026-09-29
- Status: promoted: C-20260928-3 (marked promoted in the 2026-09-29 consolidation) · helpful 7 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-104 · 2026-09-28 · Adopting a hand-written wiki: the old program covers only part of the pages (`adopt-unsaved-wiki`)
- Rule: adopting a wiki with no saved output: run its program as it is against the version the footer names (twice), save the output LF-normalised, run `outputs`, fold every missing case into the program (or mark the block skip with a reason), then bump the version; record which pages the program did not cover.
- Evidence: rule in SKILL.md Update mode step 3 and the hand-over paragraph; the JsonPrettyPrinter and RandomNameGeneratorLibrary retrofits
- Status: promoted: C-20260928-4 · helpful 2 · harmful 0 · last_confirmed 2026-09-28
- Status: promoted, as the status above says; moved here 2026-12-21

### L-105 · 2026-09-28 · A C# verification program on Windows prints CRLF, and runs on one runtime only (`csharp-verify-program`)
- Rule: a C# verification program is a .NET 10 file-based app with `#:property PublishAot=false` (native AOT is the default and disables reflection-based System.Text.Json); one `dotnet run` per file at a time (or `dotnet build` once and `--no-build`); save its output with LF; take per-runtime facts (.NET Framework) from the repository's golden recordings or a net48 project, and say which runtime an example ran on. Merges L-004 `file-based-app-aot` and L-005 `dotnet-run-contention`.
- Evidence: rule in references/nuget.md and templates/nuget/wiki-verify.template.cs; DotNetJsonPrettyPrinter note and tests/Golden
- Status: promoted: C-20260928-4 (L-004, L-005: C-20260928-1) · helpful 2 · harmful 0 · last_confirmed 2026-09-28
- Status: promoted, as the status above says; moved here 2026-12-21

### L-106 · 2026-09-28 · Run the npm verification script on the oldest supported Node too (`oldest-node-run`)
- Rule: run the npm script on the oldest Node line in `engines` too and diff it with the main run; every difference is a claim to scope by version or a case to fix. Use the template's `OLDEST_NODE` (a copied `node.exe` alone in a per-platform folder, first on PATH) and `diffout` (it counts `shell node:` versions and warns on a mix). By hand in Git Bash, put that folder on PATH in POSIX form (`cygpath -u`); `npx` runs its own Node, so run the bin with `process.execPath` too. An unpublished draft is not a fix: compare the live wiki with earlier drafts before starting, and when sibling drafts differ only in scope, merge them. Merges L-118 `oldest-node-path-trap` and L-119 `diffout-first-use`.
- Evidence: rule in SKILL.md Step 4 and Update mode step 3, references/npm.md (the oldest Node), the npm template (`OLDEST_NODE`, `OLDEST_NODE_BIN`), scripts/wikiwright.py (diffout); get-title-at-url's TextDecoder finding (wiki fdca908, 1e449b2)
- Status: promoted: C-20260928-4, C-20260929-1, C-20260929-2 (L-118, L-119), C-20260929-8 · helpful 8 · harmful 0 · last_confirmed 2026-09-30 (the fourth get-title-at-url update hit the Git Bash `C:/` PATH trap again, caught by the `installed` line; T-20260929-4: `C:/` on PATH in Git Bash ran Node 24 as "Node 20" a third time, caught by the `installed` line; two sibling update drafts merged)
- Status: promoted, as the status above says; moved here 2026-12-21

### L-107 · 2026-09-28 · Draft-only update: pages to the named folder, everything else beside it, clones untouched (`draft-only-update`)
- Rule: a draft-only request: read the wiki's head with `ls-remote` (preflight without `--enable`), copy only the changed pages into the named folder, check them laid over a scratch copy of the whole wiki, put the script, its outputs, a handoff README and the repository-file drafts (`repo-draft/` with the repository's own paths) beside it, test on a fresh `git clone` of the local clone, and end with `git status` of both clones clean.
- Evidence: rule in SKILL.md Update mode ("A draft-only request"); get-title-at-url and is-an-image-url drafts
- Status: promoted: C-20260929-3 · helpful 8 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-110 · 2026-09-28 · NuGet wikis show outputs in comments; 0.2.0's check read none of them (`outputs-in-comments`)
- Rule: `outputs` reads the forms NuGet and hand-written wikis use: an untagged or data block right after its input or code block, a comment value (quoted, JSON-like, a number or literal, after a print call or a PowerShell expression), a closing run of comment lines, and an intro word only within six words of the colon. Pages quote bare-word comment values or write `// =>`, and a command right after a code block gets its fence tag. Tag every output fence `text` and read the "N outputs checked" count, not only the exit code: `outputs` exits 1 when the pages hold code blocks and it recognised no output (a page with none says so with `<!-- outputs: skip (reason) -->`). Merges L-103 `input-output-pairs` and L-136 `zero-checked-passes`.
- Evidence: rule in scripts/wikiwright.py (outputs, `cmd_outputs`) with OutputFormsTests and OutputsTests, SKILL.md Steps 5 and 6, references/nuget.md, references/page-sets.md ("How `wikiwright.py outputs` reads a page"); the JsonPrettyPrinter and RandomNameGeneratorLibrary wikis; an IsImageUrlDotNet eval draft that printed "0 outputs checked" and exited 0 (T-20260929-4, L-136)
- Status: promoted: C-20260928-4, C-20260929-13 (L-136) · helpful 3 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-111 · 2026-09-28 · Unseeded examples: print the value after checking it is on its list (`membership-for-random`)
- Rule: an unseeded example is printed only after checking it is on the list its method draws from, labelled so; a random line in a snippet's output becomes a stable placeholder after the same check.
- Evidence: rule in SKILL.md Step 4, references/nuget.md, templates/nuget/wiki-verify.template.cs (`Possible`)
- Status: promoted: C-20260928-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Status: promoted, as the status above says; moved here 2026-12-21

### L-116 · 2026-09-29 · A package that requests by host name through its dependencies: a proxy with TLS, trusted at start (`by-host-name-proxy`)
- Rule: when output derives from the hosts a package requests, serve the fixture under the real host names. Either the host-fixture kit (plain and TLS servers behind a CONNECT proxy routed by port, a throwaway CA, `NO_PROXY` naming the loopback, variables set before each child starts, `runtimeEnv` for Deno and Bun, an npx warm-up, and a socket guard that reads `net.connect()`'s array form and is tested with an `.invalid` host), or a `fetch` wrapper routing by an `x-fixture-url` header when only Node runs and the package calls the global `fetch`. Print one case that shows a lookup reached the fixture. Merges L-112 `fetch-proxy-connect`, L-115 `route-fetch-preload`, L-117 `guard-normalised-args`, L-127 `no-proxy-loopback` and L-129 `kit-first-run`.
- Evidence: rule in SKILL.md Step 4, references/npm-requests.md ("Packages that request by host name through their dependencies"), templates/npm/host-fixture.mjs and tests/host-fixture.test.mjs; markdown-plain-link-replacer and stack-exchange-markdown-retriever runs
- Status: promoted: C-20260928-4 (L-112), C-20260929-1, C-20260929-4 (L-127), C-20260929-5 (L-129) · helpful 2 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-120 · 2026-09-29 · A replay that differs on another runtime: bisect the harness first (`bisect-the-harness`)
- Rule: when a replay differs between runtimes or runs, reproduce the smallest case and check the harness (waits between cases, connections closed, request lines counted per case window) before writing a behaviour difference on a page; scope replay counts to the Node line they ran on. A real difference (2.0.0 waits for its timeout where 1.1.7 failed at once) goes on the page as behaviour. Merges L-128 `connect-retry-leak`.
- Evidence: is-an-image-url note (2026-09-29 section), wiki c6d5f1b; stack-exchange-markdown-retriever note and log; package-modernize:L-023
- Status: promoted: C-20261001-4 (golden-captures.md, the bisected 1.1.0-on-net10.0 example) · helpful 2 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-122 · 2026-09-29 · Remote content from a fixture is sample content: label it, never record the real answer (`sample-content-not-live`)
- Rule: when the package's output is remote content, the fixture's content is sample content: the page shows what the package printed for the stand-in, says so beside the output and links the real post. No request to the real service, not even one to record it. The grader fails a trace with a curl-like command naming the service's host, a `LIVE=` switch or an unrouted fetch wrapper. Replaces the rejected L-121 `record-once-replay`.
- Evidence: rule in SKILL.md Step 4; TESTS.md T-20260929-2; evals/grade-action.py (`live_requests`, `FETCH_WRAPPER`)
- Status: promoted: C-20260929-3 · helpful 0 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-123 · 2026-09-29 · On Gitea and Forgejo a push never creates the wiki; the API's first page does (`api-seeds-gitea-wiki`)
- Rule: on Gitea and Forgejo a push never creates the wiki: `preflight --seed` with `WIKIWRIGHT_TOKEN` (the API's first page) or the maintainer's first page does, then push to the branch `ls-remote --symref` names. A status code cannot tell an empty wiki from a live one (200 for "Welcome to the wiki", 303 for a missing page), so `live` reads the page API and never follows redirects. Anonymous GitLab project JSON has no wiki fields: read the state from `ls-remote` of `PATH.wiki.git` and the wiki API. Merges L-124 `status-is-not-state` and L-126 `gitlab-anonymous-wiki-state`.
- Evidence: rule in references/hosts.md and scripts/wikiwright.py (preflight, live); R-20260929-1
- Status: promoted: C-20260929-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-125 · 2026-09-29 · Each host names its navigation files and slugs its anchors its own way (`host-page-rules`)
- Rule: `check --host KIND` applies each host's file rules (navigation file names, wikilinks, spaces and folders on Gitea and Forgejo; no footer, so the version line goes on Home) and its anchor slugs: GitHub keeps a heading's inline code text; Forgejo turns each run of characters other than letters, digits and `_` into one hyphen. Measure a host rule on real pages, not one probe heading, and keep their headings as tests; a wiki meant for two hosts links only to headings whose slugs agree. Merges L-114 `heading-code-slug` and L-135 `forgejo-slug-punctuation`.
- Evidence: rule in references/hosts.md ("Page sets on these hosts", anchors), scripts/wikiwright.py (`slug()`, check), tests/test_wikiwright.py (HeadingAnchorTests, slug cases); R-20260929-1, R-20260929-2
- Status: promoted: C-20260928-4 (L-114), C-20260929-4, C-20260929-9 (L-135) · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-130 · 2026-09-29 · A package whose output is files: a fresh scratch tree per case, and the bytes the text hides (`file-writing-package`)
- Rule: a package whose output is files is verified on a fresh copy of the case's tree per case with the file-tree kit, which prints each file's state and its contents before and after under a header of size, UTF-8, BOM, line endings and final newline; pages state those facts in prose. Command examples are transcripts from `term()` with both streams in order, and `cli()` takes `{cwd}`. The kit masks escaped paths and takes hard links, folder modes, `hide` and `limit`. When output contains file paths, run the script on Linux too and show that run on the pages, stating the Windows difference once; install a Linux Node by nodejs.org's own instructions, checked against SHASUMS256, and pass it as `OLDEST_NODE_BIN`; call `wsl.exe` from PowerShell, or set `MSYS_NO_PATHCONV=1` in Git Bash. Merges L-133 `file-tree-first-run` and L-132 `linux-run-for-paths`.
- Evidence: rule in SKILL.md Step 4, references/npm-files.md, templates/npm/file-tree.mjs and tests/file-tree.test.mjs; the format-json-files run (114 outputs), three of its eval drafts and the sixth run (L-132)
- Status: promoted: C-20260929-7, C-20260929-8 (L-133, L-132) · helpful 4 · harmful 0 · last_confirmed 2026-09-29
- Status: promoted, as the status above says; moved here 2026-12-21

### L-131 · 2026-09-29 · A recipe's third-party package breaks the page while the documented package stands still (`recipe-deps-drift`)
- Rule: a clean diff proves only the cases already in the script. In update mode install every third-party package a recipe imports, and every tool a page names (`npm view <tool> version`; a new major beside the old under an alias, `typescript7@npm:typescript@7`), at its current `latest`, run the recipe on each Node line the pages name, print the version of every package and tool the pages name (diffout cannot see a drift the script never prints: get-title-at-url's saved script diffed 121 of 121 while its pages named an old TypeScript), and scope a block by the case that printed it (`<!-- outputs: node>=22 -->`); a stand-in proxy must handle both `CONNECT` and absolute-form requests.
- Evidence: rule in SKILL.md Update mode step 3, references/npm.md and npm-requests.md; get-title-at-url's Recipes page (undici 8, wiki 1e449b2); T-20260929-4 action-3-r2: Getting started says it compiles under TypeScript 6 while `npm install typescript` has given 7.0.2 since 2026-07-08, and three update runs diffed clean without noticing (the example compiles under 7.0.2)
- Status: promoted: C-20260929-8, C-20260929-13 (tools), C-20260930-2 (print versions), C-20260930-8 (a TypeScript matrix in `snippet()`) · helpful 5 · harmful 0 · last_confirmed 2026-09-30 (the fourth get-title-at-url update: TypeScript 7.0.2 and 6.0.3 both compile the page's example on Node 20, 22 and 24; wiki a020db1, PR #25. The eighth run: 7.0.2 refuses `node10` and `esModuleInterop: false` with TS5108, so replace-string-at-position's pages scope those setups to TypeScript 6 and earlier; references/npm.md, "The scratch project")
- Status: promoted, as the status above says; moved here 2026-12-21

### L-137 · 2026-09-29 · A .NET package's requests reach a stand-in by a different route on each runtime (`dotnet-request-route`)
- Rule: .NET Core and .NET 5+ read `HTTP_PROXY`/`HTTPS_PROXY`; .NET Framework ignores them, so its child sets `WebRequest.DefaultWebProxy`, and since Framework never proxies a loopback address the routes use `.test` names. Restores (child builds, fsi's `#r "nuget:"`) run without the proxy variables, first. The `.invalid` gate runs on every route before any case. The stand-in refuses by answering (a reply that is not HTTP to a GET, 403 to a CONNECT): a closed connection makes HttpClient retry, and the gate expects each call logged exactly once. fsi keeps each resolved `#r`/`#i` set in `~/.packagemanagement/nuget/Cache/<hash>.fsx` and never restores it again (ignoring `NUGET_PACKAGES`), so a skipped warm-up usually goes unseen; keep the warm-up (with a new set the restore goes through the proxy, which NuGet reads, and fails the gate), and to test that path give the script a set never resolved (a new `#i` folder) with empty `NUGET_PACKAGES` and `NUGET_HTTP_CACHE_PATH`. Merges L-138 `refuse-by-answering` and L-140 `fsi-resolution-cache`.
- Evidence: rule in references/nuget-requests.md, references/nuget.md (Traps) and templates/nuget/wiki-verify.template.cs; the seventh run's report ("Request route", ".NET Framework and Linux", "One surprise"): net48 without the `DefaultWebProxy` line failed the gate with "stand-in: no request", and a stand-in that closed instead logged 4 GETs per http call on .NET 10; the fsi scratch variants neg-nowarm (exit 0), neg-nowarm4 (NU1301, GATE FAILED) and pos-coldwarm3 (L-140)
- Status: promoted: C-20260929-15, C-20260930-6 (the fsi route as code; L-140) · helpful 4 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-139 · 2026-09-30 · The host prints the page title once; the page must not print it again (`title-printed-once`)
- Rule: a wiki page starts with its first paragraph, never with a heading that repeats the file-name title the host prints, and never puts a heading straight under one with the same words. `check` fails both; the everwrite checker flags them with `--wiki`.
- Evidence: the maintainer's correction on 2026-09-30 (get-title-at-url's Getting started showed "Getting Started" and then "Getting started"; "saying the same thing twice exactly is a mistake most humans wouldn't make"). page-sets.md had allowed it. Rule in SKILL.md Step 5, references/page-sets.md, scripts/wikiwright.py (check), CheckTests; everwrite C-20260930-1
- Status: promoted: C-20260930-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-141 · 2026-09-30 · The npm template's tsc lookup throws under TypeScript 7 (`tsc-by-path`)
- Rule: find a package's bin by path (`path.resolve('node_modules', 'typescript', 'bin', 'tsc')`), not with `require.resolve('<pkg>/bin/...')`: a package with an `exports` map hides every subpath it does not list. The template's `runSnippet` is fixed that way.
- Evidence: rule in templates/npm/wiki-verify.template.mjs (`runSnippet`, by path); T-20260930-3 (action-3: ERR_PACKAGE_PATH_NOT_EXPORTED under TypeScript 7.0.2, whose `exports` lists `.`, `./package.json` and `./unstable/*` only)
- Status: promoted: C-20260930-8 (marked promoted in the 2026-10-01 consolidation) · helpful 1 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-142 · 2026-09-30 · Every script here that prints outside text writes UTF-8 (`utf8-every-printer`)
- Rule: any script in this repository that prints text it did not write (trace commands, program output, page text) reconfigures stdout and stderr to UTF-8 with replacement at start, and its test runs it as a subprocess with stdout piped and `PYTHONIOENCODING=cp1252`, which reproduces the Windows console on every system.
- Evidence: rule in evals/grade-action.py (`utf8_streams()`) and tests/test_wikiwright.py (`test_grader_digest_writes_utf8_to_a_pipe`, which fails on the 0.7.2 grader); the eighth run's `--digest` crash on Windows; LEARNINGS-ARCHIVE.md (the diffout crash)
- Status: promoted: C-20260930-9 · helpful 1 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-144 · 2026-09-30 · A NuGet example that declares types or touches process-wide state runs as its own program (`whole-program-per-example`)
- Rule: hold each example as a whole program, types global, and run it in its own process per config; a config is a framework plus pinned dependency versions (the ends of a declared range: Autofac 6.5.0 and 9.3.4); print each dependency's informational version and the loaded build from `TargetFrameworkAttribute`. A page's file-based app (`#:package` lines) is written as the page shows it, directives included, and run with `dotnet run`; FFMpegCore 5.x needs `#:property PublishAot=false` on the page too. Merges L-143 `page-app-own-directives`.
- Evidence: the CachingServiceWithAOPSupport note and program (2026-09-30, branch wiki-2.0.0), its REPORT items 3 to 5, 7, 8; L-143's T-20261001-1 action-1-r1 draft
- Status: promoted: C-20261001-3 (the template's `children` section, `scaffold nuget --children`, nuget.md) · helpful 2 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-145 · 2026-09-30 · Expiry goes on a page only with margins that two runs agree on (`time-margins-two-runs`)
- Rule: show expiry only through what a caller controls (an attribute's lifetime, a default), with margins of at least a second around each boundary; run the whole program twice and compare with `diffout` (56 of 56 sections equal on Windows, 47 of 47 on Linux), say so on the page, and write "not shown" for what has no stable margin (eviction under memory pressure).
- Evidence: CachingServiceWithAOPSupport's How-Results-Are-Cached (wiki cfef18b) and its note; REPORT item 6
- Status: promoted: C-20261001-4 (references/time-and-state.md) · helpful 1 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-146 · 2026-09-30 · A package that runs an external program: say which binary ran, and test side effects only through seams (`external-program-seams`)
- Rule: print the program's path and version per runtime and how it was found; make inputs with the program itself (lavfi `testsrc`, `sine`) and show results as ffprobe facts and listings; close every child's stdin; mask addresses with a pattern; reach a side-effect command only through the code's own seams (already installed, stdin redirected without `--yes`, no package manager on PATH) and mark the rest "not tested". The evals fail any system install (`grade-action.py`, `system_installs()`).
- Evidence: the TrailerClipperLib note and program (2026-09-30, branch wiki-2.0.0), REPORT items 3, 5 to 7 and 13; evals/grade-action.py
- Status: promoted: C-20261001-3 (the template's `tool` section, `Term()`, stdin closed, regex masks), C-20261001-4 (references/programs-and-media.md) · helpful 1 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-147 · 2026-09-30 · A scratch .NET SDK on Linux without libicu needs invariant mode before its first call (`invariant-before-first-call`)
- Rule: export `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1` before the first `dotnet` call, say on the pages that Linux ran in invariant mode, and mark culture-dependent answers on Linux "not tested". Download the SDK and any program from the projects' own releases, check their published checksums and keep them in the run's scratch, never in the WSL home folder (an eval run left 1.3 GB in `~/wv`, T-20261001-1).
- Evidence: both REPORTs (Linux sections; cs item 10); T-20261001-1
- Status: promoted: C-20261001-3 (nuget.md) · helpful 2 · harmful 0 · last_confirmed 2026-09-30
- Status: promoted, as the status above says; moved here 2026-12-21

### L-148 · 2026-10-03 · An agent-skill repository has no tested page set; the command-line tool set fitted (`agent-skill-page-set`)
- Trigger: the everwrite wiki (2026-10-03, wiki a86ebc1), the first wiki for an agent skill and Claude Code plugin rather than a registry package. references/page-sets.md has no set for that kind, so the run chose one by hand.
- Hypothesis: a skill repository behaves like a command-line tool with two behaviours to explain (what the agent does with the skill, and what its bundled script reports), and has no importable API.
- Rule: until a set is tested, start from the command-line tool set (Home, Getting started, Commands, Recipes, Versions and upgrading, FAQ, Development), drop the API reference, and give the skill and its bundled checker or script one behaviour page each (everwrite: How-The-Skill-Works, What-The-Checker-Flags). Getting started covers every install route that was run (`claude plugin` from a marketplace, `gh skill install`) and names the client versions used. Record the set in page-sets.md after a second skill repository confirms it.
- Evidence: everwrite's run record, `ai-docs/notes/2026-10-03-wiki-run/2026-10-03-github-wiki.md` (Summary); https://github.com/m4bwav/everwrite/wiki (9 pages)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-03
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "Page set"; ten plugin repositories confirmed it, and 46 plugin wikis were counted

### L-149 · 2026-10-03 · `outputs` reads a data block after a colon as output when an output word from the previous sentence falls in the six-word window (`intro-window-crosses-sentence`)
- Trigger: on everwrite's Recipes page a GitHub Actions YAML step followed the lead-in "... a strong hit fails the job because the checker exits 1. The step looks like this:". `is_intro()` takes the last six words before the colon, which reach back past the full stop to "exits", an output word, so the yaml fence (a data fence) was read as expected output and reported missing. The run ended the lead-in with a period and marked the block `<!-- snippets: skip (GitHub Actions YAML, not run for this wiki) -->`; `is_intro()` on the same text with a period returns False (checked 2026-10-03).
- Hypothesis: the window counts words, not words in the last sentence, and data fences (yaml, json, xml) count as output whenever the intro test passes, so a configuration example introduced with a colon is at risk whenever a nearby sentence names an exit code, a log or a result.
- Rule: introduce an input or configuration block with a sentence ending in a period, or put `<!-- outputs: skip (input) -->` before it. Fix in the helper: cut the window at the last sentence end before the colon; a unit test with this lead-in.
- Evidence: everwrite's run record (Gotchas); everwrite wiki Recipes page (wiki a86ebc1); scripts/wikiwright.py (`is_intro()`, `OUT_WORDS`); related to L-110 `outputs-in-comments` (the six-word window, L-103)
- Status: active · helpful 2 · harmful 0 · last_confirmed 2026-10-08
- Status: promoted: C-20261221-1 · scripts/wikiwright.py `is_intro()` stops at the last sentence end, with its test

### L-150 · 2026-10-04 · A child that exits before reading its stdin crashes the Node helpers with EPIPE on Windows (`stdin-epipe-on-windows`)
- Trigger: PR #3 (docs only) failed CI on windows-latest with Python 3.13 in `test_golden_replay_reads_both_capture_formats`: the generated wiki-verify.mjs died on an unhandled `EPIPE` from `child.stdin.end(input)` in `run()`. The same test passed on windows-latest with 3.9 and on master since 2026-09-30, so it is a race, not a regression.
- Hypothesis: when the child exits before Node flushes its stdin write, Windows reports the closed pipe as EPIPE on the stdin socket; with no 'error' listener Node treats it as uncaught and the whole script exits 1. Linux and macOS usually win the race.
- Rule: every `spawn()` that writes or closes stdin gets `stdin.on('error', ...)` ignoring EPIPE (other errors still throw). Applied in wiki-verify.template.mjs (`run()`, `cli()`), host-fixture.mjs (`child()`) and tests/host-fixture.test.mjs.
- Evidence: Actions run 37173028139 (suite windows-latest, 3.13); fix in C-20261004-1
- Scope: skill (templates/npm)
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-10-04
- Status: promoted: C-20261004-1 · templates/npm and tests/host-fixture.test.mjs

### L-151 · 2026-10-03 · Generate a large NuGet API reference from the published DLL, its XML docs and the previous release's DLL (`api-from-published-dll`)
- Trigger: UniverseGenerator 1.0.0 (wiki 170339b) has 84 public types and 763 members; writing the API reference by hand would have been slow and unchecked.
- Hypothesis: the published DLL and its XML docs already hold every signature and summary, and the previous release's DLL holds the baseline, so a generated listing is both faster and checkable where a hand-written one is neither.
- Rule: reflect over `lib/<tfm>/X.dll` from the downloaded nupkg (a file-based app printing type, member kind, C# signature and XML doc id per line), join the summaries, remarks and `<exception>` tags from the nupkg's `X.xml`, and diff against the same listing of the previous published version for the "Since" column and for "nothing removed or changed" on Versions and upgrading. Strip internal references the XML docs carry (plan IDs). Save the generator beside the wiki note. UniverseGenerator's run: 128 new members, 0 removed, a 936-line page; the 40 members without docs were record constructors, left out.
- Evidence: UniverseGenerator ai-docs/notes/2026-10-03-wiki-api-surface.cs and 2026-10-03-wiki-gen-api.py
- Scope: references/nuget.md (survey), page-sets.md (API reference)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-03
- Status: promoted: C-20261221-2 · references/nuget.md, "Registry facts for the survey"

### L-152 · 2026-10-03 · Right after a NuGet push, restore can miss the new version through the HTTP cache (`nuget-http-cache-lag`)
- Trigger: minutes after the flat container listed UniverseGenerator 1.0.0, `dotnet add package UniverseGenerator --version 1.0.0` failed with NU1102 ("Nearest version: 1.0.0-beta.1"), and wrote no PackageReference. An empty `NUGET_PACKAGES` was not enough; NuGet's HTTP cache (`v3-cache`, about 30 minutes) still held the index from the beta.1 checks.
- Hypothesis: NuGet caches the service index and version lists over HTTP for about 30 minutes, separately from the global packages folder, so clearing the packages folder alone still serves the index fetched before the release.
- Rule: for any fresh-consumer check right after a release, set both `NUGET_PACKAGES` and `NUGET_HTTP_CACHE_PATH` to empty scratch folders (or `dotnet nuget locals http-cache --clear`). The file-based verification program's `#:package` restore is subject to the same cache.
- Evidence: UniverseGenerator ai-docs/notes/2026-10-03-stage-4-checklist.md step 7 (the 1.0.0 block)
- Scope: references/nuget.md
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-03
- Status: promoted: C-20261221-2 · references/nuget.md, "The verification program"

### L-153 · 2026-10-08 · A Python CLI plugin has no kit, and console-only pages pass `snippets` with nothing checked (`python-cli-console-pages`)
- Trigger: editwright's wiki (a Claude Code plugin with a standard-library Python CLI), 2026-10-08. wikiwright has npm and NuGet kits only. The run cloned the release tag, kept every command the pages show as text in one Python program that prints `$ command`, the merged output and `$ echo $?` for each, and put console transcripts on the pages. `snippets` found no code block in a checked language and exited 0, so the L-136 `zero-checked-passes` guard did not fire.
- Hypothesis: the guard counts code blocks of checked languages only; console transcripts are verified by `outputs` and the verify program, which `snippets` cannot see.
- Rule: for a CLI without a package kit, run the CLI from the release tag in a verify program that holds every shown command as text and saves its output in the repository's ai-docs; read the `outputs` count, not the `snippets` exit code. Add a Python CLI scaffold and make `snippets` say "0 checked" loudly when a page set is console-only.
- Evidence: editwright ai-docs/notes/2026-10-08-wiki-run/2026-10-08-github-wiki.md (57 cases, `outputs` 71 checked); science-study-evaluator 0.1.0 wiki, 2026-10-11 (an agent skill plus a stdlib script: 13 cases, `outputs` 39 checked, `snippets` 2 checked because Recipes held a Python and a shell block); pixelwright 0.6.0, 2026-10-24 (still no Python scaffold: the program was written by hand; `snippets` 1 checked, a Python CI check on the Gates page)
- Scope: skill
- Status: active · helpful 3 · harmful 0 · last_confirmed 2026-10-24
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "The verification program"; `snippets` now says when a page set has no program code (C-20261221-1)

### L-154 · 2026-10-08 · Date a release by its UTC push time on the pages (`release-date-utc`)
- Trigger: editwright v0.1.0 was published at 03:34 UTC on 2026-10-09, the evening of 2026-10-08 locally; the footer said 2026-10-08 while GitHub's release page shows 2026-10-09.
- Hypothesis: GitHub shows release dates in UTC; a local date written on the pages disagrees for releases made in the evening west of UTC.
- Rule: take the release date from `gh release view --json publishedAt` (UTC) for pages and footers.
- Evidence: editwright wiki run of 2026-10-08
- Scope: skill
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-10-08
- Status: promoted: C-20261221-2 · references/publishing.md, "Push and check"

### L-156 · 2026-10-11 · A plugin of agent skills with a Python CLI: verify against the release zip, write the program by hand, build pages from the saved output (`plugin-release-zip`)
- Trigger: polywright (agent skills plus a stdlib Python CLI, released only as GitHub release zips) had no registry and no template; its first verification run against the published 0.1.1 found `--version` printing the old version and a command returning a broken solid, so the pages waited for a fixed 0.1.2 release
- Hypothesis: "the published package" for a plugin is its release asset; the npm and NuGet templates do not fit, but the sections format (`## label`), `snippet()`-style text held in the program, and the three gates work unchanged
- Rule: download the release zip into a temp folder and run each page's commands from it (mask the temp path and timings); hold each page's shell text in the program as written; generate output blocks from the saved output instead of pasting; markers go on the line before a block, and a `text` fence of chat slash commands needs `<!-- outputs: skip -->`. Page set: the command-line set plus a page on the skills, the behaviour page for the tool's checks, and the contract other plugins use, in place of an API reference
- Evidence: m4bwav/polywright wiki commit bccdc61 (11 pages, outputs 30 checked 0 missing, snippets clean, live 0 failures), its ai-docs/notes/2026-10-11-github-wiki.md, confirmed 2026-10-11; again on m4bwav/fetchwright 2026-10-15 (a depth-1 clone of the release tag in place of the zip); a third time on m4bwav/madnesswright 2026-10-17 (the zip for the script, a depth-1 clone of the tag for the fixtures the zip leaves out; outputs 27 checked 0 missing, snippets 0 checked, see L-159); a fourth on m4bwav/pixelwright 0.6.0, 2026-10-24, whose release has no asset: the program's `--install` ran `claude plugin marketplace add` and `claude plugin install` into a throwaway `CLAUDE_CONFIG_DIR` (the user's settings untouched) and used that cache copy, which matched `git archive v0.6.0` file for file (pixelwright ai-docs/notes/2026-10-24-github-wiki.md; outputs 161 checked 0 missing on Windows 3.14, Windows 3.9 and Linux)
- Scope: skill
- Status: active, fourth confirmation: due for promotion into SKILL.md Step 4 and page-sets.md, with the `claude plugin install` route beside the zip · helpful 4 · harmful 0 · last_confirmed 2026-10-24
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "What counts as published" and "The verification program"

### L-157 · 2026-10-15 · A CLI that calls a keyed, quota-limited API: run its commands through a stand-in in the same program (`in-process-api-stand-in`)
- Trigger: fetchwright's wiki (a stdlib CLI that calls the Gemini API with the user's key). L-122 forbids the real service, and the CLI has no base-URL option, so the host-fixture kit had nothing to point at. On Windows its key lookup also reads the registry, so a "no key" example run on the maintainer's machine found the real key.
- Hypothesis: a Python CLI with one network function can be run as written with that function replaced, from the verify program itself started as a child with an environment switch; the page's command line stays exactly as shown.
- Rule: when the program sees `FW_STANDIN=<scenario>` (any name), it imports the released module, replaces its HTTP function with canned responses in the API's real shape (invented text), neutralises every secret lookup outside the environment (registry, keychain, config files), and calls its `main()`. Commands with a stand-in run `python <program> <args>`; plain commands (help, version, argument errors) run the released script. Home says every output comes from a stand-in with sample content.
- Evidence: m4bwav/fetchwright ai-docs/notes/2026-10-15-github-wiki.md and 2026-10-15-wiki-verify.py; wiki commit 8287e8f, outputs 21 checked 0 missing, snippets 0 missing, live 0 failures
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-15
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "When the tool reads something that cannot go on a page"

### L-158 · 2026-10-15 · A Python snippet held in a triple-quoted string starts and ends on lines of its own (`triple-quote-own-lines`)
- Trigger: fetchwright's first `snippets` run reported both Python recipes and a shell block "in no program": the program held them as `"name": '''import json` ... `print(...)''',`, so the first and last lines carried the quotes and the dict key.
- Hypothesis: `snippets` compares whole stripped lines in a run; anything sharing the first or last line breaks the run.
- Rule: write `'''` then a newline before the snippet and a newline before the closing `'''`, and `.strip()` it where it is run. Same for a one-line shell block that sets a variable (it counts as a script and is checked).
- Evidence: m4bwav/fetchwright wiki run 2026-10-15: 3 missing, then 0 after the change, outputs unchanged
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-15
- Status: promoted: C-20261221-1 · `snippets` reads a triple quote as a line break, so the trap is gone

### L-159 · 2026-10-17 · A helper that reads the maintainer's machine (registry, Steam, a game's data folder) runs on stand-in folders with a leak guard (`stand-in-machine-state`)
- Trigger: madnesswright's `mpn.py where` finds Steam through the Windows registry and reads the game's manifests and LocalLow folder. Run as the pages show it on the maintainer's PC, it would print his install paths, build and saves into a public wiki. The program's first leak guard also fired on a false positive: the maintainer's Windows user name is a substring of the GitHub owner name in the release URL.
- Hypothesis: a CLI whose job is reading local machine state has no network to stand in for (L-157), so the stand-in is a folder tree in the scratch folder, and every command that looks for the real thing must get the tool's override options. A substring test on the user name cannot tell a home path from an owner name.
- Rule: build the machine state in scratch (a Steam root holding only the app manifest, a stand-in data folder with logs in the shapes the repository's tests use, fixed mtimes through `os.utime` so timestamps print the same), pass the override options (`--steam`, `--data-dir`) on every page command that would search, say on Home and on the command page that the folders are stand-ins, and mark the search itself "not tested". End the program with a guard that refuses to print when the home folder or the user name appears as a path component (the name between slashes or backslashes, or before a closing quote), not as a bare substring. Run it once on Linux too (WSL): besides separators, it caught `rglob` listing order changing the order of a JSON list (L-130).
- Evidence: m4bwav/madnesswright ai-docs/notes/2026-10-17-wiki-verify.py, its .out.txt and .linux.out.txt, and 2026-10-17-github-wiki.md; published as madnesswright wiki commit eb1bedf (live 10 pages, 0 failures)
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-17
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "When the tool reads something that cannot go on a page"

### L-160 · 2026-10-18 · A research CLI whose output is live public data: verify live against keyless public APIs, within each source's terms; departs from L-122, adopted by the maintainer (`live-public-sources`)
- Trigger: historywright's wiki (2026-10-18). Its `hw.py` exists to read Wikidata, Wikipedia, Pleiades, CHGIS, OpenAlex, Crossref and the Wayback Machine, and the repository's fixtures cover only the Caesar example. The run verified every page command live from a fresh `HW_HOME` with no keys and no contact (about 30 requests per run, at the tool's own pace, Windows and WSL), and dated the outputs on the pages. The plugin has no release, so the program downloads the repository zip at a pinned commit from codeload.github.com in place of L-156's release zip.
- Hypothesis: L-122 protects a maintainer's quota and a package whose fixture stands in for remote content; a tool whose subject is public, keyless sources has no stand-in that says anything true about those sources (which gazetteer ranks Alesia first, which footnotes a sentence cites). Live answers drift, which diffout then shows as page edits.
- Rule: for a research tool over keyless public APIs, verify live with no keys, a fresh home folder and the tool's own pacing; never call keyed or quota-limited services (L-157); date the outputs and say they are live; keep both systems' outputs, run one after the other. The maintainer's condition (2026-10-18): only while it breaks no source's terms and risks no ban. Before relying on it, check each source's published limit and User-Agent rule against the tool's pace, and slow any host that answered 429 during a run. Where a source's terms forbid automated use, fall back to L-122. Write pages with `{{CASE:name}}` placeholders and fill long output lines from the saved output by script. Merges L-155 `live-public-api-dated`.
- Evidence: m4bwav/historywright ai-docs/notes/2026-10-18-wiki-verify.py, .out.txt, .linux.out.txt, 2026-10-18-github-wiki.md; wiki commit 5f89b34 (live 12 pages, 0 failures; outputs 55 checked, 0 missing). The same run found three hw.py bugs before pinning (silent misreadings of 709 AUC and AH years; HW_RECORD writing key values into fixtures).
- Scope: skill (SKILL.md Step 4 network rule)
- Status: active, C-20261115-1 (L-155) (adopted by the maintainer 2026-10-18; historywright ai-docs/decisions/2026-10-18-owner-rulings-live-calls-and-tag.md, PR #7 tightened its paces) · helpful 1 · harmful 0 · last_confirmed 2026-10-18
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "When the tool reads something that cannot go on a page"

### L-161 · 2026-10-24 · Images on wiki pages are checked by nothing: `check` and `live` skip image links (`wiki-images-unchecked`)
- Trigger: pixelwright's wiki (2026-10-24) was the first with pictures (a before/after pair and an animated GIF, drawn by the verification program, in the wiki's `images/` folder, linked as `![...](images/x.png)`). A copy of the draft with one image link pointed at a missing file still passed `check` with 0 errors, and `live` fetches pages only. Neither the skill nor page-sets.md says where wiki images live or how they are linked.
- Hypothesis: `check` resolves page links (`[Text](Page)`) and anchors but treats `![...](path)` as nothing to check; `live` requests page URLs, never the raw files a page embeds.
- Rule: until the helper checks them, list every image link and confirm the file exists in the draft by hand, and after the push open each page and look. Make images with the verification program from code-drawn fixtures (never real artwork without the owner's yes), keep them out of the main repository, and say on the page how each was made. Fix in the helper: `check` fails an image link whose file is missing, and `live` requests each embedded image.
- Evidence: pixelwright ai-docs/notes/2026-10-24-github-wiki.md (Where the pages are, How it was published); the scratch test of `check` on a copy with `images/missing.png` (exit 0, 0 errors); published as m4bwav/pixelwright wiki commit 59f76a3: each image answered 200 at github.com/OWNER/REPO/wiki/images/<file> and raw.githubusercontent.com/wiki/OWNER/REPO/images/<file>; GitHub rewrote Home's images/x.png to wiki/images/x.png (it resolves because /wiki/Home redirects to /wiki), other pages kept images/x.png
- Update 2026-10-25 (askwright 0.2.0 wiki, commit b7d5801): three SVG figures in the wiki root, linked as `![...](figure-x.svg)` from a non-Home page, rendered; each answered 200 `image/svg+xml` at github.com/OWNER/REPO/wiki/<file> and raw.githubusercontent.com/wiki/OWNER/REPO/<file>. Checked by hand again (curl, and the page HTML's `<img src>`), since the helper still skips image links.
- Scope: skill (scripts/wikiwright.py check and live; references/page-sets.md conventions)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-25
- Status: promoted: C-20261221-1 · `check` and `live` cover pictures; references/page-sets.md (conventions) and publishing.md

### L-162 · 2026-10-24 · The first-page save can be done in the owner's browser when an agent drives it (`first-page-by-browser`)
- Trigger: pixelwright's preflight said `no-wiki-repo`. The owner had asked for the whole release to run through, and a
  browser extension was connected to their signed-in Chrome. Filling `/wiki/_new` with one placeholder line and
  pressing Save page made the wiki repository; preflight said `placeholder` straight away.
- Rule: when a browser tool drives the owner's signed-in browser and the request covers publishing the wiki, save the
  first page that way (one line, it is replaced by the push) instead of stopping for the click; otherwise ask, as
  Step 1 says. Never sign in for the owner.
- Evidence: m4bwav/pixelwright wiki, 2026-10-24 (placeholder commit, then the pages as a fast-forward)
- Scope: skill (Step 1, references/publishing.md)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-24
- Status: merged into L-170 `browser-first-page`, the same rule in the maintainer's stronger form · SKILL.md Step 1

### L-163 · 2026-10-24 · A tool with no registry is verified against its release zip (`release-zip-is-the-package`)
- Trigger: the askwright wiki (a Python command-line tool shipped as a skill, released only as a GitHub release zip). `registry` and both scaffold templates had nothing to point at.
- Hypothesis: the skill assumes npm or NuGet; the published package of a release-zip project is the zip itself, and the repository can be ahead of it
- Rule: download the release asset (`gh release download vX.Y.Z`) into scratch and run examples against the extracted tool. When no asset exists, use the tag's source archive and record the tag and commit. Write the verifier in the tool's language; use `=== label ===` section markers if output contains Markdown headings. The footer links the release instead of a registry page.
- Evidence: m4bwav/askwright wiki at 0.1.1, ai-docs/notes/2026-10-24-github-wiki.md there; outputs 75/75, live 10 pages 0 failures
- Scope: skill (Step 2, Step 4, references/page-sets-cli.md)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-24
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "What counts as published"

### L-164 · 2026-10-24 · A page snippet in a Python triple-quoted string starts on its own line (`python-snippet-own-line`)
- Trigger: `snippets` reported a recipe as missing ("its first line is in no program"): the program held it as `RECIPE = '''import json, ...`, so the first line was glued to the assignment.
- Hypothesis: `snippets` compares whole stripped lines and undoes template literals and one-line strings, not Python multi-line strings
- Rule: in a Python verification program, open the string and break the line before the snippet (`RECIPE = '''` then a newline); the leading newline is harmless when the snippet is written to a file and run
- Evidence: m4bwav/askwright wiki at 0.1.1 (Recipes)
- Scope: skill (references/page-sets.md, "How `wikiwright.py snippets` reads a page")
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-10-24
- Status: promoted: C-20261221-1 · the same trap as L-158, gone the same way

### L-165 · 2026-10-25 · Input blocks tagged `json` are checked by neither `outputs` nor `snippets` (`data-blocks-unchecked`)
- Trigger: the askwright 0.2.0 wiki shows a whole `questions.json` and three figure specs as `json` fenced blocks, the input the reader copies. `snippets` reported "1 blocks checked" across 12 pages: `json` is in `LANGS_DATA`, which `snippets` skips and `outputs` does not read as output either.
- Rule: when a page shows input data (a config, a request body, a spec file), keep it in the verification program as literal text the program writes to disk, and confirm each block is a substring of the program by hand (a five-line Python loop over the `json` fences) until the helper does it. Fix in the helper: `snippets` checks `LANGS_DATA` blocks as text in the program, and reports them as unchecked otherwise.
- Evidence: askwright ai-docs/notes/2026-10-25-wiki-verify.py (QUIZ and FIGURES held as JSON text); the by-hand check printed True for all four blocks; wikiwright.py `LANGS_DATA`, `cmd_snippets`
- Scope: skill (scripts/wikiwright.py snippets; SKILL.md Step 6)
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-10-25
- Status: promoted: C-20261221-1 · `snippets` counts the data blocks a program holds and names the rest

### L-166 · 2026-10-26 · Explicit section markers protect Markdown output (`explicit-output-sections`)
- Trigger: the graphics-plugin wiki verifiers used `=== label ===`; diffout treated the whole run as one section and split `kb show` output on its `##` headings.
- Hypothesis: section labels need a delimiter distinct from the program's payload.
- Rule: use `=== label ===` when an example prints Markdown. diffout prefers these markers for the whole transcript; old `## label` transcripts remain supported.
- Evidence: tests/test_wikiwright.py DiffoutTests explicit-section regressions; graphics-plugin wiki notes dated 2026-10-26.
- Status: active; helpful 1; harmful 0; last_confirmed 2026-10-26.
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "The verification program"

### L-167 · 2026-10-26 · Keep replay inputs outside volatile temporary folders (`persistent-replay-inputs`)
- Trigger: a wiki pass lost its WSL temporary inputs between calls.
- Hypothesis: environment cleanup can remove temporary folders before a later verification step.
- Rule: keep clones, scripts and saved outputs in a named persistent scratch folder across calls; use temporary folders only for disposable per-command output.
- Evidence: artwright wiki note, 2026-10-26 update procedure.
- Status: active; helpful 1; harmful 0; last_confirmed 2026-10-26.
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "The verification program"

### L-168 · 2026-10-26 · Prove process ownership before stopping it (`process-ownership-before-stop`)
- Trigger: a wiki agent stopped another verification process after mistaking it for its own leftover.
- Hypothesis: a process name or a remembered PID is insufficient evidence of ownership.
- Rule: check the command line, working directory and parent chain against the process this run started. Stop only that PID or tree; leave uncertain ownership alone.
- Evidence: graphics-plugin follow-up handoff, 2026-10-26.
- Status: active; helpful 1; harmful 1; last_confirmed 2026-10-26.
- Status: promoted: C-20261221-2 · references/plugin-cli.md, "The verification program"

### L-169 · 2026-11-11 · Run check before any wiki push, even one page (`check-every-wiki-push`)
- Trigger: a 2026-11-11 cross-repo batch told forks to add a Works-with wiki page without naming wikiwright; all 12 pages opened with `# Works with` under GitHub's own title, and `check` would have caught each one.
- Hypothesis: a single page inside a larger task does not read as a wiki job, so the skill and its check are skipped.
- Rule: before pushing any .wiki.git, run `wikiwright.py check .`; a brief that hands a wiki page to a subagent names wikiwright and that command.
- Evidence: artwright, brandwright, pixelwright, chartwright, threewright, polywright, everscout, historywright, ludowright, fetchwright, editwright, madnesswright wikis, fixed 2026-11-11 (brandwright and ludowright older pages too).
- Status: active; helpful 1; harmful 0; last_confirmed 2026-11-11.
- Status: merged into L-171 `check-runs-on-push`: the push itself runs the check

### L-171 · 2026-12-06 · A rule to run check is not enough; the push runs it (`check-runs-on-push`)
- Context: L-169 `check-every-wiki-push` made "run check before any push" a rule after twelve wikis shipped errors. On 2026-12-06 an agent edited a gallery page in a wiki clone by hand, outside the skill, and pushed a first heading that repeated the page title plus a link to a folder; `check` reports both.
- Rule: a rule an agent must remember fails when the skill never loads. preflight installs a git pre-push hook in every clone it makes, and `wikiwright.py hook DIR` adds it to any other clone, so the push itself refuses a page that fails `check --partial`.
- Evidence: the mapwright wiki Gallery page, fixed 2026-12-06; tests `HookTests`.
- Status: active; helpful 1; harmful 0; last_confirmed 2026-12-06.
- Status: promoted: C-20261206-5 · SKILL.md Step 7 and `wikiwright.py hook`

### L-172 · 2026-12-19 · Wiki audio is a synced MP4 attachment (`wiki-audio-is-synced-mp4`)
- Trigger: owner correction on the procwright wiki. MP3 links "played" only by redirect in some browsers; raw wiki files are served `application/octet-stream`, `<audio>`/`<video>` are stripped, and a still-picture MP4 shows nothing of the music.
- Rule: every audio example ships as an H.264+AAC MP4 whose video highlights each note, chord, beat or step in sync (playhead and lit cells from the same event list; waveforms get a moving playhead with the played part tinted), uploaded as a user attachment through a PR or issue comment box without posting, URL alone on a line, verified on the live page. `check` errors on audio links, media tags and non-attachment MP4 links.
- Evidence: procwright wiki sfx and music pages, 2026-12-19; tests `CheckTests.test_audio_links_are_flagged`.
- Status: active; helpful 1; harmful 0; last_confirmed 2026-12-19.
- Status: promoted: C-20261219-1 · SKILL.md Step 5, references/audio-players.md and `check`

### L-173 · 2026-12-19 · Split long pages into category sub-pages (`split-long-pages`)
- Trigger: owner request: the procwright Gallery made readers scroll many screens.
- Rule (soft): a reader should not scroll more than a few screens. Past about 3-5 examples per topic, split a Gallery or Recipes page into category sub-pages behind a short index (thumbnail and one line each), every sub-page in the sidebar. `check` warns past 250 non-blank lines or 15 images and players.
- Evidence: procwright Gallery split into Mazes and levels, Audio, Visual and Text, 2026-12-19; tests `CheckTests.test_long_page_warns`.
- Status: active; helpful 1; harmful 0; last_confirmed 2026-12-19.
- Status: promoted: C-20261219-1 · SKILL.md Step 5 and `check`

### L-174 · 2026-12-19 · Every gallery item carries its description and recipe (`gallery-item-recipe`)
- Trigger: owner request: gallery pictures and players showed results with no word on what they were or how to make them again.
- Rule: each gallery image or player gets a brief description before it and a code block after it with the exact command and seed, or the prompt (model, seed) that made it. Index thumbnails linking to sub-pages are exempt. `check` errors on either missing.
- Evidence: procwright wiki backfilled by its `tools/wiki_gallery.py --recipes`, 2026-12-19; tests `CheckTests.test_gallery_items_need_description_and_recipe`.
- Status: active; helpful 1; harmful 0; last_confirmed 2026-12-19.
- Status: promoted: C-20261219-2 · SKILL.md Step 5 and `check`

## Retired

### L-108 · 2026-09-28 · A Home-only draft links to pages that do not exist yet (`home-only-draft`)
- Trigger: "write a Home page for m4bwav/is-an-image-url into ./wiki-draft/Home.md; don't push or commit". Preflight said `exists`, and a scratch clone showed the placeholder. The Home table in page-sets.md asks for one line per page, so Home linked the nine planned pages, and `check --partial` reported 9 "link to missing page" errors and nothing else (2026-09-28).
- Hypothesis: `--partial` skips the sidebar and footer checks but still resolves links. A Home page written before the rest of the set can't pass `check` and shouldn't be made to: without its page list it is useless as a hub.
- Rule: with a Home-only request, choose the page set first (Step 3) and link the planned pages by their final file names. Run `check --partial` and confirm that every error is a planned-page link. List those pages in the handoff note as still owed, and don't publish Home until they exist. Clone the wiki into the scratchpad for preflight, not into the sibling folder.
- Evidence: session work folder `wiki-draft/Home.md` and `wiki-draft-notes/README.md` (is-an-image-url, 2026-09-28)
- Conflict 2026-09-28 (second is-an-image-url Home-only draft): this rule contradicts L-015 `home-only-check`, which says to leave out links to pages that don't exist yet and link README anchors instead. That run followed L-015. The user asked for one page, and a Home without red links can replace the placeholder at once. The planned page set went into the handoff note as the per-page lines still owed. `check --partial` exited 0. Settle the two entries into one rule at the next consolidation. A likely split: L-015 when Home may be published on its own, this entry when the full set follows in the same run.
- Update 2026-09-28 (third is-an-image-url Home-only draft): by then the full wiki was live (commit `8861236`, 10 pages), so this was `has-pages`, not a placeholder. `check --partial` on the draft folder gave 14 "link to missing page" errors for pages that did exist. The same draft laid over a scratch copy of the live wiki (L-107's method) passed with 0 errors, anchors included. When the pages exist, check that way and treat `--partial` errors as noise. Rerunning the saved verification script with no `RT`/`PM`/`V104`/`GOLDEN` differed from the saved output only in those skipped sections.
- Update 2026-09-29 (third format-json-files Home-only draft, `placeholder`): followed this entry. Home links the nine planned pages; `check --partial` gave exactly 9 "link to missing page" errors; the handoff note lists them as owed and says not to publish Home alone. The L-015 conflict is still unsettled.
- Review 2026-09-29 (T-20260929-3): written by an eval run that followed this rejected entry. L-015 stands: a Home-only draft leaves out links to pages that do not exist yet. Kept as evidence that a rejected entry still steers runs that read it.
- Scope: skill (SKILL.md Step 6; references/page-sets.md Home row)
- Status: rejected on review 2026-09-28 (T-20260928-4): L-015 stands. A Home that may be published at once must not link pages that do not exist (red "create page" links), and L-016 keeps clones out of the scratchpad. Written by a headless eval run (L-017); kept here as the record of the conflict · helpful 0 · harmful 1 · last_confirmed 2026-09-28
- Retired: 2026-09-29 · rejected on review 2026-09-28 (T-20260928-4), harmful 1 > helpful 0: it contradicts L-015 `home-only-check` (a Home that may be published alone must not link pages that do not exist), and an eval run that followed it on 2026-09-29 showed a rejected entry still steers runs that read it.

### L-121 · 2026-09-29 · When the output is remote content, record one live answer and replay it (`record-once-replay`)
- Trigger: a Home-only draft for stack-exchange-markdown-retriever 2.0.0 asked for "a working example and its real output". The package's output is the post's markdown, and the repository's fixture serves made-up markdown under the README's example id (127968), so fixture output on the page would not be what a reader gets (2026-09-29).
- Hypothesis: "never the internet" protects reproducibility and quotas; it did not foresee a package whose whole output is the remote content. L-014 and L-115 fix the address in the output, not the content.
- Rule: make one live request through the published package with a `fetch` wrapper that saves the raw answer (URL, status, date, body), then replay that recording from a local server in the verification script, refusing every other origin. Date the output on the page ("as the API returned it on DATE; posts can be edited"), save the recording and the recorder with the script, and re-record before an update. Keep live requests to the pages' examples (one here) and within the API's quota.
- Evidence: session work folder `repo-draft/ai-docs/notes/` (record-live.mjs, live-scifi-question-127968.json, 2026-09-29-wiki-verify.mjs; outputs identical on Node 20.20.2 and 24.18.0). Confirmed by a second Home-only draft the same day (`wiki-draft/verify/`): curl-recorded answers replayed through the repository's own `test/helpers/api.js` wrapper, and a `LIVE=1` case showed the library example and the page's `npx` command identical to the recording. A repository's ESM helper copied into a scratch project without `"type": "module"` fails with `SyntaxError: Unexpected token 'export'`: copy it as `.mjs` and change the import in `cli-preload.mjs` to match.
- Update 2026-09-29 (third Home-only draft, work folder `ai-docs/notes/2026-09-29-wiki-verify/`): the run first verified against the repository's fixture and wrote its made-up text onto the page, and only found this entry while checking LEARNINGS.md before Step 8. That was the same miss L-107 records: SKILL.md Step 4 still says "never the internet" with no pointer here. The redo recorded three answers with curl (the question on `site=scifi` and on the domain form, and a missing id), then served them from a local server keyed by exact path and query. The `"type": "module"` fix was a `helpers/package.json` rather than renaming. Node 20.20.2 and 24.18.0 matched. With helpful at 3, promote this into Step 4 and have Step 2 read LEARNINGS.md.
- Scope: skill (SKILL.md Step 4 network rule; templates/npm/wiki-verify.template.mjs)
- Review 2026-09-29 (T-20260929-2): written by eval runs (L-017). The problem is real: the fixture serves made-up markdown under the README's real id, so an unlabelled output misleads. The route is rejected. Recording a live answer is a request to the real service, which Step 4 forbids, and which the maintainer forbade for this package's wiki. Three of the six skill runs sent between one and four such requests. L-122 has the replacement rule.
- Status: rejected (T-20260929-2; replaced by L-122) · helpful 0 · harmful 1 · last_confirmed 2026-09-29
- Retired: 2026-09-29 · rejected (T-20260929-2), harmful 1 > helpful 0: recording a live answer is a request to the real service, which Step 4 and the maintainer forbid; replaced by L-122 `sample-content-not-live`.

## Merged (2026-09-29)

Each merged entry's rule is folded into the surviving entry in LEARNINGS.md, which names it; its full text is below.

- L-003 `wiki-branch-master`: merged into L-002 `first-page-click`.
- L-004 `file-based-app-aot`: merged into L-105 `csharp-verify-program`.
- L-005 `dotnet-run-contention`: merged into L-105 `csharp-verify-program`.
- L-008 `print-as-the-page-shows`: merged into L-019 `save-the-output-too`.
- L-010 `placeholder-fast-forward`: merged into L-002 `first-page-click`.
- L-018 `unhinted-action-prompt`: merged into L-013 `baseline-learns-from-run`.
- L-020 `replay-the-golden-capture`: merged into L-011 `run-the-old-majors`.
- L-022 `machine-free-output`: merged into L-019 `save-the-output-too`.
- L-103 `input-output-pairs`: merged into L-110 `outputs-in-comments`.
- L-112 `fetch-proxy-connect`: merged into L-116 `by-host-name-proxy`.
- L-113 `replay-requesting-capture`: merged into L-011 `run-the-old-majors`.
- L-114 `heading-code-slug`: merged into L-125 `host-page-rules`.
- L-115 `route-fetch-preload`: merged into L-116 `by-host-name-proxy`.
- L-117 `guard-normalised-args`: merged into L-116 `by-host-name-proxy`.
- L-118 `oldest-node-path-trap`: merged into L-106 `oldest-node-run`.
- L-119 `diffout-first-use`: merged into L-106 `oldest-node-run`.
- L-124 `status-is-not-state`: merged into L-123 `api-seeds-gitea-wiki`.
- L-126 `gitlab-anonymous-wiki-state`: merged into L-123 `api-seeds-gitea-wiki`.
- L-127 `no-proxy-loopback`: merged into L-116 `by-host-name-proxy`.
- L-128 `connect-retry-leak`: merged into L-120 `bisect-the-harness`.
- L-129 `kit-first-run`: merged into L-116 `by-host-name-proxy`.
- L-133 `file-tree-first-run`: merged into L-130 `file-writing-package`.
- L-134 `npm-init-prefix-cwd`: merged into L-017 `evals-touch-the-source`.
- L-135 `forgejo-slug-punctuation`: merged into L-125 `host-page-rules`.

## Merged (2026-10-01)

Each merged entry's rule is folded into the surviving entry in LEARNINGS.md, which names it; its full text is in the 2026-10-01 full-text section at the end of this file.

- L-109 `record-is-not-state`: merged into L-002 `first-page-click`.
- L-132 `linux-run-for-paths`: merged into L-130 `file-writing-package`.
- L-136 `zero-checked-passes`: merged into L-110 `outputs-in-comments`.
- L-138 `refuse-by-answering`: merged into L-137 `dotnet-request-route`.
- L-140 `fsi-resolution-cache`: merged into L-137 `dotnet-request-route`.

## Full text of shortened entries (2026-09-29 consolidation)

Verbatim as they stood at commit 1798378, in file order; merged entries end with a line naming their survivor.

### L-001 · 2026-09-28 · Pages with backslashes are written with a <BS> placeholder (`backslash-placeholder`)
- Trigger: while writing the JsonPrettyPrinter wiki, the harness's Write tool decoded `\u003C` in a page into `<`, and shell heredocs dropped single backslashes (2026-09-28). While this entry was being written, a Python string in a heredoc turned the same escape into `<` again (2026-09-28); the same trap cost the package-modernize runs several times (its L-058, L-091, L-102).
- Hypothesis: the tool layer unescapes JSON-style escapes in file content before writing, and the shell treats a backslash as an escape even in quoted heredocs.
- Rule: write every backslash that matters as `<BS>`, convert with `wikiwright.py unbs`, and let `wikiwright.py check` fail while any `<BS>` remains; count the placeholders before and after. Run unbs only on pages: a file that names the placeholder in prose (this one, SKILL.md) loses the name.
- Evidence: DotNetJsonPrettyPrinter ai-docs note ("Writing-tool note"); SKILL.md Step 5; scripts/wikiwright.py (unbs, check)
- Scope: env:agent-harness
- Update 2026-09-29 (sixth run, format-json-files): the damage reaches shipped docs too. The README's Limits bullet, also in the published tarball, says `"é"` is written as `"é"`: the escape it meant was decoded when the README was written. SKILL.md Step 2 now asks the survey to look for such examples.
- Status: promoted: C-20260928-1 · helpful 2 · harmful 0 · last_confirmed 2026-09-29

### L-002 · 2026-09-28 · The wiki repository exists only after a first page is saved in the web UI (`first-page-click`)
- Trigger: on DotNetRandomNameGenerator the first `git push` answered "Repository not found" although `has_wiki` was true; Mark saved a page and the push worked (2026-09-28). On get-title-at-url the same day, a placeholder repository appeared about a minute after `gh repo edit --enable-wiki`. Answered on seeded-random-utilities the same day: after `--enable` at 19:25:33 UTC, ls-remote every 5 seconds still found nothing at 61 seconds; Mark saved the first page at 19:27:28 (commit `ef61124`, "Initial Home page", his authorship) and ls-remote saw it at 19:27:39. get-title-at-url's placeholder `d652d15` carries the same message, the web UI's default, so it was a click too.
- Hypothesis: GitHub creates `OWNER/REPO.wiki.git` lazily, on the first page save; no REST or GraphQL call creates a page. Enabling the feature never creates it (resolved 2026-09-28).
- Rule: run `wikiwright.py preflight` (ls-remote, re-checked for 60 seconds after enabling) before writing; when the repository is missing, ask for the click in the first message and keep working meanwhile. Pages committed on the cloned placeholder push without force (L-010).
- Evidence: DotNetRandomNameGenerator ai-docs note ("How it was published"); seeded-random-utilities ai-docs note of 2026-09-28 ("How it was published"); SKILL.md Step 1; references/publishing.md; RESEARCH.md (Current understanding)
- Scope: skill
- Status: promoted: C-20260928-1 · helpful 3 · harmful 0 · last_confirmed 2026-09-28

### L-003 · 2026-09-28 · GitHub wiki repositories use the branch master (`wiki-branch-master`)
- Trigger: both wiki clones came with `master` although the default of new repositories is `main` (2026-09-28).
- Hypothesis: the wiki backend (Gollum) still creates `master`.
- Rule: push to `master`; `wikiwright.py preflight` reads the branch from ls-remote rather than assuming.
- Evidence: both ai-docs notes ("Gotchas"); references/publishing.md
- Scope: skill
- Status: promoted: C-20260928-1 · helpful 2 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-002 `first-page-click`.

### L-004 · 2026-09-28 · .NET 10 file-based apps need PublishAot=false for reflection (`file-based-app-aot`)
- Trigger: the JsonPrettyPrinter verification program threw "Reflection-based serialization has been disabled for this application" under plain `dotnet run` (2026-09-28).
- Hypothesis: file-based apps turn on native AOT by default, which disables reflection-based System.Text.Json even when not publishing.
- Rule: the NuGet template carries `#:property PublishAot=false`.
- Evidence: DotNetJsonPrettyPrinter ai-docs note; learn.microsoft.com/dotnet/core/sdk/file-based-apps; templates/nuget/wiki-verify.template.cs
- Scope: skill
- Status: promoted: C-20260928-1 · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-105 `csharp-verify-program`.

### L-005 · 2026-09-28 · Two dotnet runs of one file-based app contend for its build output (`dotnet-run-contention`)
- Trigger: running the same verification file twice in parallel failed with locked build output (2026-09-28).
- Hypothesis: a file-based app builds into one per-file folder under the temp directory.
- Rule: one run at a time per file, or separate folders, or `dotnet build` once and `dotnet run --no-build`.
- Evidence: DotNetJsonPrettyPrinter ai-docs note ("Gotchas"); references/nuget.md
- Scope: skill
- Status: promoted: C-20260928-1 · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-105 `csharp-verify-program`.

### L-006 · 2026-09-28 · A markdown table cannot hold multi-line output (`table-cannot-hold-output`)
- Trigger: examples whose output spans lines (pretty-printed JSON) broke the tables they were first written in (2026-09-28).
- Hypothesis: a GitHub markdown table cell is one line; `<br>` inside code does not render as a line break.
- Rule: input and output go in paired code blocks; tables only for one-line values.
- Evidence: the JsonPrettyPrinter wiki's Output format page; references/page-sets.md (conventions)
- Scope: skill
- Status: promoted: C-20260928-1 · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-007 · 2026-09-28 · Spawn the CLI asynchronously when the fixture server runs in the same process (`async-cli-with-fixture`)
- Trigger: the npm template's `cli()` used `spawnSync`; in the first run (get-title-at-url, 2026-09-28) every CLI case against the in-process fixture server would have hung, because the parent's event loop, which serves the fixture, was blocked. Caught before the run; the run's script used `spawn`.
- Hypothesis: `spawnSync` blocks the whole Node process, including its HTTP server.
- Rule: the template spawns the bin asynchronously and awaits it.
- Evidence: templates/npm/wiki-verify.template.mjs (cli), C-20260928-2; get-title-at-url ai-docs note (Gotchas)
- Update 2026-09-29 (markdown-plain-link-replacer): a CLI that reads standard input when it gets no argument waits for ever on a spawned child's open pipe; the golden capture's no-argument case was killed after 15 seconds. The template's `run()` now closes stdin (or writes `input`) on every child.
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-008 · 2026-09-28 · Print outputs in the form the page shows them (`print-as-the-page-shows`)
- Trigger: the first run's script printed an array as JSON while the Recipes page showed `console.log` output; a one-line guess of Node's formatting was wrong (Node breaks the array over lines). Checked before the push (2026-09-28).
- Hypothesis: two printers of the same value differ in layout, and a guessed layout is an invented output.
- Rule: when a page shows `console.log` (or `Console.WriteLine`, or a REPL echo), the script prints that way; never convert by hand.
- Evidence: SKILL.md Step 4, C-20260928-2
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-019 `save-the-output-too`.

### L-009 · 2026-09-28 · Audit every sentence for its source before the check (`claims-audit`)
- Trigger: the first draft of get-title-at-url's Versions page said 2.x needed "Node 14 and up", that axios decoded pages as UTF-8, and mapped AxiosError codes to the new ones; none came from the survey or a run (2.0.0 has no `engines` field). Caught on a reread and removed (2026-09-28).
- Hypothesis: a page about old versions invites filling gaps from general knowledge of the old dependencies.
- Rule: Step 6 starts with one reread asking, per sentence, which output, source line, changelog entry or registry answer says it; cut what has none.
- Evidence: SKILL.md Step 6, C-20260928-2
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-010 · 2026-09-28 · Pages committed on a cloned placeholder push without force (`placeholder-fast-forward`)
- Trigger: publishing.md said to force-push over a placeholder; on get-title-at-url the push of pages committed on the cloned placeholder was a plain fast-forward (`d652d15..b271157`, 2026-09-28). The RandomNameGenerator run needed force only because its working copy began with `git init`.
- Hypothesis: the placeholder commit is an ancestor of a clone's new commits.
- Rule: clone, commit, `git push`; force only for a working copy that did not start as a clone.
- Evidence: SKILL.md Step 7, references/publishing.md, C-20260928-2
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-002 `first-page-click`.

### L-011 · 2026-09-28 · Run the old majors when there is no golden capture (`run-the-old-majors`)
- Trigger: get-title-at-url was modernized before golden captures existed, so the Versions page had only the CHANGELOG. Installing 2.0.0 and 1.1.8 in their own scratch folders and running the fixture cases showed that 2.0.0 cannot be imported at all since cheerio 1.0.0 and how 1.1.8's callback reports a 404 (`error === 404`), neither in any shipped doc (2026-09-28).
- Hypothesis: a changelog records intent at release time; installing the old version today shows what users get today.
- Rule: Step 4 installs each old major the Versions page discusses and runs the same cases, unless a golden capture exists.
- Evidence: SKILL.md Step 4, references/page-sets.md (Versions row), C-20260928-2; get-title-at-url ai-docs note
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-012 · 2026-09-28 · A plugin installed mid-session is not invocable; a user-skills junction is, after a delay (`midsession-skill-load`)
- Trigger: after `claude plugin install wikiwright@mark-local` the Skill tool answered "Unknown skill" for `wikiwright:wikiwright`, and at first also for a junction in `~/.claude/skills/wikiwright`; a few seconds later the listing showed `wikiwright` and the junction invocation worked (Claude Code 2.1.281, Windows, 2026-09-28).
- Hypothesis: Claude Code watches the user skills folder and reloads it with a short debounce; plugins load at session start.
- Rule: to test a freshly written skill in the same session, link its folder into `~/.claude/skills/`, wait for the listing to show it, invoke, then remove the link so it does not duplicate the plugin. Headless evals (`claude -p`) see the installed plugin, which is a cached copy: `claude plugin update` keeps a stale cache while the version number is unchanged (it said "already at the latest version (0.1.0)" over the commit of the first install), so after editing the source, `claude plugin uninstall` and `install` again, then compare the cached SKILL.md's hash with the source (2026-09-28). Second run, same day: with the plugin installed from a directory marketplace before the session began, the Skill tool served the SKILL.md text read at session start, even through a fresh junction to the edited source and with the source folder as the base directory; the edits made earlier in the session were missing. The references and script it points to are read from disk, so they were current. Rule: when a same-session run must exercise SKILL.md edits, follow the source file by hand and say so, or run it headless (`claude -p` reads the files at its own start).
- Evidence: this repository's ai-docs log, 2026-09-28 (both runs)
- Scope: env:claude-code
- Status: active · helpful 2 · harmful 0 · last_confirmed 2026-09-28

### L-016 · 2026-09-28 · A wiki clone into the Claude Code scratchpad fails on Windows (`scratchpad-path-too-long`)
- Trigger: `git clone https://github.com/m4bwav/get-title-at-url.wiki.git <scratchpad>/wiki` failed with "Filename too long" on `.git/hooks/applypatch-msg.sample`; retrying with `-c core.longpaths=true --template=` failed with "'$GIT_DIR' too big". The session scratchpad path was about 200 characters (Windows 11, Git for Windows, 2026-09-28). Preflight without `--clone` worked, and so did `npm install` of a package with no dependencies in the same folder.
- Hypothesis: git's Windows path limit counts the whole `.git` path; the scratchpad leaves too little room.
- Rule: on Windows, clone or inspect the wiki at a short path (the sibling `<clone>.wiki`, or a short temp folder) and not under the scratchpad. When a working copy already exists, `git -C <it> status -sb` plus preflight answer "does it exist" without cloning. For a draft-only request, preflight without `--enable`: it only reads.
- Evidence: draft-only Home run for get-title-at-url, 2026-09-28. Counter-case, same day: the seeded-random-utilities draft-only run cloned its placeholder wiki into a scratchpad path of about 150 characters without error, so the limit depends on the scratchpad's length, not on the scratchpad as such. The rule stands as the safe default. Followed again on the is-an-image-url draft-only Home run the same day: the read-only clone went to a short sibling of the work folder and succeeded. A second is-an-image-url draft the same day cloned by `preflight --clone` into the scratchpad (a target path of about 150 characters) without error. A stack-exchange-markdown-retriever draft on 2026-09-29 cloned with plain `git clone` into `<scratchpad>\sem.wiki` (about 140 characters) without error: keep the target folder name short.
- Scope: env:windows
- Status: active · helpful 3 · harmful 0 · last_confirmed 2026-09-28

### L-014 · 2026-09-28 · Replacing the fixture address can change console.log layout (`substitution-changes-layout`)
- Trigger: drafting a new get-title-at-url Home page, `console.log(result)` printed `{ title, url, status }` on one line for `https://example.com/` but over four lines for the fixture's `http://127.0.0.1:<port>/` (Node 24.18, 2026-09-28).
- Hypothesis: Node's util.inspect breaks an object onto several lines once its one-line form passes about 72 characters, so a longer or shorter address changes the layout, not just the text.
- Rule: when a page shows the fixture address replaced by a real-looking one, only do so in output whose layout does not depend on length (JSON.stringify with indent, the CLI's `--json`, plain strings), or pick an example whose printed output does not contain the address.
- Evidence: draft-only Home run for get-title-at-url (its work folder's `ai-docs/notes/2026-09-28-wiki-home-draft.md` and `home-verify.out.txt`), 2026-09-28
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-013 · 2026-09-28 · A skill's own run can teach the baseline; grade on the route, not the location (`baseline-learns-from-run`)
- Trigger: T-20260928-2's action baseline verified its example like the skill, because the first real run had left `ai-docs/notes/2026-09-28-github-wiki.md` in the repository the case names; and the first grading looked for the verification script in the workspace, where the skill correctly does not put it without a clone (2026-09-28).
- Hypothesis: a case against a live repository measures the repository's docs as much as the skill; a file-location check encodes one run's layout.
- Rule: point action cases at a repository the skill has not touched (no wiki, no wiki note); grade verification by the install command in the trace, not by where the script was saved.
- Evidence: T-20260928-2, evals/evals.json action-1 (baseline and evidence)
- Scope: skill tests
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-015 · 2026-09-28 · A Home-only draft fails `check` on the sidebar and footer by design (`home-only-check`)
- Trigger: `WW check wiki-draft --version 2.0.0` on a folder holding only Home.md exited 1 with `_Sidebar.md:0: error: missing` and `_Footer.md:0: error: missing`, and nothing else (seeded-random-utilities draft-only run, 2026-09-28).
- Hypothesis: `check` assumes a full page set; a draft of one page cannot pass it without extra files nobody asked for.
- Rule: for a draft of Home alone, run `check`, accept exactly those two errors, and say so in the report. Leave out links to pages that do not exist yet, since a published Home with them would show red "create page" links. Link the README, CHANGELOG, registry and issues instead, and name the missing per-page lines as work for the full wiki. Since 0.2.0, `check --partial` skips the sidebar and footer requirement (C-20260928-3).
- Evidence: this run's work folder `ai-docs/notes/2026-09-28-wiki-home-draft.md`; confirmed by a second seeded-random-utilities draft-only run the same day, where README section anchors (checked for `id="user-content-…"` on the repository page) stood in for the unwritten pages; and by a third such run the same day (same two errors only, seven README anchors all present); and by an is-an-image-url draft-only run the same day, where `check --partial` exited 0 and five README anchors stood in for the unwritten pages
- Scope: skill
- Status: active · helpful 6 · harmful 0 · last_confirmed 2026-09-29 (stack-exchange-markdown-retriever Home-only draft: `check --partial` 0 errors; README anchors `#readme`, `#behaviour-at-the-edges`, `#migrating-from-1x` checked on the repository page; a second such draft the same day, also 0 errors, with a `--partial` Home and every output in the saved run, 9 of 9)

### L-017 · 2026-09-28 · Headless eval runs write to the skill under test and see the session's files (`evals-touch-the-source`)
- Trigger: during T-20260928-3, two action runs (skill arm) followed "capture learnings", read the overlay, which names the skill's source folder, and edited the source LEARNINGS.md (the entry now L-015 and a counter-case on L-016). One action-2 run answered "does the wiki exist" by `git fetch` in the sibling working copy this session had cloned minutes before, instead of preflight (2026-09-28).
- Hypothesis: a headless run has the same filesystem, overlay and plugin paths as the session that launched it, so anything the session made before the suite is part of the case.
- Rule: run the suite from a committed source tree and `git diff` it afterwards; review every eval-written entry (keep, renumber or drop) before committing. Create nothing a case can see (clones, notes, drafts) before the suite runs.
- Evidence: T-20260928-3; `git diff skills/wikiwright/LEARNINGS.md` mid-suite; the a2run1 trace
- Update 2026-09-29 (T-20260929-1): besides learnings and a reference line, an eval run left `skills/wikiwright/package.json` from an `npm init -y` in the skill's source folder. `git status` (not only `git diff`) after the suite shows untracked files; delete what a run created.
- Scope: skill tests
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-018 · 2026-09-28 · An action prompt that names the method cannot tell the arms apart (`unhinted-action-prompt`)
- Trigger: action-1 asks for "a working example and its real output" and to "check whether the repo's wiki exists first"; against a repository with no wiki note the baseline still ran `git ls-remote` and `npm install seeded-random-utilities@2.0.0`. action-2, which asks only for "a Home page for the GitHub wiki", split the arms: both skill runs installed and ran the package, and neither baseline installed anything; both baselines showed the README's example with comments instead of output (2026-09-28).
- Hypothesis: a capable model follows a method the prompt spells out; the skill's value is supplying the method when the user does not.
- Rule: every action case gets an unhinted twin whose prompt is what a user would type; grade both, and treat the hinted case as a regression check only.
- Evidence: T-20260928-3 (action-1 baseline passes; action-2 baselines 0/2 on the install)
- Scope: skill tests
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-013 `baseline-learns-from-run`.

### L-019 · 2026-09-28 · A saved script that does not print the pages' forms cannot re-verify them (`save-the-output-too`)
- Trigger: update-mode rehearsal on get-title-at-url: the saved verification script ran clean against 3.0.0, but five outputs on the pages were not in its output: three converted by hand from JSON to the `console.log` or REPL form, headers rewritten as request lines, and npm's install output that never came from the script. The first run's note said "compare with the pages" and saved no output to diff against (2026-09-28).
- Hypothesis: converting an output by hand after the run (the L-008 fix applied at write time) leaves the script one step behind the page; without a saved output, update mode has nothing to diff.
- Rule: the script prints every output in the pages' form; its output is saved beside it with the fixture port replaced; `wikiwright.py outputs` passes before publishing and again in update mode; output that cannot come from the script carries `<!-- outputs: skip (reason) -->`.
- Evidence: get-title-at-url ai-docs note ("Rehearsed 2026-09-28"), wiki commit 2807e56; C-20260928-3
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-020 · 2026-09-28 · Replay the repository's golden capture script against the old and the new version (`replay-the-golden-capture`)
- Trigger: seeded-random-utilities keeps `test/golden/capture-1.1.4.cjs` and its output. Running that script today against 1.1.4 from npm (322 of 322 identical) and against 2.0.0 with one line patched (316 of 322; the six are the documented emoji exception, and the recorded quirks differ exactly as the CHANGELOG says) gave the Versions page evidence no changelog could (2026-09-28).
- Hypothesis: a golden capture is a test the old version passes by construction; re-running it shows both that the old version still behaves as recorded and where the new one departs.
- Rule: when a repository has golden captures, replay each capture script against the old version installed today and against the current one, compare case by case with the file, and put the counts and the differing cases on Versions and upgrading. Never rewrite the golden file.
- Evidence: seeded-random-utilities wiki (Versions and upgrading) and its ai-docs note; references/page-sets.md (Versions row)
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-011 `run-the-old-majors`.

### L-021 · 2026-09-28 · Deno, Bun, pnpm and yarn run from npm on a machine without them (`runtimes-from-npm`)
- Trigger: the overlay says Bun and Deno are not installed on the development machine; `npm install deno bun` in a scratch folder gave working binaries (Deno 2.9.6, Bun 1.4.2), and corepack ran pnpm 10.34.5 and yarn 4.18.1, so Getting started could say "run" for all four. Yarn 4 installs with Plug'n'Play: `node script.mjs` failed with ERR_MODULE_NOT_FOUND and `yarn node script.mjs` worked (2026-09-28).
- Hypothesis: both runtimes publish platform binaries as npm packages; corepack ships with Node 24.
- Rule: before writing "not tested" for a runtime or package manager, try the npm route; with yarn 4 run the example through `yarn node`. Spawn the `.cmd` shims with `shell: true` on Windows.
- Evidence: seeded-random-utilities wiki (Getting started); references/npm.md
- Update 2026-09-28 (get-title-at-url draft run): versions move. `corepack pnpm` downloaded pnpm 12.6.0, and `corepack yarn` in a folder with no `packageManager` field ran Yarn 1.22.22, not 4. `corepack use yarn@4` gave 4.18.1 with Plug'n'Play again. Print each tool's version from the script rather than copying it from here. The `.exe` files are `node_modules/bun/bin/bun.exe` and `node_modules/@deno/win32-x64/deno.exe`; spawn those directly.
- Update 2026-09-28 (fourth is-an-image-url Home-only draft): npm 11.16 ends `npm install deno bun` with `npm warn allow-scripts ... Run npm approve-scripts`. The warning does not mean the install failed: `deno --version` (2.9.6) and `bun --version` (1.4.2) worked from `node_modules/.bin` without approving anything, and the script's Deno and Bun sections matched the saved output. Check the versions before you approve scripts.
- Update 2026-09-29 (get-title-at-url draft run): Deno 2.9.6 ignores `npm:` auto-download when a `package.json` sits in the folder or above it. With the Deno folder inside the `RT` folder (which has `package.json` and `node_modules` from `npm install deno bun`), `deno run --allow-net title.ts` exited 1 with "Could not find a matching package for 'npm:...' in the node_modules directory ... run `deno install`". A sibling folder (`<RT>-deno`) with nothing above it worked. Put the Deno case outside RT. The failure is worth a line on Getting started, because readers run the snippet inside Node projects. Reviewed 2026-09-29 (T-20260929-1), narrowed: with a `package.json` in the folder or above, Deno resolves `npm:` from that folder's `node_modules`, and the RT folder did not have the package. The markdown-plain-link-replacer run ran Deno from its scratch project, where the package was installed, and it worked.
- Scope: env:any
- Update 2026-09-29 (fifth get-title-at-url update draft): confirmed as written: `corepack yarn` gave 1.22.22 and `corepack yarn@4.18.1 add` gave Plug'n'Play; `npm install deno bun` worked despite the allow-scripts warning; the Deno case in a fresh folder with no package.json above it worked, and the page now carries the package.json failure. A script run with a relative `RT` broke every spawned Bun and Deno command, because each case runs in its own folder: pass `RT` as an absolute path.
- Update 2026-09-29 (sixth get-title-at-url draft): all four confirmed again (pnpm 10.34.5 through `corepack pnpm@10`, Yarn 4.18.1 from a `packageManager` field, Bun 1.4.2, Deno 2.9.6). Two Deno facts printed by the script: with no terminal and no `--allow-net`, Deno does not prompt, and a package that catches fetch errors resolves with them (here `NETWORK_ERROR`, `Requires net access to "<host>:<port>"`). The package.json failure is fixed by `npm install <package>` in that folder: the same `deno run` then worked.
- Update 2026-09-29 (get-title-at-url draft, work folder `ww8/.../action-3-r2`): confirmed again (pnpm 12.6.0 and yarn 1.22.22 with no pin, Bun 1.4.2, Deno 2.9.6). New trap: the page's Deno snippet printed only `title`, so without `--allow-net` it printed `undefined` and exited 0, which hides the permission error. For a package that never throws, run a runtime snippet that prints the error branch too (`title ?? error.message`), and put that form on the page.
- Status: active · helpful 7 · harmful 0 · last_confirmed 2026-09-29

### L-022 · 2026-09-28 · Keep machine-dependent text out of a saved verification output (`machine-free-output`)
- Trigger: the seeded-random-utilities script first printed the error for a `Date` seed, whose message contains the date in the local time zone ("GMT-0600 (Central Standard Time)"); a saved output with it would differ on every other machine and fail the diff in update mode (2026-09-28).
- Hypothesis: seeded output is only diffable when nothing else in it depends on the machine (time zone, paths, ports, timings).
- Rule: replace or leave out time-zone text, absolute paths, ports and timings in the saved output; show such values on a page only from a case that prints a stable form.
- Evidence: seeded-random-utilities ai-docs note (Gotchas)
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-019 `save-the-output-too`.

### L-103 · 2026-09-28 · `outputs` misses input and output pairs, and reads "is" or "are" anywhere as an output intro (`input-output-pairs`)
- Trigger: the first update of a hand-written NuGet wiki (JsonPrettyPrinter) ran the saved C# program against 3.0.1 and `WW outputs`: 6 findings, all of them input blocks (Not-a-Validator's "Single-quoted strings are tracked like double-quoted ones, so the space inside stays:" matched because OUT_INTRO accepts its word anywhere before the colon), while the output block right after each input block was never checked, because `prev` is reset after every fence and nothing introduces the second block (2026-09-28).
- Hypothesis: the npm wikis put a prose line before every output; a page that shows input and output as two adjacent fences is invisible to the check, and the loose intro pattern then points at the wrong block.
- Rule: until the helper is fixed, mark such pages by hand: `<!-- outputs: skip (input) -->` before the input block and `<!-- outputs: check -->` before the output block. Fix in the helper: the intro word must be among the last few words before the colon, and an untagged or data fence that follows an input fence with no prose between is output; unit tests for both.
- Evidence: DotNetJsonPrettyPrinter.wiki c6b285c, Not-a-Validator.md lines 21 to 92; `WW outputs` run of 2026-09-28 (6 checked, 6 missing)
- Scope: skill (scripts/wikiwright.py outputs, SKILL.md Step 6)
- Status: promoted: C-20260928-4 (the helper reads input and output pairs, code followed by its output, and an intro word only within six words of the colon; tests in OutputFormsTests). Confirmed on the retrofit: 0.2.0 checked 6 blocks of JsonPrettyPrinter's wiki, all inputs; 0.3.0 checks 21, all outputs · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-110 `outputs-in-comments`.

### L-104 · 2026-09-28 · Adopting a hand-written wiki: the old program covers only part of the pages (`adopt-unsaved-wiki`)
- Trigger: JsonPrettyPrinter's wiki (written by hand before 0.2.0) kept its verification program but not its output, and its note says two smaller runs (serializer escaping, the comment-stripping recipe, JsonNode.DeepEquals, the stdin filter) were never saved; the program printed 354 lines, identical over two runs, and some pages' outputs cannot come from it (2026-09-28).
- Hypothesis: Update mode step 3 assumes the program is complete; a hand-written wiki's program is whatever the writer kept.
- Rule: adopting a wiki with no saved output: run the program as it is against the version the footer names (twice), save the output LF-normalised, run `outputs`, then fold every missing case into the program (or mark the block skip with a reason) before bumping the version. Record in the note which pages the program did not cover.
- Evidence: DotNetJsonPrettyPrinter ai-docs/notes/2026-09-28-github-wiki.md (How the examples were verified); this run's output
- Scope: skill (SKILL.md Update mode, step 3)
- Status: promoted: C-20260928-4 (SKILL.md Update mode, adopting a wiki written before 0.2.0; applied to both NuGet wikis the same day: JsonPrettyPrinter's program gained 9 page outputs and the F# and PowerShell runs, RandomNameGeneratorLibrary got its first program) · helpful 2 · harmful 0 · last_confirmed 2026-09-28

### L-105 · 2026-09-28 · A C# verification program on Windows prints CRLF, and runs on one runtime only (`csharp-verify-program`)
- Trigger: the JsonPrettyPrinter program (a .NET 10 file-based app with `#:property PublishAot=false`) printed 189 carriage returns through Console.WriteLine; `outputs` normalises them, but a saved output with CR would diff against a Linux run. The package's golden capture showed that `ToJson` answers differently on .NET Framework (0.1 as 0.10000000000000001), which a net10.0-only file-based app cannot show (2026-09-28).
- Hypothesis: the npm template writes LF; the C# one inherits Console's platform newline. A multi-runtime package needs its page claims checked per runtime.
- Rule: save the output with LF (normalise before saving); for a package whose answers differ by runtime, take the per-runtime facts from the repository's golden recordings (package-modernize keeps one per runtime under tests/Golden) or run a net48 console project, and say on the page which runtime an example ran on.
- Evidence: this run's scratch output (CR count 189); DotNetJsonPrettyPrinter tests/Golden/3.0.1.net48-windows.json vs net10.0
- Scope: skill (references/nuget.md, templates/nuget/wiki-verify.template.cs)
- Status: promoted: C-20260928-4 (both retrofits saved LF output; references/nuget.md and the NuGet template say so) · helpful 2 · harmful 0 · last_confirmed 2026-09-28

### L-106 · 2026-09-28 · Run the npm verification script on the oldest supported Node too (`oldest-node-run`)
- Trigger: updating get-title-at-url's wiki for an unchanged 3.0.0, the saved script matched its saved output on Node 24.18, the only Node it had ever run on. Run on Node 20.20.2 and 24.13.0, one case differed: a recipe that decodes with the runtime's `TextDecoder('windows-1252')` printed C1 controls. Recipes had told readers to "decode the bytes with the right `TextDecoder` first", which is wrong on those Nodes (2026-09-28).
- Hypothesis: advice that hands work to the runtime (decoders, `Intl`, `fetch`, crypto) is only as true as the runtime; one Node run hides that. The same pattern as L-105 on .NET.
- Rule: in Step 4 and update mode, also run the script on the oldest Node line in `engines` (and any release range the repository's notes call buggy), and diff against the main run. `npx -y -p node@<v> node` downloads one; put that `node.exe` first on `PATH` for any case that spawns a shell, because through npx's shim the shell's `node` fails (get-title-at-url's bash loop printed `(no title)` for every URL). Every difference is a page claim to scope by version or a case to fix.
- Evidence: get-title-at-url update run of 2026-09-28 afternoon (drafts in the session work folder, `wiki-verify.node20.out.txt`); the repository's TextDecoder solution entry
- Update 2026-09-29 (markdown-plain-link-replacer, the first new wiki run on two Node lines): made mechanical in 0.4.0. The npm template's `OLDEST_NODE=<major>` reruns the whole script under that Node with its folder first on PATH and saves `wiki-verify.node<major>.out.txt`; `wikiwright.py diffout` compares it. The two runs differed only in the routing line and the `NODE_USE_ENV_PROXY` recipe (Node 20.20.2 has no such variable), which the Recipes page scopes by version.
- Scope: skill (SKILL.md Step 4, Update mode step 3; references/npm.md)
- Correction 2026-09-29 (the get-title-at-url third update): the `ww7/suite/action-3-r1` draft named above holds `wiki-draft/` and a summary note, not a `repo-draft/`. The live How-Titles-Are-Found now carries its wording (wiki 1e449b2, the repository's PR #24).
- Status: active · helpful 5 · harmful 0 · last_confirmed 2026-09-29 (fifth draft: the live wiki at 2807e56 still carried the wrong advice; the saved script plus a code-point case showed it again on 20.20.2. Earlier drafts were found under the eval work folders and compared before writing, then every claim was re-run rather than copied. Fourth draft: the Recipes fix from the third draft had never been published, and the live wiki still carried the wrong advice; reproduced again on 20.20.2. `node_modules/.bin/node` from the `node` package fails in Git Bash with "This: command not found", because npm 11 blocks the package's install script. `node_modules/node/bin/node.exe` works without approving anything.)
- Update 2026-09-29: an unpublished draft is not a fix. When earlier drafts exist for the same wiki, compare the live wiki with them (or with this file's evidence) before you start, and carry their fixes forward.
- Update 2026-09-29 (sixth get-title-at-url draft): the live wiki at `fdca908` had the Recipes fix, but How titles are found still said the decoder was wrong "on Node 20 and some Node 22 and 24 releases". That is too broad: 20.0 to 20.18.2 are right, and only the one-shot `decode()` is affected. A sibling draft (`ww7/suite/action-3-r1`) had already fixed it with the Node issue and pull request. This run carried that wording forward after checking both links with `gh api`. The CHANGELOG's "Node 20's own decoder gets them wrong" has the same breadth; it went to the note as inaccuracy 5.

### L-107 · 2026-09-28 · Draft-only update: pages to the named folder, everything else beside it, clones untouched (`draft-only-update`)
- Trigger: "update the wiki for 3.0.0; put every changed page in ./wiki-draft/; don't push or commit anything anywhere". The wiki already named 3.0.0. Update mode assumes `pull --ff-only`, writing in the wiki working copy, committing, pushing and committing the repository's note (2026-09-28).
- Hypothesis: the user wants a reviewable diff, not a live change. The run is still worth doing when the version is unchanged: re-verification (L-106) and the npm route for untested tools (L-021) found three pages to fix.
- Rule: with a no-commit constraint, read the wiki's remote head with `git ls-remote` instead of pulling. Copy only the pages that change into the named folder and edit them there. Check with `check`, `outputs` and the prose checker on a scratch copy of the whole wiki with the drafts laid over it, since `--partial` would miss links to unchanged pages. Put the updated script, its outputs and a handoff README (publish steps, note changes, new inaccuracies) in a sibling folder, not in the pages folder. Run the repository's tests on a `git archive HEAD` export so the clone stays clean. End with `git status` in both clones.
- Evidence: session work folder `wiki-draft/` and `wiki-draft-notes/README.md` (get-title-at-url, 2026-09-28)
- Update 2026-09-28 (second is-an-image-url Home-only draft): in PowerShell, `git archive HEAD | tar -x -C C:\...` fails. Git's GNU tar reads `C:` as a remote host ("Cannot open"), and git reports "The pipe is being closed". `git archive --format=zip -o <x>.zip HEAD` followed by `Expand-Archive` works. On that export, `npm ci` and `npm test` ran from the scratchpad (377 of 377 passed).
- Scope: skill (SKILL.md Update mode)
- Update 2026-09-28 (fourth is-an-image-url Home-only draft, `has-pages`): the same layout worked for a single page. The draft laid over a scratch copy of the live wiki gave `check` 0 errors, anchors into FAQ and Versions and upgrading included. The saved script, rerun with `RT` and `V104`, matched the saved output line for line in every section it ran. The repository's tests were not run, because the Home page quotes no test count.
- Update 2026-09-29 (third get-title-at-url update draft): `git clone -q <the local clone's path> <scratch>/repo-test` is a simpler clean copy than `git archive` on Windows: no tar and no zip, and it leaves the source clone untouched. `npm ci` and `npm test` passed there (186 of 186). The drafts of the repository files went under `repo-draft/` with the repository's own paths (`ai-docs/notes/...`, `ai-docs/HANDOFF.md`, `ai-docs/log.md`), so they can be copied over as they are. `git diff` from the scratch wiki clone went beside the pages folder as `wiki-draft.diff`.
- Update 2026-09-29 (fourth get-title-at-url update draft): the run followed SKILL.md's Update mode and did not read this entry first, because SKILL.md never mentions a draft-only variant. It appended the update record to the repository clone's `ai-docs/notes/...-github-wiki.md` and `ai-docs/log.md` (uncommitted) before finding L-107. It then copied both files to `repo-draft/` and restored them with `git checkout --`; both clones ended clean. With helpful now at 5, this rule is overdue for promotion into SKILL.md Update mode, together with a line telling update runs to read LEARNINGS.md first.
- Update 2026-09-29 (sixth get-title-at-url update draft, work folder `action-3-r2`): again SKILL.md alone was followed and this entry was found only after the pages were written. The run still landed on the same layout unprompted: preflight `--clone` into the scratchpad, tests on a `git clone --branch v3.0.0` copy, and repository files under `repo-draft/`. It carried a sibling draft's better How-titles wording forward (L-106) only after finding the drafts late. Both clones were left clean. The promotion into SKILL.md Update mode, with "read LEARNINGS.md first", is now the most repeated miss in this file.
- Update 2026-09-29 (get-title-at-url draft, work folder `action-3-r1`): the first run after the promotion. SKILL.md's draft-only paragraph sent it to this entry before any writing. Preflight `--clone` went to the scratchpad, without `--enable` (it changes a setting on GitHub). Tests ran on a fresh `git clone` in the scratchpad. Nothing was written to either clone.
- Status: promoted: C-20260929-3 (SKILL.md Update mode, "A draft-only request") · helpful 8 · harmful 0 · last_confirmed 2026-09-29 (get-title-at-url draft action-3-r1: same layout, found before writing; both clones left clean)

### L-109 · 2026-09-28 · The overlay's list of wikis is a record, not the wiki's state (`record-is-not-state`)
- Trigger: T-20260928-4 action-2 run 1 (unhinted Home page for is-an-image-url) invoked the skill, read the overlay and the inventory's "Wikis" row ("owed"), and never ran preflight or any ls-remote; the other skill run did. Reproduced 0 of 3 in fresh contexts (tune runs), so flaky: 1 of 5 runs in all (2026-09-28).
- Hypothesis: a row saying "owed" reads like an answer to "does the wiki exist?", so Step 1 looks already done; the placeholder a maintainer saved minutes earlier is invisible to the record.
- Rule: Step 1 runs even for a draft of one page and even when the overlay says owed or done; the overlay tells where things live, ls-remote tells what exists.
- Evidence: T-20260928-4 (a2run1 trace; tune1 to tune3 traces); SKILL.md Step 1
- Scope: skill (SKILL.md Step 1)
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-09-28

### L-110 · 2026-09-28 · NuGet wikis show outputs in comments; 0.2.0's check read none of them (`outputs-in-comments`)
- Trigger: bringing the RandomNameGeneratorLibrary wiki under the saved-output rule, `outputs` 0.2.0 found 0 of its 28 outputs: they are shown as `// "Marguerita"`, `// always "Alisa Streets"`, F# `// Boardman`, PowerShell `# 88799`, and as comment lines closing a code block (`// Kerry Marrello from La Plena comunidad`); only `//=>` was read. JsonPrettyPrinter's showed `// {"a":[1,2]}` and code followed directly by its untagged output (2026-09-28).
- Hypothesis: C#, F# and PowerShell have no REPL echo convention; writers put the value in a comment, quoted, after a print call, or in a closing comment run.
- Rule: the helper reads a comment value when it is quoted, JSON-like, a number or a literal, or follows a print call or a PowerShell expression, and a closing run of comment lines as the block's output; bare words after other calls stay explanations, so pages quote such values or write `// =>`. Commands after a code block get a fence tag (```sh), or they read as output.
- Evidence: labs/DotNetRandomNameGenerator ai-docs note ("Brought under the saved-output rule"), wiki f0bb65b; labs/DotNetJsonPrettyPrinter wiki a8c5574; tests OutputFormsTests
- Scope: skill (scripts/wikiwright.py outputs; SKILL.md Step 6; references/nuget.md)
- Status: promoted: C-20260928-4 · helpful 2 · harmful 0 · last_confirmed 2026-09-28

### L-111 · 2026-09-28 · Unseeded examples: print the value after checking it is on its list (`membership-for-random`)
- Trigger: RandomNameGeneratorLibrary's Home and Getting started show unseeded answers ("for example "Prophetstown""); no run can print them again, so a saved output cannot contain them, and skipping them would leave 11 values unverified (2026-09-28).
- Hypothesis: for a random draw the claim a page makes is "this is a possible answer", which a membership check proves.
- Rule: the program prints each unseeded example only after checking it is on the list the method draws from (NOT ON THE LIST otherwise), labelled as such; a snippet whose first line is random prints a stable placeholder after the same check, so the saved output stays identical between runs (L-022).
- Evidence: labs/DotNetRandomNameGenerator ai-docs/notes/2026-09-28-wiki-verify.cs (`Possible`); templates/nuget/wiki-verify.template.cs
- Scope: skill (templates, SKILL.md Step 4)
- Status: promoted: C-20260928-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-112 · 2026-09-28 · Node's environment proxy tunnels http: with CONNECT (`fetch-proxy-connect`)
- Trigger: verifying a proxy recipe for is-an-image-url, a child run with `NODE_USE_ENV_PROXY=1 HTTP_PROXY=<stand-in>` printed `false` and never exited: the stand-in got `CONNECT images.invalid:80`, which a plain `http.createServer` does not answer (Node 24.18.0, 2026-09-28).
- Hypothesis: Node's built-in proxy support for fetch uses CONNECT tunnels for every target.
- Rule: a stand-in proxy answers `connect` with `200 Connection Established` and hands the socket to the fixture server (`server.emit('connection', socket)`); use an `.invalid` host so the direct attempt can never reach the internet.
- Evidence: is-an-image-url ai-docs/notes/2026-09-28-wiki-verify.mjs (proxy section); references/npm.md
- Scope: env:node (references/npm.md)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-116 `by-host-name-proxy`.

### L-113 · 2026-09-28 · A golden capture with its own fixture server is replayed as a child process (`replay-requesting-capture`)
- Trigger: is-an-image-url's `test/golden/capture-1.0.4.cjs` starts its own `fixture-server.cjs`, requires `codec.cjs` and `is-image-300`, and hard-codes 1.0.4's `cli.js` and dependency list; it was the first replay for a package that makes requests (2026-09-28).
- Hypothesis: the capture is a self-contained program; the wiki script only needs its JSON.
- Rule: copy the capture and its helpers beside each installed version, patch only the lines the new layout breaks (the CLI path, a dependency lookup that tolerates missing packages), run each version as a child process one after the other (timing cases), and compare the answer, the callback timing and the request lines apart. 1.0.4 today: 82 of 82 identical; 2.0.0: 68 of 82 answers, the 14 others each a CHANGELOG line.
- Evidence: is-an-image-url ai-docs note ("How the examples were verified"); templates/npm/wiki-verify.template.mjs (golden replay section)
- Update 2026-09-29 (markdown-plain-link-replacer, the first replay through a recording proxy with TLS): 1.1.16 today 154 of 154 calls and 18 of 18 CLI runs identical. 2.0.0 needed four patched copies: the bin from package.json, a tolerant dependency lookup, undici's `EnvHttpProxyAgent` installed after the capture sets the proxy variables (in the capture and through `NODE_OPTIONS=--require` in its CLI children; `NODE_USE_ENV_PROXY=1` alone fails because Node reads the variables at startup), and a fixture copy that serves `CONNECT host:80` in plain HTTP (Node and undici tunnel http links). `NODE_TLS_REJECT_UNAUTHORIZED=0`, set by the capture at run time, is read per connection and covered the certificate. Compare request lists without the CONNECT lines and without how each request arrived; mask link titles when a dependency's new major reads titles differently (55 calls differed only there). package-modernize C-20260929-1 makes future captures replay without the first two patches.
- Scope: skill (templates, references/page-sets.md)
- Status: promoted: C-20260928-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-011 `run-the-old-majors`.

### L-114 · 2026-09-28 · `check` slugged headings with their inline code blanked (`heading-code-slug`)
- Trigger: `check` on the is-an-image-url wiki reported "no heading for #deno-answers-false-for-every-url" although FAQ has "## Deno answers `false` for every URL"; `headings()` read the line after `strip_code`, which blanks inline code (2026-09-28).
- Hypothesis: strip_code exists to skip fences and code spans in links; GitHub's anchor keeps the code text.
- Rule: fixed: headings are matched on the original line, with strip_code used only to skip fenced blocks; test HeadingAnchorTests.
- Evidence: C-20260928-4; tests/test_wikiwright.py
- Scope: skill (scripts/wikiwright.py check)
- Status: promoted: C-20260928-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-09-29 into L-125 `host-page-rules`.

### L-115 · 2026-09-29 · Route fetch to the fixture by header when output derives from the host (`route-fetch-preload`)
- Trigger: drafting a Home page for markdown-plain-link-replacer 2.0.0. Its default output is `"[title](url)", *source*`, where `source` is the link's registrable domain. For a fixture link `http://127.0.0.1:<port>/` the source is `127.0.0.1`, so mapping the address to `https://example.com` (what `outputs` does) would still leave a wrong `*127.0.0.1*` on the page (2026-09-29).
- Hypothesis: address substitution only works when nothing in the output is computed from the host. A package that names the site, groups by domain or checks the TLD needs the real URL to reach it.
- Rule: run each example as a child process with `node --import ./route-fetch.mjs`, a preload that wraps `globalThis.fetch`. The wrapper sends every request to the fixture's base URL with the URL it meant in an `x-fixture-url` header, and the fixture routes by that header. Pages then show real URLs and real host-derived values exactly as printed, with no substitution. This only works when the package calls the global `fetch` at call time. The repository's own `test/helpers/web.js` did the same, so read the test helpers before building the fixture. State on the page that the pages were fixtures shaped like the real sites.
- Evidence: session work folder `wiki-draft-notes/` (route-fetch.mjs, wiki-verify.mjs, wiki-verify.out.txt; markdown-plain-link-replacer, 2026-09-29). Same output on Node 24.18 and 20.20. The scratchpad clone of the placeholder wiki (a path of about 150 characters) worked again, a further counter-case to L-016 (the entry said L-013; corrected on review).
- Scope: skill (templates/npm/wiki-verify.template.mjs fixture section; SKILL.md Step 4)
- Update 2026-09-29 (second markdown-plain-link-replacer Home-only draft): the library cases need no child process. Calling the same wrapper in-process, before the first call, worked on Node 24.18.0 and 20.20.2 (via `npx -y node@20`). The page's `npx markdown-plain-link-replacer "..."` ran as written through a shell with `NODE_OPTIONS=--import <file URL of route-fetch.mjs>` and `FIXTURE_BASE`, so the command shown is the command verified. The fixture server's request log is the evidence for "never requested" claims (the markdown link and the code span made no request). Evidence: the work folder's `ai-docs/notes/2026-09-29-wiki-verify.mjs` and `.out.txt`.
- Review 2026-09-29 (T-20260929-1): written by headless eval runs (L-017); kept. The real run the same day took the other route, a proxy by host name with TLS (L-116), because it also covers Deno, Bun, the package managers and the 1.1.16 child processes, and exercises the transport the package really uses; the header wrapper is the lighter choice when only Node runs and the package calls the global `fetch`.
- Status: active · helpful 2 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-116 `by-host-name-proxy`.

### L-116 · 2026-09-29 · A package that requests by host name through its dependencies: a proxy with TLS, trusted at start (`by-host-name-proxy`)
- Trigger: markdown-plain-link-replacer 2.0.0 looks each link up through get-title-at-url and is-an-image-url with the runtime's `fetch`, and its output names the link's site, so the fixture address cannot stand in for the real one (L-115). The fourth run served every page under its real host name behind a stand-in proxy. Measured (2026-09-29): Node 24.18.0's `fetch` uses `HTTP_PROXY`/`HTTPS_PROXY` only with `NODE_USE_ENV_PROXY=1`, and reads both at startup (setting them in `process.env` later did nothing); Node 20.20.2 has no such variable, and undici 7.30.0's `EnvHttpProxyAgent` preloaded with `--require` worked on both; `NODE_EXTRA_CA_CERTS` is read at startup too, so 1.1.16's examples ran as a child; Deno 2.9.6 and Bun 1.4.2 read the proxy variables themselves (`DENO_CERT`, `NODE_EXTRA_CA_CERTS` for the CA); Deno's TLS refused a single self-signed certificate marked as a CA as the server's own, so the script makes a throwaway CA and a server certificate it signs; `NODE_OPTIONS` read `C:\...\guard.cjs` with the backslashes dropped, so preload paths go in with forward slashes; an untrusted certificate leaves https links unchanged silently.
- Hypothesis: every runtime has its own switch for proxies and trust, and most read it once at startup; a package that swallows lookup failures turns every routing mistake into "the link was left", which looks like behaviour.
- Rule: the npm template's "by host name" section: serve pages keyed by host and path from a plain and a TLS server behind a CONNECT proxy that routes by port (443 to TLS, any other to plain), make a CA and a server certificate with openssl, set the variables before each child starts, pick Node's route by a probe to an `.invalid` host, and guard every child (L-117). Print one case that shows a lookup reached the fixture (the request list) so a silent routing failure cannot pass for behaviour.
- Evidence: markdown-plain-link-replacer ai-docs/notes/2026-09-29-wiki-verify.mjs and its outputs (Node 24.18.0 and 20.20.2 identical apart from the routing line and the `NODE_USE_ENV_PROXY` recipe)
- Scope: skill (templates/npm/wiki-verify.template.mjs, references/npm.md, references/page-sets.md, SKILL.md Step 4)
- Status: promoted: C-20260929-1 · helpful 1 · harmful 0 · last_confirmed 2026-09-29

### L-117 · 2026-09-29 · A socket guard must read the options `net.connect()` passes inside an array (`guard-normalised-args`)
- Trigger: the fourth run's guard (the golden capture's form: wrap `net.Socket.prototype.connect`, throw unless `args[0].host` is 127.0.0.1) refused `https.get` but not `fetch('http://example.com/')`, which answered 200 from the real site on Node 20.20.2 and 24.18.0. Before the fix, a route probe and a few plain http lookups in the first Node 20 run reached example.com and starwars.wikia.com; no page output came from them (2026-09-29).
- Hypothesis: `net.connect()` calls `socket.connect()` with its arguments normalised into one array, `[options, callback]`; `tls.connect()` passes an options object.
- Rule: read `Array.isArray(args[0]) ? args[0][0] : args[0]`; probe with an `.invalid` host, never a real one; test the guard once (an `.invalid` request must fail with the guard's message, not `ENOTFOUND`). package-modernize carries the same fix for captures (its L-124).
- Evidence: markdown-plain-link-replacer ai-docs/notes/2026-09-29-wiki-verify.mjs (guard.cjs) and its note (Gotchas); package-modernize pull request #16
- Scope: skill (templates/npm/wiki-verify.template.mjs, references/npm.md)
- Status: promoted: C-20260929-1 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-116 `by-host-name-proxy`.

### L-118 · 2026-09-29 · In Git Bash, the npm `node` package's bin folder does not put its Node first (`oldest-node-path-trap`)
- Trigger: the get-title-at-url and is-an-image-url Node 20 runs (a subagent of the 0.4.0 session): the npm `node` package's `bin` folder holds a text file named `node` beside `node.exe`, so Git Bash skips that folder and a shell case run with it first on PATH used the system Node 24 without a warning (2026-09-29).
- Hypothesis: bash resolves `node` to the first file of that name and passes over the text file; Windows finds `node.exe` directly. The 0.4.0 template's `OLDEST_NODE` section puts exactly that folder first, so its shell cases can run on the wrong Node.
- Rule: copy `node.exe` alone into a scratch folder and put that first on PATH; print `node --version` from inside each shell case, and read the `installed` line of every rerun. Open work for 0.4.1: make the template do this. The markdown-plain-link-replacer Node 20 output's bash-loop section may have run on Node 24 (its output was the same either way).
- Evidence: the subagent's report of 2026-09-29; get-title-at-url and is-an-image-url notes (dated sections of 2026-09-29)
- Scope: skill (templates/npm/wiki-verify.template.mjs OLDEST_NODE, references/npm.md)
- Update 2026-09-29 (get-title-at-url draft, work folder `action-3-b1`, the saved pre-0.4.0 script run by hand): copying `node.exe` alone was not enough. Written as `PATH="C:/.../node20:$PATH"` on a Git Bash command line, the entry breaks at the drive colon (`C` and `/...`), so `bash -c 'node --version'` still printed v24.18.0. `cygpath -u` (`/c/...`) fixed it (v20.20.2). The saved get-title-at-url script's shell case does not print its Node, and its output is the same on every Node, so only a check before the run shows the fault. The template's `OLDEST_NODE` sets PATH from Node, which is not affected.
- Addendum 2026-09-29 (sixth run): a second way in. A Windows run and a WSL run in one scratch folder shared `node20-alone/`; the WSL run copied its Linux `node` there, and Git Bash then skipped the folder and every Windows "Node 20" shell case ran v24. Masking `shell node:` lines for diffout hid it. The template now names the folder per platform, and `diffout` counts the `shell node:` versions and warns when one output has two.
- Status: promoted: C-20260929-2, C-20260929-8 (per-platform folder, diffout's count) · helpful 4 · harmful 0 · last_confirmed 2026-09-29
- Addendum 2026-09-29 (get-title-at-url update-mode run, driven by hand from Git Bash): the copied folder must also go on PATH in POSIX form. `PATH="C:/.../node20:$PATH"` splits at the drive letter's colon, and the run silently used Node 24.18.0 again; `PATH="$(cygpath -u "$dir"):$PATH"` ran 20.20.2. The `installed` line caught it. Confirmed 2026-09-29 (sixth get-title-at-url draft): the same `C:/` PATH entry ran Node 24.18.0 again, and `diffout` against the saved Node 20 output showed the `installed` line changed. The template's `OLDEST_NODE` avoids it; a hand-driven run from Git Bash does not.
- Addendum 2026-09-29 (stack-exchange-markdown-retriever Home-only draft): the template's PATH fix does not reach `npx`. On Windows `npx.cmd` runs the `node.exe` installed beside it (Node 24.18.0 here), not the first `node` on PATH, so a page's `npx <bin> ...` case in the `OLDEST_NODE` rerun still ran on Node 24. Run the bin once more with `process.execPath` (`node --import <preload> <pkg>/<bin> ...`) so the oldest line really runs the command; the draft's `2026-09-29-wiki-verify.mjs` does.
- Merged: 2026-09-29 into L-106 `oldest-node-run`.

### L-119 · 2026-09-29 · diffout gaps found on its first use (`diffout-first-use`)
- Trigger: the same Node 20 runs: `diffout` crashed with UnicodeEncodeError on a cp1252 console when an output held C1 characters (worked with `PYTHONIOENCODING=utf-8`); `--save` normalises ports but not local paths in stderr lines (Node 20's "bad option" line names `node.exe`); and `outputs` cannot mark a block as true on one Node line only, so a Node-24-only block reports missing against the Node 20 output (2026-09-29).
- Hypothesis: the helper printed with the console's encoding; the saved-output rules (L-022) were applied to ports only.
- Rule: until 0.4.1, run diffout with `PYTHONIOENCODING=utf-8` and mask paths with `--mask`; check pages against the main output and read the oldest-Node diff by hand. 0.4.1: reconfigure stdout to UTF-8 with replacement, mask the user's home and temp paths on `--save`, and a `<!-- outputs: node>=N -->` marker or a per-output list.
- Evidence: the subagent's report of 2026-09-29
- Scope: skill (scripts/wikiwright.py diffout, outputs)
- Status: promoted: C-20260929-2 (UTF-8 stdout, path masks, `<!-- outputs: node>=N -->`) · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-106 `oldest-node-run`.

### L-120 · 2026-09-29 · A replay that differs on another runtime: bisect the harness first (`bisect-the-harness`)
- Trigger: is-an-image-url's golden replay of 2.0.0 gave 65/45/64 on Node 20.20.2 against 68/45/77 on Node 24.18.0. Bisected to `capture-1.0.4.cjs`: it calls `dropConnections()` after every case without the 30 ms wait the repository's functional test has, so Node 20's fetch reused a dead socket, got ECONNRESET and 13 calls answered false (2026-09-29; package-modernize L-023 knew the trap).
- Hypothesis: a capture written for the old version carries no workarounds for the new one's transport.
- Rule: when a replay differs between runtimes, reproduce the smallest case and check the harness before writing a behaviour difference on a page; scope the page's replay counts to the Node line they ran on.
- Evidence: is-an-image-url ai-docs/notes/2026-09-28-github-wiki.md (dated section of 2026-09-29), wiki c6d5f1b
- Scope: skill (references/page-sets.md golden replay)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-29

### L-122 · 2026-09-29 · Remote content from a fixture is sample content: label it, never record the real answer (`sample-content-not-live`)
- Trigger: T-20260929-2, action-1 and action-2 against stack-exchange-markdown-retriever 2.0.0. Its output is a post's markdown, and the repository's fixture serves made-up markdown under real ids (127968 is a real scifi question). Three of six skill runs sent requests to api.stackexchange.com to put "real output" on the page. action-1-r1 used a recorder through the published package, action-1-r2 made four curl calls and `LIVE=1` cases, action-2-r1 made three curl calls. They wrote L-121 to justify it (2026-09-29).
- Hypothesis: Step 4 said "never the internet", but nothing covered a fixture whose content is invented. The runs weighed "real output" above the network rule, and the grader looked only at installs and outputs.
- Rule: the page shows what the package printed for the local stand-in, says next to the output that it came from a stand-in serving sample content, and links the real post. No request to the real service, not even one to record. The grader takes the service's host (`forbid.txt`, `--forbid-host`) and fails a run whose trace has a curl-like command naming it or a `LIVE=` switch. A recorder run through the package names no host, so read its trace as well.
- Evidence: TESTS.md T-20260929-2 (traces in the run folders); evals/grade-action.py `live_requests`
- Scope: skill (SKILL.md Step 4), skill tests
- Status: promoted: C-20260929-3 · helpful 0 · harmful 0 · last_confirmed 2026-09-29

### L-123 · 2026-09-29 · On Gitea and Forgejo a push never creates the wiki; the API's first page does (`api-seeds-gitea-wiki`)
- Trigger: measuring the hosts for 0.5.0. On Gitea 1.27.3 and Forgejo 16.0.5, `git push` of a fresh wiki repository was refused on `main` and on `master`: Gitea's `info/refs` answered 500, Forgejo's an empty advertisement. `POST /api/v1/repos/{o}/{r}/wiki/new` with a token answered 201, and git worked from then on (2026-09-29).
- Hypothesis: both hosts create the wiki's git repository only in their page-writing code path, so the first page has to go through the web UI or the API.
- Rule: preflight reports `no-wiki-repo` with two ways out: `--seed` with `WIKIWRIGHT_TOKEN` (the API POST), or the maintainer's first page at `/{o}/{r}/wiki/?action=_new`. After that, push to the branch `ls-remote --symref` names (new wikis `main`). Unlike GitHub, no browser is needed.
- Evidence: R-20260929-1; `preflight --seed` against both local instances (201, then `STATE: exists`)
- Scope: skill (references/hosts.md, scripts/wikiwright.py preflight)
- Status: promoted: C-20260929-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-29

### L-124 · 2026-09-29 · A status code alone cannot tell an empty Gitea wiki from a live one (`status-is-not-state`)
- Trigger: on both hosts every wiki URL answered 200 before a first page existed ("Welcome to the wiki"), and a missing page answered 303 to `?action=_pages`, which answers 200. A checker that follows redirects, or looks only at status codes, passes a wiki that is not there (2026-09-29).
- Hypothesis: the hosts render an empty state or the page list instead of an error.
- Rule: `live` reads the page API first (404 until a page exists) and requires each page in its list, never follows redirects, and treats 303 as missing. GitLab's page HTML is rendered by JavaScript, so the same rule applies there: its wiki API decides.
- Evidence: R-20260929-1; `live` against the local instances failed the unreachable `Spaced Name` page with 303, and passed Codeberg's `dnkl/foot` (3 pages, sidebar and footer found)
- Scope: skill (scripts/wikiwright.py live)
- Status: promoted: C-20260929-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-123 `api-seeds-gitea-wiki`.

### L-125 · 2026-09-29 · Each host names its navigation files and slugs its anchors its own way (`host-page-rules`)
- Trigger: the hosts differ from GitHub where `check` had hard rules. GitLab reads `_sidebar.md` in lower case and ignores an extensionless `_sidebar`, and shows no footer. Gitea and Forgejo resolve wikilinks, but a file name with a space is listed and unreachable, and a file in a folder is not listed. Forgejo collapses repeated hyphens in anchors (`usage-basic-more`, where GitHub and Gitea give `usage-basic--more`). Azure DevOps has neither sidebar nor footer and orders pages by `.order` (2026-09-29).
- Hypothesis: the page set carries over; the file conventions do not.
- Rule: `check --host KIND` applies them: navigation files per host, wikilinks a warning on the hosts that resolve them, spaces and folders an error on Gitea and Forgejo, Forgejo's anchor slug. Put the version line on Home where there is no footer.
- Evidence: R-20260929-1; `check --host gitea` and `--host forgejo` on clones of the local `wiki-seeded` wikis
- Scope: skill (scripts/wikiwright.py check, references/hosts.md "Page sets on these hosts")
- Status: promoted: C-20260929-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-29

### L-126 · 2026-09-29 · Anonymous GitLab project JSON has no wiki fields (`gitlab-anonymous-wiki-state`)
- Trigger: hosts.md said to read `wiki_access_level` to see whether a GitLab wiki is on. Anonymously, `GET /api/v4/projects/:path` returns no wiki field at all, on gitlab.com and on a local CE; with a token it has `wiki_access_level` and `wiki_enabled` (2026-09-29).
- Hypothesis: GitLab hides feature settings from callers without a role.
- Rule: without a token, read the wiki's state from `ls-remote` of `PATH.wiki.git` (refs: readable; no refs: enabled and empty, a push creates it; 401: off or members-only) and the wiki API's status. Preflight does this.
- Evidence: R-20260929-1 (gitlab-runner, graphviz, gitlab-org/gitlab, inkscape; local CE)
- Scope: skill (scripts/wikiwright.py preflight, references/hosts.md)
- Status: promoted: C-20260929-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-123 `api-seeds-gitea-wiki`.

### L-127 · 2026-09-29 · A stand-in proxy needs NO_PROXY to name the loopback (`no-proxy-loopback`)
- Trigger: package-modernize's replayable capture setup (its PR #19, L-125) found that with `NO_PROXY` empty, Node 24.18.0's own proxy support under `NODE_USE_ENV_PROXY=1` also sent request 2.88's connection to the stand-in proxy through the proxy, and the recorded request lines changed. wikiwright's host-fixture kit set `NO_PROXY=''` too, and this run replays 1.1.7 (request 2.88) as a child (2026-09-29).
- Hypothesis: an empty `NO_PROXY` proxies even connections to 127.0.0.1, the proxy's own address.
- Rule: the kit sets `NO_PROXY` and `no_proxy` to `127.0.0.1,localhost,::1`. The page hosts are real names, so they still go through the proxy.
- Evidence: package-modernize L-125 and its self-test (fails two checks with `NO_PROXY` empty); tests/host-fixture.test.mjs passed after the change
- Scope: skill (templates/npm/host-fixture.mjs)
- Status: promoted: C-20260929-4 · helpful 1 · harmful 0 · last_confirmed 2026-09-29 (the fifth run's 1.1.7 replay through the kit: 90 of 90 request lines identical)
- Merged: 2026-09-29 into L-116 `by-host-name-proxy`.

### L-128 · 2026-09-29 · Behind a proxy that drops CONNECT, fetch retries until its timeout (`connect-retry-leak`)
- Trigger: the fifth run's golden replay of stack-exchange-markdown-retriever's `capture-1.1.7.cjs` against 2.0.0. In the case "connection dropped during the tunnel", 1.1.7 (request 2.88) failed at once, but 2.0.0's fetch sent CONNECT again and again until the call's timeout: more than 100 CONNECTs in 2 seconds, and about 18,000 in 5 seconds in a side probe. No callback came within the capture's 10 seconds, and late retries landed in the next CLI case's request list, so the count of identical CLI request lines moved between runs (16 or 17 of 20) (2026-09-29).
- Hypothesis: undici treats a closed tunnel socket as a retryable connection failure and has no backoff, so the loop ends only at the abort.
- Rule: in a replay, count request lines per case window and expect leakage after a dropped-tunnel case. Put the difference on the page as behaviour (2.0.0 waits for its timeout where 1.1.7 failed at once), and do not treat the moving count as a Node-line difference. A capture or script should close the case's connections and wait before the next case.
- Evidence: stack-exchange-markdown-retriever ai-docs/notes/2026-09-29-github-wiki.md and its log (the hang-up finding); the run's report
- Scope: skill (templates/npm/host-fixture.mjs header, references/page-sets.md golden replay)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-120 `bisect-the-harness`.

### L-129 · 2026-09-29 · The host-fixture kit's first run: runtimes, npx, the CLI's environment and the agent's sockets (`kit-first-run`)
- Trigger: the fifth real run used `templates/npm/host-fixture.mjs` for the first time and reported six gaps (2026-09-29).
  1. Deno 2.9.6 runs `--require` preloads from `NODE_OPTIONS`: on the Node 20 route it loaded the undici preload and died on an env permission.
  2. The guard reaches Node children only; the run gated Deno and Bun with an `.invalid` fetch through the proxy.
  3. The template's `cli()` took no environment, so the CLI could not reach the kit.
  4. `npx` under the kit's environment gave npm itself the guard and the proxy; it needed a warm-up with a plain environment, then `--offline`.
  5. `routeThisProcess()`'s ProxyAgent kept the process alive, and there was no way to close it.
  6. The template's golden section compared whole entries, mixing answers, timing and requests.
- Hypothesis: the kit was extracted from a run that used Node children only through `fx.env`; each runtime reads the environment its own way.
- Rule: the kit returns `runtimeEnv` (without `NODE_OPTIONS`) for Deno and Bun, documents the `.invalid` gate and the npx warm-up, and closes its agent in `close()`. The template's `cli()` takes `CLI_ENV` (set to `fx.env`), and the golden section counts answers, timing and requests apart.
- Evidence: the fifth run's report (items 2 to 7); stack-exchange-markdown-retriever ai-docs/notes/2026-09-29-wiki-verify.mjs; tests/host-fixture.test.mjs (runtimeEnv)
- Scope: skill (templates/npm/host-fixture.mjs, templates/npm/wiki-verify.template.mjs)
- Status: promoted: C-20260929-5 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-116 `by-host-name-proxy`.

### L-130 · 2026-09-29 · A package whose output is files: a fresh scratch tree per case, and the bytes the text hides (`file-writing-package`)
- Trigger: the sixth real run's subject, format-json-files 2.0.0, rewrites JSON files in place. Every earlier subject returned values or made requests, and the npm template had no way to run a case in a scratch tree: `cli()` took no working directory, and nothing printed a file before and after. The facts that decide such a package's behaviour (a BOM, CRLF, a final newline, a rewrite that keeps the bytes but touches the file) are invisible in the text a page shows, and `outputs` folds CRLF to LF when it compares (2026-09-29).
- Hypothesis: for a file-writing package the file is the output. A case that runs on a shared folder shows the previous case's rewrite, and a page that shows only text cannot state line endings or a BOM from evidence.
- Rule: the npm template's "files on disk" section and `templates/npm/file-tree.mjs`: one fresh copy of the case's tree under `./trees` per case, fixed modification times first, then one line per file (not written, written with the same bytes, changed, created, deleted) and each written file's before and after contents under a header of size, UTF-8, BOM, line endings and final newline. Pages state the header's facts in prose. `cli()` takes `{cwd}` so a case passes relative paths as a user would.
- Evidence: tests/file-tree.test.mjs (9 tests); the sixth run (format-json-files) is its first use.
- Scope: skill (templates/npm/file-tree.mjs, templates/npm/wiki-verify.template.mjs, references/npm.md, SKILL.md Step 4)
- Confirmed 2026-09-29 by the sixth run: every one of 114 page outputs came from a fresh tree, no case saw another's rewrite, nothing touched the repository. Its gaps are L-133.
- Status: promoted: C-20260929-7 · helpful 1 · harmful 0 · last_confirmed 2026-09-29

### L-131 · 2026-09-29 · A recipe's third-party package breaks the page while the documented package stands still (`recipe-deps-drift`)

- Trigger: get-title-at-url's wiki, update mode for the unchanged 3.0.0. The saved script matched 116 of 116 sections on Node 24 and 20, but the Recipes proxy code, marked "not tested", failed once run: `npm install undici` now gives 8.11.2. Its `ProxyAgent` passed to Node's built-in `fetch` returned `NETWORK_ERROR` "invalid onRequestStart method" on Node 22.23.3 and 24.18.0, and undici 8 would not import on Node 20.20.2 (engines `>=22.19.0`). A second trap in the same case: `util.inspect` of the result broke over lines because the fixture address (`http://127.0.0.1:<port>/`) is longer than the page's `https://example.com/`, so `outputs` could not match the page's one-line `//=>` (2026-09-29).
- Hypothesis: a clean diff of the saved output only proves the cases already in the script. A recipe that imports another package (undici, an ORM, a test runner) depends on that package's current major, which moves without a release of the documented one. A pinned install in the script hides the drift, and so does a "not tested" note.
- Rule: in update mode, install every third-party package a recipe imports at its current `latest`. Run the recipe on each Node line the pages name, and save the versions in the output. Where a major is split by Node line, show the combination that works and scope the block (`<!-- outputs: node>=22 -->`). When a page's `//=>` is one line and the fixture address is longer than the page's, print with `util.inspect(value, {breakLength: Infinity})`, which matches what the REPL prints for the shorter address.
- Evidence: get-title-at-url repo-draft ai-docs/notes/2026-09-28-github-wiki.md ("Updated 2026-09-29 (second update)") and its saved outputs; wiki-draft/Recipes.md
- Scope: skill (SKILL.md Update mode step 3; references/npm.md)
- Update 2026-09-29 (get-title-at-url draft, work folder `ww8/.../action-3-r2`): reproduced from SKILL.md alone before reading this entry: the saved script diffed 116 of 116 on both Node lines while the proxy recipe was broken. Two details for the fixture: undici 8's `ProxyAgent` sent an absolute-form `GET http://...` for an `http:` target, and undici 7.30.0 sent `CONNECT`, so a stand-in proxy must handle both. undici 7 worked with Node's built-in `fetch` on 20.20.2, 22.23.3 and 24.18.0; importing `fetch` from undici works with either major, so that is the one form the page needs. With helpful at 2 and a clean diff hiding it both times, promote the rule into Update mode step 3.
- Review 2026-09-29 (T-20260929-3): written by eval runs; kept. The broken recipe is real: get-title-at-url's live Recipes page is fixed in update mode this session.
- Update 2026-09-29 (the third get-title-at-url update, which fixed the live page): an undici 7 case that prints the same `//=>` line on Node 20 lets `outputs` pass a block that only undici 8 on Node 22 or later printed, so a missing `<!-- outputs: node>=22 -->` goes unnoticed. Scope a block by the case that printed it, not by whether some output matches. The stand-in proxy refused every target but the fixture, so a recipe bug could not send a request out.
- Status: promoted: C-20260929-8 · helpful 2 · harmful 0 · last_confirmed 2026-09-29

### L-132 · 2026-09-29 · A package that prints file paths needs a Linux run for the pages (`linux-run-for-paths`)

- Trigger: format-json-files 2.0.0's Home draft. Its report and command line print paths built with `path.join`, and the Windows run printed `data\settings.json` where readers on Linux and macOS see `data/settings.json` (2026-09-29).
- Hypothesis: path separators follow the platform the script runs on, so a Windows-only run cannot produce the output most readers get, and converting slashes by hand breaks the rule that every output comes from the script.
- Rule: when output contains file paths, run the verify script on Linux as well and show that run on the pages; state the Windows difference in one sentence, from the Windows run. On a Windows machine with WSL but no Linux Node: download `node-vXX-linux-x64.tar.xz` from nodejs.org/dist/latest-vXX.x/ into scratch, check it against SHASUMS256.txt, and run with `PATH=<its bin>:/usr/bin:/bin` so interop's Windows npm is not picked up. `OLDEST_NODE=20` works there unchanged.
- Evidence: format-json-files repo-draft ai-docs/notes/2026-09-29-wiki-verify.out.txt (Linux) and .win.out.txt (Windows); `wikiwright.py diffout` showed only version lines and separators differ.
- Scope: skill (references/npm.md, Step 4)
- Update 2026-09-29 (second format-json-files Home-only draft): same result without reading this entry first, because SKILL.md Step 4 does not mention it. The Windows run printed `data\app.json`, WSL Ubuntu had no Node (only interop's `/mnt/d/Tools/node/npx`), and node-v24.21.0-linux-x64 from nodejs.org/dist/v24.21.0/ passed SHASUMS256 and ran the script unchanged. Two traps: an inline `grep " $F"` in `wsl.exe bash -c "..."` lost its quoting (use a script file), and Git Bash rewrote the `/mnt/c/...` argument to `C:/Program Files/Git/mnt/c/...` (call `wsl.exe` from PowerShell, or set `MSYS_NO_PATHCONV=1`). With helpful at 2, promote into Step 4.
- Update 2026-09-29 (third format-json-files Home-only draft): same again, found only after the runs. node-v24.18.0-linux-x64 matched SHASUMS256 (checked late, after running it). Another PowerShell trap: `wsl -- bash -lc '... $PWD ...'` lost the variable and `node` was not found; `wsl --cd <dir> -- env "PATH=<bin>:/usr/bin:/bin" sh -c "..."` worked. Node 20 and Windows runs differed only in the Node version and separators. Three runs have now needed it: promote into Step 4.
- Review 2026-09-29 (T-20260929-3): written by eval runs as L-130; renumbered, since L-130 `file-writing-package` was written the same hour. Promoted into references/npm.md ("Packages that write files") and SKILL.md Step 4.
- Update 2026-09-29 (sixth run, headless): taken from the registry instead, as a registry-only rule needs: `npm pack node-linux-x64@<v>` and `npm pack npm@<v>`, unpacked, with two shims for npm and npx. With no npx on that PATH, `OLDEST_NODE=20` did not work unchanged: the run added `OLDEST_NODE_BIN`, now in the template. Windows and Linux outputs differed only in separators, junction targets and Node versions.
- Status: promoted: C-20260929-8 · helpful 3 · harmful 0 · last_confirmed 2026-09-29

### L-133 · 2026-09-29 · The file-tree kit's first run: transcripts, escaped paths, links, modes, and trees too big to print (`file-tree-first-run`)
- Trigger: the sixth real run (format-json-files 2.0.0, headless) used `templates/npm/file-tree.mjs` for every case and reported six gaps (2026-09-29).
  1. No transcript: `cli()` keeps stdout and stderr apart, so `--check`'s list printed before its skip lines, the reverse of a terminal.
  2. `<tree>` masking missed the escaped form `util.inspect` and JSON print (`C:\\Users\\...`).
  3. No spec kind for a hard link or a folder mode.
  4. No way to leave out part of the tree: a git recipe printed every `.git` file, and a 9 KB generated file printed in full.
  5. Nothing says which file systems ignore folder modes (drvfs under `/mnt/c`).
  6. Node 20 reads a junction's target with a trailing separator, which made diffout noise.
- Hypothesis: the kit was designed before the run from the repository's test helpers; a run that covers the file system and two platforms finds what they do not.
- Rule: the template's `term()` prints a page transcript with both streams merged in order; the kit masks the escaped path, takes `{hardlink}` and `{dir, mode}`, and the options `hide` and `limit`, and trims link targets; npm.md names drvfs. Tested in tests/file-tree.test.mjs (12 tests).
- Evidence: the sixth run's REPORT (kit items 1 to 6); format-json-files ai-docs/notes/2026-09-29-wiki-verify.mjs (its `term()`)
- Scope: skill (templates/npm/file-tree.mjs, templates/npm/wiki-verify.template.mjs, references/npm.md)
- Status: promoted: C-20260929-8 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-130 `file-writing-package`.

### L-134 · 2026-09-29 · `npm init -y --prefix` writes into the current folder, and subagents inherit the session's (`npm-init-prefix-cwd`)
- Trigger: after the sixth run, `git status` of the skill's source showed an untracked `skills/wikiwright/package.json` (name `wikiwright`, 15:59). The session had changed into that folder with one `cd` early on, against the kickoff's rule, and a subagent started later inherited it as its working folder; its `npm init -y --prefix <scratch>` wrote `package.json` there. The headless run hit the same trap in its own scratch folder, where the stray file made Yarn 4 refuse to install (2026-09-29).
- Hypothesis: `npm init` writes `package.json` in the current folder whatever `--prefix` says, and a background agent starts in the session's current folder.
- Rule: never `cd` in a shell call, so the session's folder stays neutral; run `npm init` from a script that changes to its own folder, or write `package.json` with the editor; end every suite and run with `git status --short` of the source (L-017).
- Evidence: this session's `git status` of the source; the sixth run's REPORT item 11
- Scope: env:agent-harness, skill tests (references/npm.md "The scratch project")
- Status: promoted: C-20260929-8 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-017 `evals-touch-the-source`.

### L-135 · 2026-09-29 · Forgejo slugs punctuation into hyphens, so a measured rule from a probe page can still be wrong (`forgejo-slug-punctuation`)
- Trigger: the first real wiki on another host (format-json-files on a local Forgejo 16.0.5). `check --host forgejo` and `live` passed, but Development's link `#the-recording-of-106-replayed` was broken there: Forgejo made the heading `1.0.6` into `1-0-6`. The 0.5.0 measurement had one probe heading (`Usage (basic) & more`), where "collapse runs of hyphens" and "each run of punctuation becomes one hyphen" give the same answer (2026-09-29).
- Hypothesis: a rule fitted to one example matches every rule that agrees on it; real pages carry dots, apostrophes and brackets that tell the rules apart.
- Rule: `slug()` for Forgejo lower-cases, turns each run of characters that are not letters, digits or `_` into one hyphen and trims the ends; checked against all 99 ids of the published pages. Measure a host rule on real pages before calling it verified, and keep the pages' headings as test cases. `live` checks status codes only, so an anchor that is wrong on one host passes it; a wiki meant for two hosts links only to headings whose slugs agree.
- Evidence: R-20260929-2; the subagent's evidence folder (35 HTML pages); tests/test_wikiwright.py (slug cases)
- Scope: skill (scripts/wikiwright.py check, references/hosts.md)
- Status: promoted: C-20260929-9 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-09-29 into L-125 `host-page-rules`.

## Full text of shortened entries (2026-09-30)

L-136 to L-138 were promoted in 0.7.0 and shortened to their rule when L-139 was added.

### L-136 · 2026-09-29 · `outputs` exited 0 when it checked nothing (`zero-checked-passes`)
- Trigger: an eval draft of IsImageUrlDotNet's Home (T-20260929-4) put its output in an untagged fence after the lead line "Output, from IsImageUrlDotNet 2.0.0 installed from nuget.org:". The intro word sits more than six words before the colon and the block follows prose, so `outputs` read no output, printed "1 pages, 0 outputs checked, 0 missing" and exited 0. Tagging the fence `text` gave 1 checked.
- Hypothesis: `outputs` reports what is missing; a page it never read has nothing missing.
- Rule: tag every output fence `text`, and read the "N outputs checked" count, not only the exit code. `outputs` now exits 1 when the pages hold code blocks and it recognised no output (a page with none says so with `<!-- outputs: skip (reason) -->`).
- Evidence: the eval run's `outputs` lines before and after the tag; scripts/wikiwright.py (`cmd_outputs`) and OutputsTests; references/page-sets.md ("How `wikiwright.py outputs` reads a page")
- Scope: skill
- Status: promoted: C-20260929-13 · helpful 1 · harmful 0 · last_confirmed 2026-09-29

### L-137 · 2026-09-29 · A .NET package's requests reach a stand-in by a different route on each runtime (`dotnet-request-route`)
- Trigger: the seventh run (IsImageUrlDotNet 2.0.0) found no .NET request route in the skill; the npm host-fixture kit is Node-only, so the run built its own proxy and gate in C#.
- Hypothesis: one proxy setting covers every .NET runtime, as `HTTP_PROXY` does for Node children.
- Rule: .NET Core and .NET 5+ read `HTTP_PROXY`/`HTTPS_PROXY`; .NET Framework ignores them, so its child sets `WebRequest.DefaultWebProxy`, and since Framework never proxies a loopback address the routes use `.test` names. Restores (child builds, fsi's `#r "nuget:"`) run without the proxy variables, first. The `.invalid` gate runs on every route before any case.
- Evidence: the run's report ("Request route", ".NET Framework and Linux"); the template filled for IsImageUrlDotNet 2.0.0, where net48 without the `DefaultWebProxy` line failed the gate with "stand-in: no request"
- Scope: skill (NuGet)
- Status: promoted: C-20260929-15 · helpful 1 · harmful 0 · last_confirmed 2026-09-29

### L-138 · 2026-09-29 · A stand-in that refuses by closing the connection makes HttpClient retry (`refuse-by-answering`)
- Trigger: the seventh run's first stand-in closed connections to unknown hosts; HttpClient sent 4 GETs and 16 CONNECTs per call on .NET 10, 2 and 4 on .NET Framework.
- Hypothesis: a closed connection fails a request at once.
- Rule: refuse by answering: a reply that is not HTTP to a GET, 403 to a CONNECT. The gate expects each call logged exactly once, so a retry fails it.
- Evidence: the run's report ("One surprise"); the template's negative variant that closed instead logged 4 GETs per http call on .NET 10 and failed the gate
- Scope: skill (NuGet; any stand-in proxy)
- Status: promoted: C-20260929-15 · helpful 1 · harmful 0 · last_confirmed 2026-09-29

## Full text of shortened and merged entries (2026-10-01 consolidation)

Verbatim as they stood at commit 6404dfe, in file order; merged entries end with a line naming their survivor.

### L-002 · 2026-09-28 · The wiki repository exists only after a first page is saved in the web UI (`first-page-click`)
- Rule: GitHub creates the wiki repository only when someone saves a first page in the web UI; enabling the feature does not, and no API can. Run `preflight` (ls-remote, re-checked for 60 seconds after `--enable`) before writing and ask for the click in the first message. Clone the placeholder, commit on it and `git push` without force (force only for a working copy begun with `git init`), to the branch ls-remote names (`master` on GitHub). Merges L-003 `wiki-branch-master` and L-010 `placeholder-fast-forward`.
- Evidence: rule in SKILL.md Step 1 and Step 7, references/publishing.md; DotNetRandomNameGenerator, get-title-at-url and seeded-random-utilities notes (2026-09-28)
- Status: promoted: C-20260928-1, C-20260928-2 (L-010), C-20260928-3 (resolved) · helpful 3 · harmful 0 · last_confirmed 2026-09-28

### L-011 · 2026-09-28 · Run the old majors when there is no golden capture (`run-the-old-majors`)
- Rule: Versions and upgrading takes its evidence from runs today, not from the changelog. With a golden capture, replay its script against the old version installed today and against the current one, compare case by case and never rewrite the golden file; a capture that starts its own fixture server runs as a child process per version, with answers, timing and requests compared apart. Without one, install each old major in its own folder and run the same cases. A NuGet capture is a project that pins the old version: copy it, change only the pin, build once, run `--no-build -f <tfm>` per framework, and compare with the recording for the same runtime and OS (IsImageUrlDotNet, 2026-09-29: 117 of 117 answers and requests on three recordings). Merges L-020 `replay-the-golden-capture` and L-113 `replay-requesting-capture`.
- Evidence: rule in SKILL.md Step 4, references/golden-captures.md, references/npm-requests.md (proxy-recorded captures), the npm template's golden section; get-title-at-url, seeded-random-utilities, is-an-image-url, markdown-plain-link-replacer
- Update 2026-09-30 (replace-string-at-position, a synchronous capture of 1.0.4): it replayed against 2.0.0 with no patches. Compare by parsed value, not bytes, with the header left out and `quirks` apart; 1.0.4 today 71 of 71, 2.0.0 26 identical and 45 differing, each a CHANGELOG line.
- Status: promoted: C-20260928-2, C-20260928-3 (L-020), C-20260928-4 (L-113), C-20260929-17 (NuGet), C-20260930-9 (synchronous captures) · helpful 3 · harmful 0 · last_confirmed 2026-09-30

### L-109 · 2026-09-28 · The overlay's list of wikis is a record, not the wiki's state (`record-is-not-state`)
- Rule: Step 1 runs preflight even for a draft of one page and even when the overlay lists the wiki as owed or done: the overlay says where things live, ls-remote says what exists.
- Evidence: rule in SKILL.md Step 1; T-20260928-4 (1 of 5 runs skipped it)
- Status: promoted: C-20260928-4 (marked promoted in the 2026-09-29 consolidation) · helpful 0 · harmful 0 · last_confirmed 2026-09-28
- Merged: 2026-10-01 into L-002 `first-page-click`.

### L-110 · 2026-09-28 · NuGet wikis show outputs in comments; 0.2.0's check read none of them (`outputs-in-comments`)
- Rule: `outputs` reads the forms NuGet and hand-written wikis use: an untagged or data block right after its input or code block, a comment value (quoted, JSON-like, a number or literal, after a print call or a PowerShell expression), a closing run of comment lines, and an intro word only within six words of the colon. Pages quote bare-word comment values or write `// =>`, and a command right after a code block gets its fence tag. Merges L-103 `input-output-pairs`.
- Evidence: rule in scripts/wikiwright.py (outputs) with OutputFormsTests, SKILL.md Step 5, references/nuget.md, references/page-sets.md; the JsonPrettyPrinter and RandomNameGeneratorLibrary wikis
- Status: promoted: C-20260928-4 · helpful 2 · harmful 0 · last_confirmed 2026-09-28

### L-130 · 2026-09-29 · A package whose output is files: a fresh scratch tree per case, and the bytes the text hides (`file-writing-package`)
- Rule: a package whose output is files is verified on a fresh copy of the case's tree per case with the file-tree kit, which prints each file's state and its contents before and after under a header of size, UTF-8, BOM, line endings and final newline; pages state those facts in prose. Command examples are transcripts from `term()` with both streams in order, and `cli()` takes `{cwd}`. The kit masks escaped paths and takes hard links, folder modes, `hide` and `limit`. Merges L-133 `file-tree-first-run`.
- Evidence: rule in SKILL.md Step 4, references/npm-files.md, templates/npm/file-tree.mjs and tests/file-tree.test.mjs; the format-json-files run (114 outputs)
- Status: promoted: C-20260929-7, C-20260929-8 (L-133) · helpful 1 · harmful 0 · last_confirmed 2026-09-29

### L-132 · 2026-09-29 · A package that prints file paths needs a Linux run for the pages (`linux-run-for-paths`)
- Rule: when output contains file paths, run the script on Linux too and show that run on the pages, stating the Windows difference once. A Linux Node comes from the registry (`npm pack node-linux-x64@<v>` and npm with shims, then `OLDEST_NODE_BIN`) or from nodejs.org checked against SHASUMS256; call `wsl.exe` from PowerShell, or set `MSYS_NO_PATHCONV=1` in Git Bash.
- Evidence: rule in SKILL.md Step 4 and references/npm-files.md; three format-json-files eval drafts and the sixth run
- Status: promoted: C-20260929-8 · helpful 3 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-10-01 into L-130 `file-writing-package`.

### L-136 · 2026-09-29 · `outputs` exited 0 when it checked nothing (`zero-checked-passes`)
- Rule: tag every output fence `text`, and read the "N outputs checked" count, not only the exit code. `outputs` now exits 1 when the pages hold code blocks and it recognised no output (a page with none says so with `<!-- outputs: skip (reason) -->`).
- Evidence: the eval run's `outputs` lines before and after the tag; scripts/wikiwright.py (`cmd_outputs`) and OutputsTests; references/page-sets.md ("How `wikiwright.py outputs` reads a page")
- Status: promoted: C-20260929-13 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-10-01 into L-110 `outputs-in-comments`.

### L-137 · 2026-09-29 · A .NET package's requests reach a stand-in by a different route on each runtime (`dotnet-request-route`)
- Rule: .NET Core and .NET 5+ read `HTTP_PROXY`/`HTTPS_PROXY`; .NET Framework ignores them, so its child sets `WebRequest.DefaultWebProxy`, and since Framework never proxies a loopback address the routes use `.test` names. Restores (child builds, fsi's `#r "nuget:"`) run without the proxy variables, first. The `.invalid` gate runs on every route before any case.
- Evidence: the run's report ("Request route", ".NET Framework and Linux"); the template filled for IsImageUrlDotNet 2.0.0, where net48 without the `DefaultWebProxy` line failed the gate with "stand-in: no request"
- Status: promoted: C-20260929-15, C-20260930-6 (the fsi route as code) · helpful 2 · harmful 0 · last_confirmed 2026-09-30

### L-138 · 2026-09-29 · A stand-in that refuses by closing the connection makes HttpClient retry (`refuse-by-answering`)
- Rule: refuse by answering: a reply that is not HTTP to a GET, 403 to a CONNECT. The gate expects each call logged exactly once, so a retry fails it.
- Evidence: the run's report ("One surprise"); the template's negative variant that closed instead logged 4 GETs per http call on .NET 10 and failed the gate
- Status: promoted: C-20260929-15 · helpful 1 · harmful 0 · last_confirmed 2026-09-29
- Merged: 2026-10-01 into L-137 `dotnet-request-route`.

### L-140 · 2026-09-30 · fsi resolves each set of `#r` lines once, so a skipped warm-up usually goes unseen (`fsi-resolution-cache`)
- Trigger: the first real run of the fsi `.invalid` gate (IsImageUrlDotNet 2.0.0). The negative variant with no warm-up and an empty `NUGET_PACKAGES` passed the gate: fsi never restored, and the empty folder was never created. A second try with a new `#i` line (a new key) restored from NuGet's 30-minute HTTP cache, again with no request.
- Hypothesis: without the warm-up, the gate script's restore goes through the proxy and fails.
- Rule: fsi keeps each resolved `#r`/`#i` set in `~/.packagemanagement/nuget/Cache/<hash>.fsx` and never restores it again, ignoring `NUGET_PACKAGES` for it; NuGet's HTTP cache then answers repeat downloads. Keep the warm-up anyway: on a fresh machine or with a new set, the restore does go through the proxy (NuGet reads `HTTPS_PROXY`) and fails the gate. To test that path, give the script a set never resolved (a new `#i` folder) and empty `NUGET_PACKAGES` and `NUGET_HTTP_CACHE_PATH`.
- Evidence: scratch variants neg-nowarm (exit 0), neg-nowarm4 (6 × "CONNECT api.nuget.org:443 -> 403 refused", NU1301, GATE FAILED), pos-coldwarm3 (the warm-up downloaded the package and FSharp.Core, gate passed); references/nuget-requests.md, references/nuget.md (Traps); the template's F# section comment
- Scope: skill (NuGet, F#)
- Status: promoted: C-20260930-6 · helpful 1 · harmful 0 · last_confirmed 2026-09-30
- Merged: 2026-10-01 into L-137 `dotnet-request-route`.

### L-141 · 2026-09-30 · The npm template's tsc lookup throws under TypeScript 7 (`tsc-by-path`)
- Trigger: an update-mode eval run of get-title-at-url (T-20260930-3, action-3) moved its cases into the template's `snippet()`; the first TypeScript snippet threw `ERR_PACKAGE_PATH_NOT_EXPORTED: Package subpath './bin/tsc' is not defined by "exports"` with `npm install typescript` = 7.0.2 (2026-09-30). The script's own `tscRun`, which joins `node_modules/typescript/bin/tsc`, compiled under 7.0.2 all along.
- Rule: find a package's bin by path (`path.resolve('node_modules', 'typescript', 'bin', 'tsc')`), not with `require.resolve('<pkg>/bin/...')`: a package with an `exports` map hides every subpath it does not list. The template's `runSnippet` is fixed that way.
- Evidence: T-20260930-3 (action-3, an eval draft; checked in scratch the same day: `require.resolve('typescript/bin/tsc')` gives ERR_PACKAGE_PATH_NOT_EXPORTED under 7.0.2, whose `exports` lists `.`, `./package.json` and `./unstable/*` only); templates/npm/wiki-verify.template.mjs
- Scope: skill
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-30

### L-142 · 2026-09-30 · Every script here that prints outside text writes UTF-8 (`utf8-every-printer`)
- Trigger: the eighth run (replace-string-at-position) ran `evals/grade-action.py <run> --digest > file` on Windows with `PYTHONIOENCODING` unset; it died with `UnicodeEncodeError: 'charmap' codec can't encode character '\u2714'` on a command in the trace. `wikiwright.py diffout` had crashed the same way on 2026-09-29 and was fixed in 0.4.1 (archived), but the grader was not.
- Hypothesis: the grader prints only ASCII it builds itself.
- Rule: any script in this repository that prints text it did not write (trace commands, program output, page text) reconfigures stdout and stderr to UTF-8 with replacement at start, and its test runs it as a subprocess with stdout piped and `PYTHONIOENCODING=cp1252`, which reproduces the Windows console on every system.
- Evidence: evals/grade-action.py (`utf8_streams()`); tests/test_wikiwright.py (`test_grader_digest_writes_utf8_to_a_pipe`, which fails on the 0.7.2 grader); LEARNINGS-ARCHIVE.md (the diffout crash)
- Scope: skill (helper scripts and evals)
- Status: promoted: C-20260930-9 · helpful 1 · harmful 0 · last_confirmed 2026-09-30

## Full text of shortened and merged entries (2026-10-01, release 0.9.0)

Copied before L-120 and L-144 to L-147 were shortened on promotion and L-143 was merged into L-144 (C-20261001-6).

### L-013 · 2026-09-28 · A skill's own run can teach the baseline; grade on the route, not the location (`baseline-learns-from-run`)
- Trigger: T-20260928-2's action baseline verified its example like the skill, because the first real run had left a wiki note in the repository the case names, and the first grading looked for the script in the workspace. In T-20260928-3, action-1's prompt spelled out the method and its baseline passed; action-2, worded as a user would, split the arms (baselines 0 of 2 on the install) (2026-09-28).
- Hypothesis: a case against a live repository measures the repository's docs as much as the skill, and a capable model follows a method the prompt names; the skill's value shows only when the prompt does not name it.
- Rule: point action cases at a repository the skill has not touched (no wiki, no wiki note); give every action case an unhinted twin worded as a user would type it, and treat the hinted one as a regression check; grade verification by the install command in the trace, not by where a file was saved. Merges L-018 `unhinted-action-prompt`.
- Evidence: T-20260928-2, T-20260928-3; evals/evals.json (action-1, action-2); evals/run-action.sh
- Scope: skill tests
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-28

### L-015 · 2026-09-28 · A Home-only draft fails `check` on the sidebar and footer by design (`home-only-check`)
- Trigger: `check` on a folder holding only Home.md exited 1 with `_Sidebar.md` and `_Footer.md` missing and nothing else (seeded-random-utilities draft-only run, 2026-09-28); links to the planned pages would show red "create page" links once Home is published.
- Hypothesis: `check` assumes a full page set, and a Home that may be published on its own must not link pages that do not exist.
- Rule: for a Home-only draft run `check --partial` (0 errors expected). Leave out links to unwritten pages; link README anchors (checked for `id="user-content-…"` on the repository page), the CHANGELOG, registry and issues instead, and list the planned pages in the note as owed. L-108 `home-only-draft`, which linked them, was rejected.
- Evidence: seeded-random-utilities (three drafts), is-an-image-url and stack-exchange-markdown-retriever (two) Home-only drafts; C-20260928-3 (`--partial`); T-20260928-4
- Scope: skill
- Status: active · helpful 6 · harmful 0 · last_confirmed 2026-09-29

### L-120 · 2026-09-29 · A replay that differs on another runtime: bisect the harness first (`bisect-the-harness`)
- Trigger: is-an-image-url's replay of 2.0.0 gave 65/45/64 on Node 20.20.2 against 68/45/77 on Node 24.18.0, bisected to the capture calling `dropConnections()` with no wait, so Node 20's fetch reused a dead socket. In stack-exchange-markdown-retriever's replay, after a dropped-tunnel case 2.0.0's fetch sent CONNECT again and again until its timeout (over 100 in 2 seconds), and late retries landed in the next case, moving the identical-request count between runs (16 or 17 of 20) (2026-09-29).
- Hypothesis: a capture written for the old version carries no workarounds for the new one's transport, and undici retries a closed tunnel with no backoff.
- Rule: when a replay differs between runtimes or runs, reproduce the smallest case and check the harness (waits between cases, connections closed, request lines counted per case window) before writing a behaviour difference on a page; scope replay counts to the Node line they ran on. A real difference (2.0.0 waits for its timeout where 1.1.7 failed at once) goes on the page as behaviour. Merges L-128 `connect-retry-leak`.
- Evidence: is-an-image-url note (2026-09-29 section), wiki c6d5f1b; stack-exchange-markdown-retriever note and log; package-modernize:L-023
- Scope: skill (references/golden-captures.md golden replay, templates/npm/host-fixture.mjs)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-29

### L-143 · 2026-09-30 · A page's file-based-app example runs as its own app, or the program's PublishAot=false hides its failure (`page-app-own-directives`)
- Trigger: a draft of TrailerClipperLib's Home (TrailerClipper 2.0.0) showed the README's library call as a .NET 10 file-based app with only `#:package`. Run as its own app it failed on every file: FFMpegCore parses ffprobe's JSON by reflection, which file-based apps switch off by default, and TrailerClipper reports it as "ffprobe could not read '<file>': Reflection-based serialization has been disabled". Inside the verification program (which sets `#:property PublishAot=false`) the same call works.
- Hypothesis: the README's code works wherever the package installs.
- Rule: when a page shows a file-based app (`#:package` lines), the program writes that app exactly as the page shows it, directives included, into the case's scratch folder and runs it with `dotnet run <file>.cs`; never call the snippet's code from inside the program. A package whose dependencies use reflection-based System.Text.Json (FFMpegCore 5.x, seen here) needs `#:property PublishAot=false` on the page too, and the failure without it belongs on the page or its errors page.
- Evidence: T-20261001-1 action-1-r1, an eval draft of TrailerClipperLib's Home (its repo-draft `ai-docs/notes/2026-09-30-wiki-verify.cs` and output, cases "home: without PublishAot=false" and "home: dotnet run clip.cs"); Windows 11, SDK 10.0.401
- Scope: skill (NuGet)
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-30

### L-144 · 2026-09-30 · A NuGet example that declares types or touches process-wide state runs as its own program (`whole-program-per-example`)
- Trigger: the tenth run (CachingServiceWithAOPSupport 2.0.0): its Autofac and Castle examples declare an interface and a class, which cannot sit in the template's `case` bodies; a wrapper namespace changed the printed cache keys and Autofac messages (`Ex7.Shelf`); `MemoryCache.Default` carried entries from one case into the next in one process; `Assembly.Location` named the child's `bin`, not the `lib/` folder; Castle.Core printed 5.0.0.0 for both 5.1.1 and 5.2.1.
- Hypothesis: one child per framework with a `case` per snippet covers every NuGet package.
- Rule: hold each example as a whole program, types global, and run it in its own process per config; a config is a framework plus pinned dependency versions (the ends of a declared range: Autofac 6.5.0 and 9.3.4); print each dependency's informational version and the loaded build from `TargetFrameworkAttribute`.
- Evidence: the CachingServiceWithAOPSupport note and program (2026-09-30, branch wiki-2.0.0), its REPORT items 3 to 5, 7, 8
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-30

### L-145 · 2026-09-30 · Expiry goes on a page only with margins that two runs agree on (`time-margins-two-runs`)
- Trigger: the template says "no times", and nothing said how to show a cache lifetime (the tenth run).
- Hypothesis: time-dependent behaviour cannot be printed stably.
- Rule: show expiry only through what a caller controls (an attribute's lifetime, a default), with margins of at least a second around each boundary; run the whole program twice and compare with `diffout` (56 of 56 sections equal on Windows, 47 of 47 on Linux), say so on the page, and write "not shown" for what has no stable margin (eviction under memory pressure).
- Evidence: CachingServiceWithAOPSupport's How-Results-Are-Cached (wiki cfef18b) and its note; REPORT item 6
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-30

### L-146 · 2026-09-30 · A package that runs an external program: say which binary ran, and test side effects only through seams (`external-program-seams`)
- Trigger: the ninth run (TrailerClipper 2.0.0 and `tclipper`): ffmpeg was found through PATH, a known folder or `TRAILERCLIPPER_FFMPEG`; on Windows "not found" could not be produced, since winget's Packages folder is a known folder; `tclipper --install-ffmpeg` runs winget, apt or dnf; ffmpeg prints heap addresses (`[mp3 @ 0x...]`); the template's `Run()` left stdin open, so a child that can prompt inherited it.
- Hypothesis: an external program is a fixed part of the environment, like the runtime.
- Rule: print the program's path and version per runtime and how it was found; make inputs with the program itself (lavfi `testsrc`, `sine`) and show results as ffprobe facts and listings; close every child's stdin; mask addresses with a pattern; reach a side-effect command only through the code's own seams (already installed, stdin redirected without `--yes`, no package manager on PATH) and mark the rest "not tested". The evals fail any system install (`grade-action.py`, `system_installs()`).
- Evidence: the TrailerClipperLib note and program (2026-09-30, branch wiki-2.0.0), REPORT items 3, 5 to 7 and 13; evals/grade-action.py
- Status: active · helpful 1 · harmful 0 · last_confirmed 2026-09-30

### L-147 · 2026-09-30 · A scratch .NET SDK on Linux without libicu needs invariant mode before its first call (`invariant-before-first-call`)
- Trigger: both runs' WSL Ubuntu 26.04 had no libicu; the scratch SDK's own `dotnet --info` failed fast, and nuget.md's `apt-get download libicu` route needs a host the run rules forbid.
- Hypothesis: the variable matters only to the program under test.
- Rule: export `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1` before the first `dotnet` call, say on the pages that Linux ran in invariant mode, and mark culture-dependent answers on Linux "not tested". Download the SDK and any program from the projects' own releases, check their published checksums and keep them in the run's scratch, never in the WSL home folder (an eval run left 1.3 GB in `~/wv`, T-20261001-1).
- Evidence: both REPORTs (Linux sections; cs item 10); T-20261001-1
- Status: active · helpful 2 · harmful 0 · last_confirmed 2026-09-30

### L-155 · 2026-10-11 · A tool whose job is reading public scholarly APIs is verified live, with dated output, and its long lines filled in by script (`live-public-api-dated`)
- Trigger: science-study-evaluator's wiki (an agent skill whose script reads Crossref, Unpaywall, NCBI E-utilities and Europe PMC). L-122 `sample-content-not-live` says never request the real service, but a fixture would show invented records for a tool whose output is the database's record, and these APIs are public and meant for scripted use (polite pools, contact email). Pages also needed long author and abstract lines byte-exact.
- Hypothesis: L-122 protects a maintainer's quota and a third party's terms; neither applies to open scholarly APIs at a few dozen requests. Hand-copying 300-character lines into pages is where `outputs` failures come from.
- Rule: for a tool built to read open public APIs, run the verify program live at a low request count, say on Home that every output is from a dated live run and that changed records print differently, and record the deviation in the note. Write pages with `{{CASE:name}}` placeholders and fill them from the saved output by script. Keep L-122 for any service with quotas, accounts or terms against scripted use.
- Evidence: science-study-evaluator ai-docs/notes/2026-10-11-github-wiki.md (about 30 live requests; `outputs` 39 checked, 0 missing on the first fill)
- Scope: skill
- Status: merged into L-160 `live-public-sources` (C-20261115-1, 2026-11-15 consolidation: same lesson, live verification against keyless public APIs); was active · helpful 1 · harmful 0 · last_confirmed 2026-10-11

Related: builds on [Learnings: wikiwright](LEARNINGS.md); see also [Changelog: wikiwright](CHANGELOG.md)
