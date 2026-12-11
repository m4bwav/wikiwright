# 2026-12-11: stale pre-push hook path; new wiki images 404 briefly

- The mapwright wiki clone's pre-push hook called `Ai/wikiwright-prepush/skills/wikiwright/scripts/wikiwright.py`, a worktree that no longer exists, so every push failed. Fixed by pointing it at `Ai/wikiwright/skills/wikiwright/scripts/wikiwright.py`. Other wiki clones installed from that worktree likely carry the same dead path: `grep -l wikiwright-prepush */.git/hooks/pre-push` from the Ai folder finds them. A durable fix: install the hook with the main clone's path, or have it fall back when the path is missing.
- After a wiki push, one new image returned 404 on raw.githubusercontent.com and on /wiki/gallery/ for about 30 s while the others served at once. Wait and recheck before calling a picture missing.
