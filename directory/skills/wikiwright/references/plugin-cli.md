# A plugin of agent skills, or a tool no registry carries

Read this when the repository is an agent skill or plugin, or a command-line tool released only on GitHub. `WW registry` and `WW scaffold` have nothing to point at there, so this page says what counts as published, which pages to write and how to verify them. First used on everwrite (2026-10-03) and confirmed on nine more plugin repositories that month; 46 plugin wikis were counted on 2026-12-21 for the page table. Steps 5 to 8 of [SKILL.md](../SKILL.md) are unchanged.

## What counts as published

Take the first of these that exists, and run the examples from it, never from the working tree:

1. The release's own asset: `gh release download vX.Y.Z -R OWNER/REPO -D <scratch>`, extracted. When the zip leaves out fixtures the examples need, take those from a depth-1 clone of the same tag.
2. No asset: the tag's source archive or a depth-1 clone of the tag. Record the tag and the commit in the note.
3. A plugin people install through a marketplace: that install route itself, into a throwaway settings folder, so the maintainer's own settings stay untouched. In Claude Code that is `claude plugin marketplace add` and `claude plugin install` with `CLAUDE_CONFIG_DIR` set to a scratch folder; for pixelwright 0.6.0 the installed copy matched `git archive v0.6.0` file for file.
4. No release at all: the repository at one pinned commit, downloaded by that commit. Say so on Home.

The footer links the release, where a package's footer links its registry page: `Download: [NAME X.Y.Z](https://github.com/OWNER/REPO/releases/tag/vX.Y.Z).` Its date is the release's UTC date ([publishing.md](publishing.md#push-and-check)).

A first run against the published copy is also a test of the release. Polywright's found `--version` printing the old number and a command that returned a broken solid, and the pages waited for the fixed release.

## Page set

| Page (file) | What it holds |
|---|---|
| Home (`Home.md`) | What it does and what it leaves to the person, the install line, one real example with its output, where the outputs come from (the real thing, or a stand-in with sample content), one line per page. |
| Getting started (`Getting-Started.md`) | Every install route that was run, with the client and its version; the first prompt or command and what comes back. |
| Install pages and Troubleshooting (`Install-Python.md`, `Troubleshooting.md`) | One page per prerequisite ([prerequisites.md](prerequisites.md)). |
| The skills (`The-Skills.md`) | Only for a plugin with several: what each one is for, prompts that start it, prompts that belong to a neighbour. |
| How the agent works (`How-The-Skill-Works.md`, or named for the subject: `How-Claims-Are-Checked.md`) | What the agent does with the skill, step by step, and where it stops to ask. |
| What the bundled tool decides (`What-The-Checker-Flags.md`, `How-Verdicts-Are-Reached.md`) | The rules behind the script's answers, each with a verified example. |
| Commands (`Commands.md`) | Every command of the bundled script: usage, options, exit codes, real transcripts ([page-sets-cli.md](page-sets-cli.md)). |
| Command list (`Command-List.md`) | Written by `WW commands --write` from the script's own help and renewed at every release ([page-sets-cli.md](page-sets-cli.md#the-command-list)). With more than about 15 commands, let Commands hold the main ones and point here for the rest. |
| Works with (`Works-with.md`) | Sibling plugins it calls or is called by, and the contract between them. |
| Recipes, Versions and upgrading, FAQ, Development | As in the [Library set](page-sets.md#library). |

Nothing is imported, so there is no API reference. All 46 wikis have Home and Getting started and none has an API reference. The FAQ is in 40, the install pages and Troubleshooting in 37, Commands in 36 and Development in 34. Versions and upgrading is in 29, Works with in 22 and Recipes in 17. Small words in a file name stay lower-case (`Versions-and-Upgrading.md`, `Works-with.md`); the counted wikis mix both spellings, and a link must match its file.

## The verification program

One program in the tool's own language holds every command and snippet the pages show as text, runs each from the published copy, and prints `$ command`, the merged output and `$ echo $?`.

- **Sections.** Print `=== label ===` before each case. `## label` also works, but a tool that prints Markdown has headings of its own and `diffout` then splits the run on them (L-166 `explicit-output-sections`).
- **Page text.** Keep each snippet and each input file (a config, a request body, a spec) as one string the program writes to disk and runs. `snippets` finds program code and data blocks inside triple-quoted strings, wherever the quotes stand, and names the data blocks no program holds.
- **Console-only pages.** `snippets` then has no program code to compare and says so; the `outputs` count is the check to read (L-153 `python-cli-console-pages`).
- **Output blocks come from the saved output.** Write a placeholder such as `{{CASE:help}}` on the page and let a script fill it; nothing is pasted by hand.
- **Prompts are not output.** A `text` block of chat prompts or slash commands gets `<!-- outputs: skip (a prompt) -->` on the line before it.
- **Masks.** Replace the scratch path, ports and timings with fixed words, so two runs can be compared.
- **Two systems.** Run it on Windows and on Linux (WSL will do), one after the other, and save both outputs. Besides path separators, this caught a folder listing whose order differed between them and changed a JSON list (madnesswright).
- **Where it runs.** Keep the clone, the program and the saved outputs in one named scratch folder that lasts across calls. A temporary folder is for one command's output: a cleanup can empty it between two steps (L-167 `persistent-replay-inputs`).
- **Stopping something.** Before ending a leftover server or run, match its command line, working folder and parent to one this run started, and stop that process id only. A run once stopped another agent's verification because the name looked right (L-168 `process-ownership-before-stop`).

## When the tool reads something that cannot go on a page

| It reads | How to run it |
|---|---|
| A service with the maintainer's key or quota | A stand-in inside the verification program. Started with an environment switch (`FW_STANDIN=<scenario>`), the program imports the published module, replaces its one network function with canned answers in the service's real shape and invented text, and calls `main()`. It also blanks every place the tool looks for a key outside the environment: registry, keychain, config files. Fetchwright's "no key" example found the real key in the Windows registry before this. Help, version and argument errors run the published script as it is. |
| The maintainer's computer (registry, a game's folders, installed programs) | A folder tree built in scratch, in the shapes the repository's tests use, with fixed file times (`os.utime`), and the tool's own override options on every command that would search. Say on Home and on the command page that the folders are stand-ins, and mark the search itself "not tested". |
| Public data without a key (Wikidata, OpenAlex, Crossref, the Wayback Machine) | The real thing, since a stand-in would say nothing true about the source: no key, a fresh home folder, the tool's own pace. Read each source's published limit and User-Agent rule first and slow down any host that answered 429. Date the outputs and say they are live. Where a source's terms forbid automated use, use sample content instead (SKILL.md Step 4, L-122 `sample-content-not-live`). |

End the program with a leak guard. It refuses to print when the home folder or the user's name appears as a path component: between two slashes or backslashes, or before a closing quote. A plain substring test fires on a GitHub owner name that happens to contain the user name (L-159 `stand-in-machine-state`).

Related: builds on [../SKILL.md](../SKILL.md) and [page-sets.md](page-sets.md); see also [page-sets-cli.md](page-sets-cli.md), [prerequisites.md](prerequisites.md), [publishing.md](publishing.md).
