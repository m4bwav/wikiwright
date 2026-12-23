---
name: wikiwright
description: "Write or update a repository's GitHub wiki from the repository and its registry: survey the README, changelog, source, tests, issues and registry data, verify every example against the published package (npm or NuGet), write the page set for the repository's kind (Home, Getting started, API reference, behaviour, errors, Recipes, Commands, Versions and upgrading, FAQ, Development) with a sidebar and footer, push the .wiki.git repository and check every page is live. Use whenever the user asks to write, fill out, generate, create or update a wiki for a repo or package ('write a wiki for this repo', 'fill out the GitHub wiki', 'update the wiki for 2.4.0', 'wiki pages for my library', 'the wiki is empty'), a task adds even one wiki page, or a package-modernize run reaches its wiki step. Also for 'refresh wikiwright' and 'is wikiwright stale'. Not for the README alone, a docs site (GitHub Pages, Docusaurus), an Obsidian vault (obsidian-notes) or ai-docs (everlast)."
metadata:
  version: "1.8.0"
---

# wikiwright

Writes a GitHub wiki that says what the README cannot: the exact behaviour, every error, recipes, the upgrade path from each old version, answers to the questions people ask, and how the project is built, with every example's output produced by the published package. Then it publishes the wiki and records how to update it at the next release. The runs it was built from are listed in [references/page-sets.md](references/page-sets.md).

`WW` below means `python "<this folder>/scripts/wikiwright.py"` (`python3` on macOS and Linux; standard library only).

## Step 0: freshness and the overlay

Read `evergreen.json` next to this file. If `contradiction` is set or today is on or after `next_due`, say so in one line, do the task, then refresh (`evergreen-refresh`) in the same session. If `tests.failing` is non-empty, say so in one line and run `evergreen-tune` after the task.

Then look for the maintainer's private overlay: the file named by `WIKIWRIGHT_OVERLAY`, else `~/.wikiwright/OVERLAY.md` (open it with the Read tool at its full path; the folder is often a junction, which globbing skips). It holds identities, where clones live and a list of wikis done and owed; it wins over the defaults here. Without one, the defaults stand.

## Two modes

- **A new wiki**, where the repository has none or only GitHub's placeholder: Steps 1 to 8.
- **An update** ("update the wiki for 2.4.0"), where the wiki exists and the repository's `ai-docs/notes/*-github-wiki.md` says how it was made: open [references/updating.md](references/updating.md) now and follow it. In short: pull the wiki, read the changelog since the version in its footer, set the new version in the saved verification program (no new scaffold), run it, and let `WW diffout <saved output> <new output>` name every page to fix; then Steps 6 to 8. A draft-only request and the hand-over from package-modernize are on that page too.

Open a reference when its step sends you there, not before.

## Step 1: preflight (first, before any writing)

```
WW preflight OWNER/REPO --enable --clone <clone>.wiki
```

Run it even for a draft of one page, and even when the overlay calls the wiki done: the list is a record, ls-remote is the state. Its answers:

- `no-wiki-repo`: GitHub makes the wiki repository only when someone saves a first page in the web UI. Save it yourself with a browser tool in the maintainer's signed-in browser (`https://github.com/OWNER/REPO/wiki/_new`, title `Home`, one line), then run preflight again. Ask for that click only when you have no such tool or meet a sign-in: **in your first message**, with the URL, and carry on with Steps 2 to 6.
- `has-pages`: someone wrote pages already. Read them all and update in place.
- A remote on Gitea, Forgejo, GitLab or Azure DevOps: read [references/hosts.md](references/hosts.md) before writing.

The other states, the working copy and the push: [references/publishing.md](references/publishing.md).

## Step 2: survey

Read, in the clone: README, CHANGELOG, AGENTS.md and CLAUDE.md, `ai-docs/` (HANDOFF, notes, decisions, plans), every source file of the public surface, the tests (they state the behaviour precisely), the CI workflows (the matrix is the support claim), `package.json` or the project file. From GitHub: releases and tags (`gh release list`, `git tag`), issues and pull requests open and closed (`gh issue list --state all`, `gh pr list --state all`): the questions people asked become FAQ entries. From the registry: versions with dates, downloads, the published package's files and metadata, its dependency tree. Start with `WW registry NAME` (one fact per line in place of the raw JSON); the other commands are in the registry's core reference, which every run reads: [references/npm.md](references/npm.md) or [references/nuget.md](references/nuget.md). Read the published package itself, since it can differ from the repository.

Keep two lists from here to the end, because they are half of what the run is worth: **facts the README does not state**, and **places where the shipped docs are wrong** ([examples](references/writing-pages.md#the-two-lists-of-a-run)).

## Step 3: choose the page set

| the repository | its set |
|---|---|
| a library (npm, NuGet) | [references/page-sets.md](references/page-sets.md) |
| with a command line, or a command-line tool | add [references/page-sets-cli.md](references/page-sets-cli.md) |
| with seeded or deterministic output | add [references/page-sets-seeded.md](references/page-sets-seeded.md) |
| a plugin of agent skills, or a tool released only on GitHub | [references/plugin-cli.md](references/plugin-cli.md) |
| an application or a monorepo | no tested set: say so, use the fallback in page-sets.md, record the lessons |

Add a performance or data-source page only when there is a benchmark or embedded data to describe.

## Step 4: verify every example against the published package

Before an example goes on a page, run it against the **published** version, installed from the registry into a scratch folder outside the repository, never against the working tree: the wiki documents what users install. Start with the helper, which writes the program cut to what the survey found:

```
WW scaffold npm PACKAGE VERSION [--bin] [--requests] [--by-host] [--files] [--golden OLD_VERSION]
WW scaffold nuget ID VERSION --namespace NS --type T [--children net48,net8.0] [--requests] [--fsharp] [--tool ID:COMMAND]
```

Read [references/verify-examples.md](references/verify-examples.md) before you fill it in, and of these only what the package calls for:

| the package | npm | NuGet |
|---|---|---|
| makes requests | [npm-requests.md](references/npm-requests.md) | [nuget-requests.md](references/nuget-requests.md) |
| writes files | [npm-files.md](references/npm-files.md) | [programs-and-media.md](references/programs-and-media.md) |
| runs another program, or makes media | [programs-and-media.md](references/programs-and-media.md) | the same |
| depends on time or on state that outlives a call | [time-and-state.md](references/time-and-state.md) | the same |
| has recordings of old versions | [golden-captures.md](references/golden-captures.md) | the same |

For every package:

- One labelled case per example, holding the page's code as the page shows it. Paste outputs exactly as printed.
- Never request the real service and never touch the user's files: a local fixture server, a fresh scratch copy.
- A runtime, system or package manager that did not run is "not tested" on the page.
- For Versions and upgrading, install each old major and run the same cases.
- Save the program as `ai-docs/notes/<date>-wiki-verify.<ext>` and its output beside it as `<date>-wiki-verify.out.txt`: the next update runs it again and compares.

## Step 5: write the pages

Say on each page only what the survey or the verification showed, and put the facts the README lacks where a reader looks for them: edge cases and errors on their page, questions from issues in the FAQ, the upgrade path in Versions and upgrading.

Conventions (full list in [references/page-sets.md](references/page-sets.md)):

- File names hyphenated with a capital per word (`Getting-Started.md`).
- Sentence-case headings, and no first heading that repeats the page title: the host already prints the file name above the page (L-139 `title-printed-once`).
- Links as `[Recipes](Recipes)`: no wikilinks, no `.md`.
- Input and output in paired code blocks, with real output only. A value shown in a code comment is quoted (`// "Marguerita"`) or written `// => value`; a command right after a code block gets its fence tag (```sh), or `outputs` reads it as that block's output.
- The version that introduced each member in the API reference.
- "Not tested" where nothing ran.
- LF line endings.
- No AI attribution in pages or commits.

Start the sidebar and footer from [templates/pages/](templates/pages/); the footer names the version and today's date. Write prose with the everwrite skill when it is installed: every page is read by people.

Read [references/writing-pages.md](references/writing-pages.md) first when a page has audio, video or a gallery, when it passes 250 lines or 15 pictures, when the user must install something (Setup pages), or when your file tool mangles backslashes (`<BS>`, `WW unbs`).

## Step 6: check

First reread every page once with one question per sentence: which script output, source line, changelog entry or registry answer says this? Cut or rewrite every sentence with no answer. The first npm run caught three inferred claims this way (L-009 `claims-audit`).

```
WW check <wiki dir> --version X
WW outputs <wiki dir> <the saved wiki-verify.out.txt> [--address '' when the pages show real host names]
WW snippets <wiki dir> <the saved wiki-verify program>
WW commands <wiki dir> --write --version X -- <how the tool is started, e.g. python scripts/tool.py>
python <everwrite>/scripts/tells.py <wiki dir>/*.md
```

`check`, `outputs` and `snippets` must exit 0, and the prose checker must report 0 strong findings. `commands` is for a tool with a command line: it names the commands the wiki has missed and writes the command list. What each one covers, and the markers for a block that cannot pass: [references/checks.md](references/checks.md).

## Step 7: publish

Run preflight again if it was `no-wiki-repo`. Commit in the wiki working copy (the message names the version and the pages) and `git push`. The hook that preflight installed runs `check --partial` first; never bypass it with `--no-verify`. Then:

```
WW live OWNER/REPO <wiki dir>
```

Every page, anchor and picture must be there; rerun once after a few seconds before calling a failure. More: [references/publishing.md](references/publishing.md#push-and-check).

## Step 8: record

In the repository, write `ai-docs/notes/<date>-github-wiki.md` from [templates/wiki-note.template.md](templates/wiki-note.template.md), next to the verification program and its output; add a line to `ai-docs/HANDOFF.md` and a log entry; commit and push. Leave the README and CHANGELOG as they are unless asked: list their mistakes for the maintainer. When the overlay keeps a list of wikis, move this repository to done. Details: [references/updating.md](references/updating.md#the-record).

## Output

One message at the end: the wiki URL and commit, the page list, the live check line, the facts the README lacks (short), the inaccuracies found in the shipped docs (numbered, with where), and anything not tested. At a stop (the first-page click): what is needed, the URL, and what continues meanwhile.

## While working: capture learnings

If the user corrects you, the same error happens twice, a workaround is found, or an environment fact is discovered, write it to [LEARNINGS.md](LEARNINGS.md) now (when the request forbids editing the skill, list it in the report instead), and wherever an ID is cited add a two-to-four-word code name after it, for example L-001 `backslash-placeholder`. Check existing entries first: add, update, retire, or nothing. A lesson about a registry goes into its reference with the date. If a learning proves a claim above wrong, fix it here, log it in [CHANGELOG.md](CHANGELOG.md), and set `contradiction` in `evergreen.json`.

## Maintenance

Evergreen unit, tier `fast`: state in `evergreen.json`, findings in [RESEARCH.md](RESEARCH.md), changes in [CHANGELOG.md](CHANGELOG.md), lessons in [LEARNINGS.md](LEARNINGS.md), runs in [TESTS.md](TESTS.md), cases in `evals/evals.json`. How to refresh, test and tune it: [MAINTENANCE.md](MAINTENANCE.md). Each run of the skill is also a test of it: what it got wrong goes to LEARNINGS.md the same day.
