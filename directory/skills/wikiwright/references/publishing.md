# Publishing a GitHub wiki

How the wiki repository comes to exist, how the working copy is kept, and how a push is checked. Facts verified on 2026-09-28 on three repositories.

## The wiki is a git repository

Every GitHub repository with the wiki feature on can have a second repository at `https://github.com/OWNER/REPO.wiki.git`. Each page is one markdown file in its root; `_Sidebar.md` and `_Footer.md` are shown on every page. All three wikis written so far came on branch `master`, whatever the main repository uses; GitHub's docs say only pushes to the wiki's default branch go live, so push to the branch `ls-remote` reports as `HEAD`. There is no REST or GraphQL API for wiki pages (community discussions still ask for one on 2026-09-28): git is the only way in for an agent. GitHub's docs also say the repository can be cloned only once a first page exists on GitHub. Search engines index a wiki only when the repository has 500 or more stars and public editing is off, so a small package's wiki is found from the repository and registry pages, not from web search: link it from the README, and keep anything a searcher must find in the README too. A wiki has a soft limit of 5,000 files.

## Preflight states

`scripts/wikiwright.py preflight OWNER/REPO --enable --clone <dir>` reports one of:

| STATE | Meaning | What to do |
|---|---|---|
| `feature-off` | `hasWikiEnabled` is false | Rerun with `--enable` (it runs `gh repo edit OWNER/REPO --enable-wiki` and re-checks for 60 seconds). Private repositories on a free plan cannot have a wiki. |
| `no-wiki-repo` | The feature is on, but `git ls-remote` finds no repository | Save a first page at `https://github.com/OWNER/REPO/wiki/_new` with a browser tool in the maintainer's signed-in browser, then run preflight again ([below](#before-any-writing-preflight), L-170 `browser-first-page`). Nothing else can create it. Without such a tool, or at a sign-in, ask the maintainer for that click in the first message, and survey, verify and write the pages while waiting. |
| `placeholder` | One commit with only a short `Home.md` (GitHub's "Welcome to the REPO wiki!") | Clone, write the pages over it, commit and `git push`: the placeholder is an ancestor, so the push fast-forwards (get-title-at-url, 2026-09-28). A working copy started with `git init` instead needs `--force-with-lease`, which is fine while the only content is the placeholder. |
| `has-pages` | Real content exists | Read every page first. Update in place; never force-push, never delete a page without the maintainer's OK. |
| `archived` | The repository is archived | Stop and ask. |

What happened in the four runs:

- **RandomNameGeneratorLibrary.** The feature was on and there was no repository until the maintainer saved a page (placeholder commit 8543ca6, then force-pushed over).
- **JsonPrettyPrinter.** It already had a saved placeholder (3542d9a), so a normal push worked.
- **get-title-at-url.** The feature was off. A minute after `gh repo edit --enable-wiki`, `ls-remote` answered with a placeholder commit (d652d15, "Initial Home page", authored by the maintainer).
- **seeded-random-utilities.** The feature was off, and the test above settled it:
  - Preflight ran `--enable` at 19:25:33 UTC and re-checked every 5 seconds. The repository was still missing at 61 seconds.
  - The maintainer saved the first page at 19:27:28 (commit ef61124, "Initial Home page", his authorship), and ls-remote found it at 19:27:39.

**Switching the feature on does not create the wiki repository** (checked 2026-09-28). "Initial Home page" is the web UI's default message for the first save, so get-title-at-url's placeholder was a click too. Preflight still re-checks for 60 seconds after enabling, which costs a minute and would notice if GitHub ever changed this.

## Before any writing: preflight

`<clone>.wiki` is a sibling of the repository's clone (`D:\code\widget` gets `D:\code\widget.wiki`). OWNER/REPO may also be a remote URL or the clone's path. Run it even for a draft of one page, and even when the overlay lists the wiki as owed or done: the list is a record, ls-remote is the state (L-109 `record-is-not-state`).

The states and what each needs are in the table above. The one that needs a person: `no-wiki-repo`. GitHub creates the wiki repository only when someone saves a first page in the web UI; switching the feature on does not create it (tested 2026-09-28: still missing 61 seconds after `--enable`, present 11 seconds after the maintainer's save), and no API can. Make that first page yourself with browser automation, never by asking, when a browser tool is available (Claude in Chrome, the built-in browser or computer use, in the maintainer's signed-in browser): open `https://github.com/OWNER/REPO/wiki/_new`, save a page titled `Home` with a one-line body, and run preflight again; the pushed pages replace it (L-170 `browser-first-page`). Ask the maintainer for the click only when no browser tool is available or the page asks for a sign-in; then ask **in your first message**, give the `/wiki/_new` URL, and carry on with Steps 2 to 6; run preflight again before Step 7.

`has-pages` means someone wrote pages already: read them all and update in place.

Gitea, Forgejo, GitLab and Azure DevOps remotes get their own preflight (measured 2026-09-29 without an account; no real wiki published there yet): on Gitea and Forgejo a push cannot create the wiki, so `--seed` with `WIKIWRIGHT_TOKEN` or the maintainer's first page does; on GitLab the first push does. Read [references/hosts.md](hosts.md) before writing, pass `--host KIND` to `check`, and tell the user what is still unverified there.

## The working copy

Clone the wiki as a sibling of the repository's clone, named `<clone>.wiki`, so it stays outside the repository and next to it: `D:\code\widget` gets `D:\code\widget.wiki`. It is its own git repository with remote `origin` pointing at the `.wiki.git` URL. The repository's `ai-docs` note names its path. On Windows keep that path short: a clone into a folder about 200 characters deep failed with "Filename too long", one at 150 worked, and at that depth a .NET Framework test run still failed to load its assembly (L-016 `scratchpad-path-too-long`, 2026-09-28 and 29).

## Push and check

Run preflight again if it was `no-wiki-repo`. A clone made by preflight carries a pre-push hook that runs `check --partial` and refuses the push on errors; for a wiki cloned another way run `WW hook <wiki dir>` once, and again if the hook says its script is gone (L-171 `check-runs-on-push`).

Never bypass it with `--no-verify` to get a failing page out. In the wiki working copy: commit (message names the version and the pages), then `git push`.

Pages committed on top of the cloned placeholder make a plain fast-forward; `git push --force-with-lease origin master` is needed only when the working copy was started with `git init` instead of a clone (L-010 `placeholder-fast-forward`).

Wiki repositories use `master`.

Then `WW live OWNER/REPO <wiki dir>`. Every page must answer 200 (Home 301 to `/wiki`), and the sidebar and footer must render on the root.

Every `Page#anchor` link must find its heading's id on the rendered page: a slug right on one host can be wrong on another (L-135 `forgejo-slug-punctuation`; `--no-anchors` skips it).

Every picture a page embeds must be served (`--no-images` skips it).

Rerun once after a few seconds before calling a failure.

In full:

1. `python scripts/wikiwright.py check <wiki dir> --version X` exits 0.
2. The everwrite checker, when installed, reports 0 strong: `python <everwrite>/scripts/tells.py <wiki dir>/*.md`.
3. Date the release on the pages as GitHub shows it, in UTC: `gh release view vX.Y.Z --json publishedAt`. An evening release west of UTC carries the next day's date there (L-154 `release-date-utc`). Commit in the wiki working copy with a message naming the version and the pages, no AI attribution, then `git push`.
4. `python scripts/wikiwright.py live OWNER/REPO <wiki dir>`: every page answers 200 (Home answers 301 to `/wiki`; a missing page answers 302), and the sidebar and footer text appear on the wiki root. GitHub can take a few seconds after a push; rerun once before calling a failure.
5. The same `live` run checks anchors. Every link with a `#fragment` to a wiki page (`Page#anchor`, a same-page `#anchor`, and those in the sidebar and footer) must find `id="user-content-<anchor>"` on the rendered target page. `check` computes slugs; `live` reads what the host rendered, so it catches a slug rule that is wrong for the host (L-135 `forgejo-slug-punctuation`). A failure prints one line per broken link: the page, the link and the id it expected. It reuses the page fetches `live` already makes (Home's ids come from the wiki root it redirects to) and fetches a linked page outside the working copy once. On format-json-files (20 anchor links to 6 pages) and get-title-at-url (20 links to 7 pages) it added no request and no measurable time (2026-09-29). Case is ignored, as in `check`. A bare `#anchor` in the sidebar or footer has no single target page and is counted, not checked. `--no-anchors` skips the check.

   Measured on those two wikis on 2026-09-29: GitHub puts the id on the permalink after each heading (`<a id="user-content-install" class="anchor" href="#install">`), including a page's `#` title. It keeps non-ASCII letters (`...-u00e9-become-é`) and leading hyphens (`--check` gives `user-content---check`), and `slug()` matched all 166 ids.

6. It also requests every picture the pages embed. github.com answers 302 for a wiki file that exists and for one that does not; the first redirects to `https://raw.githubusercontent.com/wiki/OWNER/REPO/<file>`, which answers 200, and the second to the wiki's front page (measured 2026-12-21). So a 302 alone proves nothing, and `live` follows it. A picture pushed moments ago answered 404 for about 30 seconds (2026-12-11), so run `live` again before calling one missing. On a wiki with 83 pictures it found all 83. `--no-images` skips the check.

## Publishing from CI instead

A repository that keeps its pages in a folder (for example `wiki/`) can publish them on every push with Andrew-Chen-Wang/github-wiki-action (it also strips `.md` from links and needs `contents: write`; its README repeats that the first page must be made by hand). This skill pushes from the working copy instead, because the pages change with releases rather than commits; point the maintainer at the action when they want the pages reviewed in pull requests.

## Updating later

Pull first (`git -C <wiki dir> pull --ff-only`): someone may have edited a page in the web UI, which commits to the same repository.

Related: builds on [../SKILL.md](../SKILL.md); see also [page-sets.md](page-sets.md).
