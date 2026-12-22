"""Build directory/: the Markdown/JSON-only copy of wikiwright submitted to the Claude directory.

The directory accepts only Markdown, text, JSON, YAML and raster images from
non-Verified organizations, so the CLI, code templates, tests and evals stay in the
full repository. Run: python dev/build_directory.py
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "directory"
ALLOWED = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp"}
SKIP_NAMES = {"agents.md", "claude.md", "claude.local.md", "learnings-archive.md"}

NOTE = """# wikiwright (directory edition)

The skill, its references and Markdown templates only. The helper CLI
(`scripts/wikiwright.py`), the npm and NuGet verification templates
(`.mjs`, `.cs`), tests, evals and the learnings archive are in the full repository:
https://github.com/m4bwav/wikiwright. Where the skill runs `wikiwright.py` or
names a `.mjs` or `.cs` template, clone that repository and use it from there;
the steps, page sets and references work as is.

"""


def copy_tree(src: Path, dst: Path) -> int:
    n = 0
    for f in src.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in ALLOWED or f.name.lower() in SKIP_NAMES:
            continue
        if f.stat().st_size > 250_000:
            raise SystemExit(f"too big for the directory: {f}")
        t = dst / f.relative_to(src)
        t.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, t)
        n += 1
    return n


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / ".claude-plugin").mkdir(parents=True)
    n = copy_tree(ROOT / "skills", OUT / "skills")
    meta = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    meta["description"] = (
        "Write and update a repository's GitHub wiki from the repository and its registry, with every example "
        "verified against the published package (npm and NuGet): survey, page set per repository kind, sidebar "
        "and footer, publish through the .wiki.git repository and live check. The helper CLI and verification "
        "templates are in the GitHub repository."
    )
    for k in ("hooks", "mcpServers", "commands"):
        meta.pop(k, None)
    (OUT / ".claude-plugin/plugin.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    shutil.copy2(ROOT / ".claude-plugin/icon.png", OUT / ".claude-plugin/icon.png")
    shutil.copy2(ROOT / "LICENSE", OUT / "LICENSE")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    (OUT / "README.md").write_text(NOTE + readme, encoding="utf-8")
    total = sum(1 for p in OUT.rglob("*") if p.is_file())
    if total > 512:
        raise SystemExit(f"{total} files, over the 512 limit")
    print(f"directory/: {total} files ({n} from skills)")


if __name__ == "__main__":
    main()
