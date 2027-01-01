# Updating a wiki, and the record an update needs

Update mode of SKILL.md: the wiki exists and the repository's `ai-docs/notes/*-github-wiki.md` says how it was made. `WW` is `python "<the skill's folder>/scripts/wikiwright.py"`.

Contents: [update mode](#update-mode) · [a draft only](#a-draft-only) · [the record](#the-record) · [hand-over with package-modernize](#hand-over-with-package-modernize)

## Update mode

1. Read the repository's wiki note; `git -C <wiki dir> pull --ff-only`.
2. Read the CHANGELOG entries since the oldest version any page names, not the one in the footer: a footer can be raised while the pages stay behind (L-179 `footer-proves-nothing`); survey the new version on the registry. For a tool with a command line, `WW commands <wiki dir> --version X -- <command>` lists what the wiki has missed. When there is no time for more, renew the command list (`--write`) and let the footer say which version each half describes.
3. Bump the version in the verification script, run it against the new published version (old-major folders and `OLDEST_NODE` included), and compare with the saved output: `WW diffout <saved *-wiki-verify.out.txt> <new output>` normalises line endings and ports and prints every changed, added and removed section, exiting 1 when anything differs (`--skip` for sections that print tool versions, `--save` writes the normalised new output to save over the old). Every difference is a page to fix. A clean diff proves only the cases already in the script: install every third-party package a recipe imports, and every tool a page names (a compiler, a runtime), at its current `latest`, run the recipe on each Node line the pages name, and print its versions (undici 8 broke get-title-at-url's proxy recipe while 3.0.0 stood still; its pages still named TypeScript 6 after 7 shipped; print each tool's version, since diffout sees only what the script prints, L-131 `recipe-deps-drift`). Then `WW outputs <wiki dir> <new output>` lists every page output the new run no longer prints. Save the new output over the old (`diffout --save` masks ports and local paths). A wiki with no saved output (made before 0.2.0, or by hand) is adopted first: run its program, or one written from the template, against the version the footer names, and fix every `outputs` finding by printing the page's form, correcting the page, or a `<!-- outputs: skip (reason) -->` block (L-019 `save-the-output-too`, L-104 `adopt-unsaved-wiki`).
4. Update the pages that name the version (the note lists them), Versions and upgrading, the API reference for new or changed members (with the new version as "introduced in"), and the footer's version and date.
5. Compare every count and version typed by hand on Home and in the README ("89 commands") with the tool. Fetch the tags once more before publishing: a release may have come out while you wrote.
6. Steps 6 to 8, with the note updated rather than replaced and a new log entry.

## A draft only

A draft-only request ("put the pages in ./wiki-draft/, don't push or commit"): the changed pages go to that folder, and the note, HANDOFF and log changes go beside it under `repo-draft/` with the repository's own paths. The repository and wiki clones stay untouched; test on a fresh clone (L-107 `draft-only-update`).

## The record

In the repository, write `ai-docs/notes/<date>-github-wiki.md` from [templates/wiki-note.template.md](../templates/wiki-note.template.md), next to the verification script and its saved output. It holds the pages, the working-copy path, how the wiki was published and how the examples were verified. It also lists the facts the README lacks, the numbered inaccuracies, and the update procedure with the pages that name the version.

Add a line to `ai-docs/HANDOFF.md` and a log entry (everlast: `everlast.py` or `ai-docs/log.md`), then commit and push the repository (a run told to commit and not push says so in the note and the report, and whoever pushes runs `live`).

Leave the README and CHANGELOG as they are unless asked. They ship inside the package and reach the registry page only with a release, so list the inaccuracies for the maintainer; they get fixed on request or in the next release. When the overlay keeps a list of wikis, move this repository to done.

## Hand-over with package-modernize

**Hand-over between package-modernize and wikiwright** (the same text is in both skills). A package-modernize run reaches the wiki in Phase 7: after the release is verified from the registry, or, in a retrofit without a release, against the latest published version. A wiki that exists takes wikiwright's Update mode; a hand-written wiki without a saved verification output is adopted first (run its program against the version its footer names, save the output, fix every `outputs` finding), then updated.

Versions and upgrading takes its evidence from the repository's golden recordings: `test/golden/` (npm), or `tests/Golden/` with the old versions' recordings per runtime and OS and the capture project that made them, plus compare reports in `tests/Golden/upgrade/` where a run wrote them (NuGet), each replayed or compared today, never trusted alone.

Inaccuracies the wiki finds in the shipped README or CHANGELOG go to the kickoff prompt's corrections and to HANDOFF.md for the next release. The repository's `ai-docs/notes/<date>-github-wiki.md` records the program, its saved output and the pages that name the version.

Related: builds on [../SKILL.md](../SKILL.md); see also [verify-examples.md](verify-examples.md), [publishing.md](publishing.md).
