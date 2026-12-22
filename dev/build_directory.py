"""Build directory/, the Markdown and JSON copy of wikiwright for a plugin directory that takes no scripts.

Run: python dev/build_directory.py           rebuild it
     python dev/build_directory.py --check   name each file of it that is behind

directory_copy.py does the work. Here is what this repository sets for itself.
"""
import sys

from directory_copy import Copy

NOTE = """# wikiwright (directory edition)

The skill, its references and Markdown templates only. The helper CLI
(`scripts/wikiwright.py`), the npm and NuGet verification templates
(`.mjs`, `.cs`), tests, evals and the learnings archive are in the full repository:
https://github.com/m4bwav/wikiwright. Where the skill runs `wikiwright.py` or
names a `.mjs` or `.cs` template, clone that repository and use it from there;
the steps, page sets and references work as is.

"""
DESCRIPTION = (
    "Write and update a repository's GitHub wiki from the repository and its registry, with every example "
    "verified against the published package (npm and NuGet): survey, page set per repository kind, sidebar and "
    "footer, publish through the .wiki.git repository and live check. The helper CLI and verification templates "
    "are in the GitHub repository."
)

if __name__ == "__main__":
    sys.exit(Copy(NOTE, DESCRIPTION, skip=("LEARNINGS-ARCHIVE.md",), branch="master").main(sys.argv[1:]))
