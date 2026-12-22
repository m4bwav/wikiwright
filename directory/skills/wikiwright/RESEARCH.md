# Research: wikiwright

Findings that back [SKILL.md](SKILL.md). Changes they caused are logged in [CHANGELOG.md](CHANGELOG.md); procedural lessons live in [LEARNINGS.md](LEARNINGS.md); test runs and their evidence in [TESTS.md](TESTS.md); schedule and state in `evergreen.json`. Protocol: MAINTENANCE.md.

Topic: GitHub wiki mechanics and documentation verified against published packages. Tier `fast`.
Last refresh 2026-10-26; scheduling is recorded in evergreen.json.

## Refresh 2026-10-26

### R-20261222-1 · 2026-12-22 · How GitHub cuts a table row into cells
- Summary: the GitHub Flavored Markdown spec (0.29-gfm, section 4.10) wants a pipe inside a cell escaped, inside other inline spans too (example 200), fills a short row with empty cells and ignores the cells past the header's count (example 204). GitHub's renderer does the same. In 32 public wikis (274 pages with a table, 470 tables, 4,148 rows) one row lost cells, and it is the one `check` reports. With the backslash taken out of the escaped pipes on those pages, 20 more rows were cut; `check` reported each of them and no other. On 106 documentation pages of five public repositories that do hold such rows, GitHub cut 208 rows, the same 208 that `check` reports, and none of the other 4,552.
- Not checked: GitLab, Gitea, Forgejo and Azure DevOps. `check` applies the rule there too, because an escaped pipe is right on every host that follows the spec.
- Track: subject
- Sources: https://github.github.com/gfm/#tables-extension-, GitHub's markdown API (POST /markdown)
- Magnitude: 0.3
- Applied: C-20261222-1

### R-20261218-1 · 2026-12-18 · Quiet check
- Summary: GitHub changelog 2026-11-15 to 2026-12-18 has no wiki or Markdown-rendering entry (github.blog/changelog now redirects to blog.github.com/changelog). Tooling: no skill or MCP server for writing a repository's own GitHub wiki found; results are GitHub MCP wrappers and DeepWiki/CodeWiki readers of generated docs (unchanged). Practice: nothing new. Testing: nothing new.
- Track: subject, tooling, practice, testing
- Sources: https://blog.github.com/changelog/
- Magnitude: 0
- Applied: none

### R-20261026-1: wiki mechanics and verification tools rechecked

- Subject: GitHub still documents an initial page before cloning, a separate wiki repository and publication
  from its default branch. The 500-star indexing condition and 5,000-file soft limit remain documented.
- Tooling: github-wiki-action still syncs a folder, requires a manually created initial page and supports
  clone-based pushes. Its upstream repository was last pushed 2026-07-11. No adoption needed.
  repo-wiki-agent-skills is another source-oriented option; its last push was 2026-02-26.
- Practice: the search found no verified new practitioner evidence since the last check that changes this
  workflow. Claims of recent changes in search summaries were not used without primary-source confirmation.
- Testing: MarkdownSnippets still extracts snippets from source and can use compiled or tested code.
  This does not establish verification against a released registry package. No replacement adopted.
- Sources fetched 2026-10-26:
  https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages,
  https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis,
  https://github.com/Andrew-Chen-Wang/github-wiki-action,
  https://github.com/SimonCropp/MarkdownSnippets.
- Magnitude: 0.15. Four search tracks, four primary pages and repository metadata checked. No new wiki API
  was established by this check; absence from search alone is not proof of API absence.
- Applied: C-20261026-1. Existing publishing guidance retained; transcript improvements come from local runs.

## Current understanding

- A GitHub wiki is a separate git repository, `OWNER/REPO.wiki.git`, one markdown file per page, with `_Sidebar.md` and `_Footer.md` shown on every page. Only pushes to its default branch go live (GitHub Docs, "Adding or editing wiki pages"); all three wikis seen so far use `master`. Confidence: high.
- There is no REST or GraphQL API for wiki pages, rechecked 2026-10-11 (REST docs version 2026-03-10; the only wiki field is `has_wiki`; no changelog entry since); community discussions (#153222, #169854, #102891) still ask for one. Git is the only route for an agent. Confidence: high (R-20260928-1).
- The wiki repository exists only after a first page is saved in the web UI: GitHub Docs ("once you've created an initial page on GitHub, you can clone"), Andrew-Chen-Wang/github-wiki-action's README ("You must create a dummy page manually!") and the RandomNameGeneratorLibrary run agree. Switching the feature on does not create it (tested 2026-09-28 on seeded-random-utilities: `gh repo edit --enable-wiki` at 19:25:33 UTC, `git ls-remote` every 5 seconds still "Repository not found" at 61 seconds; the maintainer's first-page save at 19:27:28 made commit ef61124 "Initial Home page", seen by ls-remote at 19:27:39). get-title-at-url's placeholder d652d15 has the same message, the web UI's default, so it was a click too. Confidence: high.
- Page URLs are case-insensitive; a missing page answers 302, Home answers 301 to `/wiki`; the wiki root's HTML carries the sidebar in `wiki-rightbar` and the footer in `#wiki-footer`. Titles may not contain the characters backslash, `/ : * ? " < > |`. Confidence: high (probed 2026-09-28; GitHub Docs).
- No existing skill, plugin or tool publishes to a GitHub wiki and verifies examples against the published package. Code-to-wiki generators (CodeWiki, ACL 2026 Findings, 1.8k stars, 2.0 adds incremental updates and an MCP server; Devin's DeepWiki; deepwiki-open; OpenDeepWiki) write architecture docs from source and run no examples. github-wiki-action and spenserblack/actions-wiki publish a folder to the wiki from CI. Confidence: medium (search-based, R-20260928-1).
- Checking doc examples: markdown-doctest (JS fences), anko/txm (output annotations, any language), SimonCropp/MarkdownSnippets 28.5.0 (.NET snippets pulled from compiled code), lychee (links); among agent skills, google/adk-python `adk-verify-snippets` runs Python blocks and elastic `docs-validate-code-samples` only lints them. None installs the published version from the registry, which is the check this skill adds. Confidence: medium.
- Search engines index a GitHub wiki only when the repository has 500 or more stars and public editing is off; a wiki has a soft limit of 5,000 files. Small packages' wiki pages therefore do not show up in web search, while the README and GitHub Pages do (GitHub Docs, "About wikis", read 2026-10-11). Confidence: high (R-20261011-1).
- .NET 10 file-based apps enable native AOT by default, so reflection-based System.Text.Json needs `#:property PublishAot=false` (learn.microsoft.com/dotnet/core/sdk/file-based-apps). Confidence: high (seen in use 2026-09-28).
- npm's downloads range API moves any start older than 18 months up to 18 months ago, silently (checked 2026-09-28). Confidence: high.

## Open questions

- Answered 2026-09-28: `gh repo edit --enable-wiki` does not create the wiki repository by itself; get-title-at-url's placeholder d652d15 was a first-page save (see Current understanding).
- Does a wiki whose default branch is not `master` exist in practice, and does it render pushes to it?
- Page sets for an application, a monorepo and a command-line tool are untested. Answered 2026-09-29 without an account (R-20260929-1): a push creates a GitLab wiki (local CE) but never a Gitea or Forgejo one (the API's `wiki/new` does), and new wikis there use `main`. Still open, since it needs an account: the branch of a new Azure DevOps wiki (the one public sample is on `wikiMaster`), its link forms, and a real publish on any of the four hosts.

## Search plan

Four tracks; every refresh runs at least one query on each (scope each to the period since the last refresh; add the year). Protocol §4 explains the tracks and how tooling, practice and testing findings are judged.

Subject (the goal and the latest thinking on reaching it):

- Fetch `blog.github.com/changelog/` directly (github.blog/changelog redirects there since 2026-12) and scan the entries since the last check (a plain "changelog wiki" search is noise)
- `site:docs.github.com wiki` (About wikis; Adding or editing wiki pages; Creating a footer or sidebar; Changing access permissions) and `site:github.blog/changelog wiki <year>`
- `gh api` search of community discussions for "wiki api" (the discussion pages 404 without authentication)
- `"file-based apps" dotnet PublishAot site:learn.microsoft.com` and npm registry API changes (`api.npmjs.org downloads` docs)

Tooling (skills, plugins, MCP servers, scripts, knowledge graphs built for this subject):

- `path:SKILL.md "github wiki"` on GitHub code search (plain "wiki" returns personal LLM-wiki skills), sorted by recently updated; skills.sh's search page for install counts
- `https://registry.modelcontextprotocol.io/v0/servers?search=github wiki`; fallback `"github wiki" mcp server site:glama.ai OR site:pulsemcp.com`
- `"github wiki" skill OR plugin OR "mcp server" <year> site:github.com`
- Most used: skills.sh weekly and 24-hour installs for `github wiki` (never all-time; exclude meta and installer skills); `anthropics/claude-plugins-official` and `claude-plugins-community` searched for `github wiki` (record the tier)
- Practitioner test on every candidate: commit in the last 90 days, issues answered, no bundled `*.test.*` or `conftest.py` from an unknown author, author has other work in the area, ships `evals/` or paired results; `path:SKILL.md "github wiki" evals OR benchmark`
- Provenance tiebreaker: which model and reasoning setting wrote each candidate (`evals.json` / frontmatter `model`, README or changelog credit, commit messages); prefer the latest frontier model at its highest reasoning setting, read over inferred
- Supersession sweep: `"github wiki" skill deprecated OR superseded OR archived <year>`; archive flag on every tool already listed here

Most discussed and the converged thinking (comment volume over points; what the most-used and most-discussed sources agree on becomes a claim in Current understanding):

- `hn.algolia.com/api/v1/search_by_date?query=github wiki` and `site:reddit.com/r/ClaudeAI OR r/ClaudeCode "github wiki" <month>`
- OpenAlex `works?search=github wiki agent&sort=cited_by_count:desc&filter=from_publication_date:<last check>`; the two most-cited through Semantic Scholar

Practice (how others use AI agents on this goal, and everything in between):

- `"how I use" OR "my workflow" "github wiki" "claude code" OR codex OR cursor <year>`
- `site:arxiv.org "github wiki" agent "case study" OR empirical OR telemetry <year>`
- `"github wiki" site:simonwillison.net OR site:latent.space OR site:anthropic.com/engineering <year>`; hn.algolia.com `"github wiki" agent` sorted by date

Testing (how work on this subject is verified, and how skills for it are tuned):

- `site:skills.sh verify snippets` (snippet-running skills, R-20261011-2)
- `"github wiki" verify OR validate OR "smoke test" OR checker agent <year>` (what evidence shows the job was done)
- `path:SKILL.md "github wiki" test OR eval OR evals` on GitHub; `"github wiki" evals OR "eval suite" OR regression "agent skill" <year>`
- `site:arxiv.org "github wiki" agent evaluation OR benchmark <year>`; promptfoo, Inspect or DeepEval docs for assertion types that fit this subject

Best sources (primary first): docs.github.com wiki pages; github.blog changelog month pages; the github-wiki-action README and issues; FSoft-AI4Code/CodeWiki; learn.microsoft.com file-based apps; the npm registry API docs. Sources that proved noisy: claudecodeguides and getclaudeskills SEO guides; "wiki skill" searches without "github".

## Findings log

Newest first. One entry per material finding; a quiet refresh gets one entry saying so. `Track` is subject, tooling, practice, or testing.

### R-20261011-1 · 2026-10-11 · Wikis under 500 stars are not indexed by search engines; 5,000-file soft limit
- Summary: GitHub Docs "About wikis" says search engines index only wikis of repositories with 500 or more stars whose public editing is off, and gives a soft limit of 5,000 files per wiki past which pages can become unreachable. Most packages this skill writes for are far below 500 stars, so their wiki serves readers who arrive from the repository or the registry page, not from web search.
- Track: subject
- Sources: https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis (read 2026-10-11)
- Magnitude: 0.15 (new caveat, no default changed)
- Applied: C-20261011-1 (references/publishing.md "The wiki is a git repository")

### R-20261011-2 · 2026-10-11 · Quiet otherwise: still no wiki API; version and status updates
- Summary: the GitHub changelog for 2026-10-01 to 10-10 has 37 entries and none about wikis; the two npm items (unvalidated trusted-publishing configurations expire; staged publishing can create new packages) concern publishing, which this skill does not do. MarkdownSnippets is at 28.5.0. CodeWiki 2.0 adds incremental updates and an MCP server but still neither publishes to a .wiki.git nor runs examples; OpenDeepWiki and deepwiki-open are quiet. Tooling: the MCP registry's 30 "wiki" servers are MediaWiki, Wikipedia or hosted agent wikis; no GitHub-wiki skill on skills.sh; github-wiki-action unchanged. Testing: snippet-running agent skills exist for Python (`adk-verify-snippets`, 53 installs) and as a linter (elastic `docs-validate-code-samples`); none installs from npm or NuGet. Practice: nothing new. nuget.org API keys created before 2026-08-17 expire on 2026-11-01, which affects releases, not this skill's anonymous reads.
- Track: subject, tooling, practice, testing
- Sources: https://github.blog/changelog/, https://github.com/orgs/community/discussions/102891, https://github.com/SimonCropp/MarkdownSnippets/releases, https://github.com/FSoft-AI4Code/CodeWiki, https://www.skills.sh/google/adk-python/adk-verify-snippets, https://registry.modelcontextprotocol.io/v0/servers?search=wiki, https://devblogs.microsoft.com/dotnet/strengthening-nuget-supply-chain-security-reducing-api-key-lifetime/
- Magnitude: 0.1
- Applied: RESEARCH.md only (Current understanding; Search plan)

### R-20260929-2 · 2026-09-29 · The first real wiki on another host: format-json-files on a local Forgejo 16.0.5
- Summary: a subagent set up Forgejo 16.0.5 in WSL (SQLite, offline, a local admin and token; about a minute), made an empty public repository, and ran the skill's route: `preflight` said `no-wiki-repo`, `--seed` answered 201 and left one commit on `main`, the ten pages with sidebar and footer went on top as a fast-forward, `check --host forgejo` and `live` passed (10 pages, sidebar 13 of 13 probes, footer 1 of 1). Compared with the same pages on GitHub:
  - Heading anchors: Forgejo turns each run of punctuation and spaces into one hyphen and trims the ends, where GitHub drops punctuation (`1.0.6` as `1-0-6` against `106`, `--check` as `check`). 18 of 108 ids differed, and one link (`#the-recording-of-106-replayed`) was broken on Forgejo while `check --host forgejo` passed it: its slug only collapsed hyphens.
  - `_Sidebar` and `_Footer` are pages of their own (200, in the page list and API); Forgejo adds a table of contents of each page's headings; `/wiki/Home` answers 200 where GitHub redirects; paths are case-sensitive; a missing page is 303 to the page list.
  - The same: code blocks (125 of 125 identical text), titles from file names, heading and table counts, links between pages.
- Track: subject, tooling
- Sources: the local instance (codeberg.org/forgejo/forgejo/releases v16.0.5); https://github.com/m4bwav/format-json-files/wiki, read anonymously; evidence kept in the session's scratch folder (35 HTML pages, compare.txt)
- Magnitude: 0.3 (one claim corrected: Forgejo's anchors; the rest of hosts.md's Forgejo rows confirmed with real pages)
- Applied: C-20260929-9 (scripts/wikiwright.py `slug()` for Forgejo, 99 of 99 ids; references/hosts.md; L-135)

### R-20260929-1 · 2026-09-29 · Other hosts measured without an account: Gitea, Forgejo, GitLab, Azure DevOps
- Summary: two subagents measured every docs-only claim in references/hosts.md. **Gitea 1.27.3** (Windows binary) and **Forgejo 16.0.5** (Linux binary in WSL) ran locally with a local admin user.
  - Neither has a wiki repository before a first page, and a push is refused on `main` and `master`. `POST /api/v1/repos/{o}/{r}/wiki/new` with a token creates the wiki; after that git works.
  - New wikis are on `main`. `_Sidebar.md` and `_Footer.md` render and are not hidden (Forgejo's docs say they are).
  - A missing page answers 303 to `?action=_pages`; every URL answers 200 before a first page.
  - Links: `[[...]]`, `./Page` and `Page.md` resolve. Forgejo collapses repeated hyphens in anchors.
  - The page API answers anonymously for public repositories. Codeberg (`dnkl/foot`, `master`) matched.
  **GitLab**, from anonymous gitlab.com reads and a local **GitLab CE 19.4.1**:
  - `.wiki.git` works, and a push creates a never-used wiki. New wikis are on `main`, older gitlab.com ones on `master`.
  - Anonymous project JSON has no wiki fields. The sidebar needs `_sidebar.md`, and a bare link resolves from the wiki root.
  - A first page made through the API adds `.gitlab/redirects.yml`. Slugs are case-insensitive, and page HTML is rendered client-side.
  **Azure DevOps**, anonymous reads of public projects:
  - The project wiki is the hidden repository `PROJECT.wiki`, on `wikiMaster` in the one sample. `count: 0` means no wiki; `.order` files exist; page GETs carry an ETag.
  - Private and missing projects both answer 302 to sign-in. Creating and editing need an account and stay unverified.
  The new `preflight`, `check --host` and `live` then ran against the local instances (no-wiki-repo, has-pages, `--seed` answering 201), Codeberg, gitlab.com and Azure DevOps; every result matched the measurements. Raw evidence stayed in the session's scratch folder; the tests carry the status codes as fixtures.
- Track: subject, tooling
- Sources: local instances (dl.gitea.com/gitea/1.27.3, codeberg.org/forgejo/forgejo/releases v16.0.5, packages.gitlab.com gitlab-ce 19.4.1); anonymous reads of codeberg.org/dnkl/foot, gitlab.com/gitlab-org/gitlab-runner, gitlab.com/Remmina/Remmina, gitlab.com/graphviz/graphviz, gitlab.com/wireshark/wireshark, dev.azure.com/powershell/PowerShell, dev.azure.com/dnceng-public/public
- Magnitude: 0.6 (every other-host claim now measured or marked unverified; three contradicted the docs: `_` files are not hidden on Forgejo, GitLab's anonymous project JSON has no wiki fields, a pushed GitLab file keeps its spaces; preflight, check and live learned four hosts)
- Applied: C-20260929-4 (references/hosts.md rewritten; wikiwright.py preflight, check --host, live; L-123 to L-127)

### R-20260928-2 · 2026-09-28 · Wikis on GitLab, Gitea/Forgejo and Azure DevOps; enabling a GitHub wiki creates nothing
- Summary: a research pass over primary docs only (a subagent, about 40 pages and two live swagger files) for the hosts other than GitHub. GitLab: each wiki a separate git repository, clone URL from the UI, branch the instance default else `main`, a `_sidebar` page and no footer, a full wiki REST API (`/projects/:id/wikis`), no glab wiki command, `wiki_access_level` on the project. Gitea and Forgejo: `REPO.wiki.git`, `_Sidebar.md` and `_Footer.md` (Forgejo docs), the same REST routes on both (`/repos/{owner}/{repo}/wiki/new`, `/wiki/page/{name}`), `tea wiki`, Forgejo's `wiki_branch` field (new wikis `main`). Azure DevOps: project wiki repository `PROJECT.wiki`, page order from `.order` files, no sidebar or footer, pages REST API with ETags, `az devops wiki page`, branch `wikiMain` or `wikiMaster` depending on the page read. Gaps the docs leave: whether a push creates a GitLab or Gitea wiki, Gitea's clone URL and branch, file-name to title rules on Gitea. Also this session's test of the open question: enabling the GitHub wiki feature did not create the repository in 61 seconds; the first-page save did, within 11 seconds.
- Track: subject
- Sources: https://docs.gitlab.com/user/project/wiki/, https://docs.gitlab.com/api/wikis/, https://forgejo.org/docs/latest/user/getting-started/wiki/, https://codeberg.org/swagger.v1.json, https://gitea.com/swagger.v1.json, https://docs.gitea.com/api/operations/repo-create-wiki-page/, https://learn.microsoft.com/en-us/azure/devops/project/wiki/wiki-file-structure, https://learn.microsoft.com/en-us/rest/api/azure/devops/wiki/pages/create-or-update?view=azure-devops-rest-7.1, https://learn.microsoft.com/en-us/cli/azure/devops/wiki/page (full list in references/hosts.md)
- Magnitude: 0.3 (a new reference; the enable answer closes an open question and changes no rule, since preflight already asked for the click when the repository was missing)
- Applied: C-20260928-3 (references/hosts.md; preflight `other-host`; publishing.md and SKILL.md Step 1 state the enable answer)

### R-20260928-1 · 2026-09-28 · Initial research: no wiki API, first page by hand, no competing skill
- Summary: four tracks, 8 searches and 4 fetches by the evergreen-researcher. Subject: GitHub Docs confirm clone-after-first-page, only-default-branch-goes-live and the forbidden title characters; no wiki API in 2026. Tooling: github-wiki-action (111 stars, Apache-2.0; README says the first page is manual; issue #95 of 2026-09-14 says v5 lags its README) and actions-wiki publish folders from CI; CodeWiki, DeepWiki, deepwiki-open, OpenDeepWiki and deepwiki-by-cc generate architecture wikis without running examples; no `.wiki.git` publishing skill that verifies examples was found. Practice: 2026 guides describe read-the-source-then-generate; no data on wrong examples in agent-written docs. Testing: markdown-doctest, txm, MarkdownSnippets 28.4.2 (2026-07-28), lychee. Plus the facts measured while writing the skill: missing page 302, Home 301, sidebar and footer markers in the root HTML, the npm range API's silent 18-month clamp. skills.sh and the MCP registry were not checked in this pass.
- Track: subject, tooling, practice, testing
- Sources: https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages, https://github.com/orgs/community/discussions/169854, https://github.com/Andrew-Chen-Wang/github-wiki-action, https://github.com/FSoft-AI4Code/CodeWiki, https://github.com/anko/txm, https://github.com/SimonCropp/MarkdownSnippets/releases, https://github.com/lycheeverse/lychee
- Magnitude: n/a (initial; the largest finding would be 0.3)
- Applied: C-20260928-1 (references/publishing.md: default branch, no API, CI alternative; references/page-sets.md: forbidden characters; references/npm.md: complementary tools, range clamp)
