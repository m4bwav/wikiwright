# Prerequisite pages: get a new user from nothing to a working plugin

A README line like "needs Python 3.11+" or "needs ComfyUI" stops anyone who has never installed those. Every plugin wiki carries a page set that walks a new user from a bare machine to a first working run, and every README requirement links to it.

## When this applies

Any repository whose README, SKILL.md or plugin manifest names something the user must install or run outside the plugin: a language runtime (Python, Node, .NET), a tool (Git, ffmpeg, Blender, yt-dlp), a local server (ComfyUI, Ollama, ACE-Step), a model download, a GPU driver, an account or API key, or an MCP server. Find them with:

```sh
grep -rniE "requires?|needs?|install|prerequisite|python ?3|node ?[0-9]|comfyui|ffmpeg|blender|ollama|api key|cuda|gpu" README.md skills/*/SKILL.md plugin.json .claude-plugin/ 2>/dev/null
```

Also read the scripts' imports (`import torch`, `require('sharp')`) and the shell commands they call: a dependency the README forgets is still a dependency.

## The page set

| Page | Holds |
|---|---|
| `Getting-Started.md` | The checklist: every prerequisite in install order, each a link to its page, with "skip if" lines (`python --version` prints 3.11 or later). Ends with installing the plugin itself and one first run with its expected output. |
| `Install-<Tool>.md` | One per prerequisite (`Install-Python.md`, `Install-ComfyUI.md`, `Install-Ffmpeg.md`). Template: [../templates/pages/Install-Tool.template.md](../templates/pages/Install-Tool.template.md). |
| `Troubleshooting.md` | The errors a missing or wrong prerequisite gives (`'python' is not recognized`, `No module named`, connection refused on the server port), each with its fix. Grow it from issues and from session learnings. |

Add them to `_Sidebar.md` under a **Setup** heading, first in the sidebar.

## What an install page must have

1. **Which version and why.** The exact range the plugin supports and what breaks outside it.
2. **Check first.** The command that shows whether it is already there and which version, per OS, with the output a good install prints.
3. **One section per OS.** Windows, macOS, Linux (Debian/Ubuntu; other distros "not tested" unless run). Each is numbered steps a non-programmer can follow: where to click, which box to tick ("Add python.exe to PATH" on the Windows installer), which terminal to open and how to open it.
4. **Official sources only.** Link the project's own download page or the OS package manager (winget, Homebrew, apt). Never a mirror, a third-party script, or a `curl ... | sh` line: the Claude plugin directory refuses download-and-run steps without a pinned version and checksum (wikiwright C-20261129-2), and new users cannot judge them.
5. **Verify.** The command to run after install and its expected output. Tell the user to open a new terminal first when PATH changed.
6. **Common failures** for that tool and OS, or a link to the matching Troubleshooting entry.
7. **Hardware** when it matters (ComfyUI, local models): GPU, VRAM, disk space, and what to do without them (CPU mode, a smaller model, a remote host), stated as measured or marked "not tested".
8. **Footer** with the date checked: install steps rot faster than APIs.

## Verifying the steps

Run each OS section you can on a real or clean machine (a Windows Sandbox, a fresh VM, a container for Linux) and paste real output. A section you could not run says so at its top: "Not tested on macOS; written from the official guide at <link>, read <date>." Never invent output.

## README link-up

Every requirement in the README links to its page: `Python 3.11 or later ([how to install](https://github.com/OWNER/REPO/wiki/Install-Python))`. The README's install section opens with one line: "New to this? Start with [Getting started](https://github.com/OWNER/REPO/wiki/Getting-Started)."

## Shared tools across repos

Python, Git, Node and ComfyUI recur across many plugins. Write the page once per repo from the same template so each wiki stands alone (users arrive from one plugin), but copy the tested steps from the newest existing page rather than writing them afresh, and keep a canonical copy list in the rollout notes so a fix in one page reaches the others.

## Upkeep

On each wiki update (Step "Updating"), recheck every Install page's version range against the README and re-run the check-first commands; refresh the official links. A requirement added to the README without a page is a gap to fix in the same update.
