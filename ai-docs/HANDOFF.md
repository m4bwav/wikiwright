# Handoff

Updated 2026-12-23. See [INDEX.md](INDEX.md) and [log/](log/README.md).

## Current work

1.8.0: SKILL.md is a short guide (under 13,000 bytes, a test checks it); the details of each step are on the reference page the step names, update mode is [updating.md](../skills/wikiwright/references/updating.md). The eval suite was not run after the split, only one planning prompt (T-20261223-1).

1.7.2: `commands` without `--version` accepts a saved list under the version it names, and `releasecheck` reads the root `plugin.json` too. 1.7.1: `commands` also reads the command list in a tool's own description. In 1.7.0: `commands` compares a wiki with the tool's own help and writes the full command list as a page of its own
(L-177 `wikis-fall-behind-by-omission`, [page-sets-cli.md](../skills/wikiwright/references/page-sets-cli.md)). Before it, 1.6.0: `check` fails a table row that has more cells than the header, because the page drops the rest
(L-176 `pipe-in-code-cuts-the-row`). In 1.5.0: `check` and `live` cover the pictures a page embeds, `snippets` reads triple-quoted strings and names input
data no program holds, `outputs` keeps the colon rule inside its sentence, and the pre-push hook survives a deleted
worktree. New reference: [plugin-cli.md](../skills/wikiwright/references/plugin-cli.md), for plugins and tools that no
registry carries. LEARNINGS.md was consolidated from 61 entries to one. Details are in the
[changelog](../skills/wikiwright/CHANGELOG.md), C-20261222-1 to 3, C-20261221-1 to 3.

## Next single action

Nothing owed. Research is next due 2027-01-07. No registry publishing is authorized.

## Still deferred

- `commands` has no action case in the eval suite: the cases there work on a library, and this verb needs a tool with a
  command line.
- A verification-program scaffold for a Python command line (L-153): plugin-cli.md says how to write one by hand, and
  every plugin wiki so far has a saved program to start from.
- Gates for prose claims and hand-copied tables: only Step 6's reread catches them.
- `scaffold nuget --requests` still writes a large file (the 0.9.0 entry in [log/ARCHIVE.md](log/ARCHIVE.md)).
- Page sets for an application or a monorepo, and measured GitLab and Azure DevOps anchors.
- The eval suite's action cases were last run on 2026-10-01 (T-20261001-1) and the trigger cases on 2026-12-19. Step 1 has
  changed since the first of those (the first page is made in the browser), so the next refresh should run them again.

Related: [../skills/wikiwright/CHANGELOG.md](../skills/wikiwright/CHANGELOG.md),
[../skills/wikiwright/TESTS.md](../skills/wikiwright/TESTS.md).
