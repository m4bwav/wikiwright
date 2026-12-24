# What the checks cover

The four commands of SKILL.md, Step 6, what each one proves and how to exempt a block.

Contents: [check](#check) · [commands](#commands) · [outputs](#outputs) · [snippets](#snippets) · [the prose checker](#the-prose-checker)

## check

`check` must exit 0. It covers page links and anchors, embedded images, wikilinks, table rows that lose their last cells (a pipe inside a cell needs a backslash before it, in backticks too), CRLF, `<BS>` leftovers, sidebar and footer, unclosed fences and attribution (`--partial` for a draft of a few pages without sidebar and footer).

## commands

`commands` is for a tool with a command line: it fails on a command or option the tool no longer has, names the commands no page mentions, and with `--write` saves the tool's own help as `Command-List.md` ([page-sets-cli.md](page-sets-cli.md#the-command-list)).

## outputs

`outputs` must exit 0: every block a page presents as output, and every `//=>` value, must be in the saved output; tag output fences `text`, since pages with code blocks and no output it recognises fail (L-136 `zero-checked-passes`). A `note:` line names data blocks (`json`, `csv`...) it did not read as output: put `<!-- outputs: check -->` before each one that is (L-178 `unread-blocks-named`). Give it the oldest Node's output too; a block true on some Node lines only gets `<!-- outputs: node>=22 -->` before it. How it tells output from input, and its other markers (`skip`, `check`), are in [references/page-sets.md](page-sets.md) ("How `wikiwright.py outputs` reads a page"); values in comments on NuGet pages, in [references/nuget.md](nuget.md) ("How the pages show output").

## snippets

`snippets` must exit 0: every code block is in the program as the page shows it (both templates hold each one as text they run), or marked `<!-- snippets: skip (reason) -->`; act on its note about input data no program holds. An npm script saved before 0.7.1 runs its cases as its own code: move each into a `snippet()` when the wiki is next updated.

## The prose checker

The prose checker must report 0 strong findings; judge weak ones (quoted error messages are fine).

Related: builds on [../SKILL.md](../SKILL.md); see also [page-sets.md](page-sets.md), [page-sets-cli.md](page-sets-cli.md), [nuget.md](nuget.md).
