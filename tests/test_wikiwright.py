"""Tests for skills/wikiwright/scripts/wikiwright.py (check, unbs, slug).

Run from the repository root: python tests/test_wikiwright.py
The network subcommands (preflight, live) run here against a local stand-in host (FakeHost) and in the eval suite.
"""

import argparse
import contextlib
import importlib.util
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "skills", "wikiwright", "scripts"))
import wikiwright  # noqa: E402

BACKSLASH = chr(92)

GOOD = {
    "Home.md": "Widget 1.2.0 does one thing.\n\nSee [Getting started](Getting-Started) and [the API](API-Reference#options).\n",
    "Getting-Started.md": "Install it first.\n\n## Install\n\n```sh\nnpm install widget\n```\n",
    "API-Reference.md": "One function.\n\n## Options\n\nText with `[[not a wikilink]]` in code.\n\n```\n[[also fine]]\n```\n",
    "_Sidebar.md": "[Home](Home)\n\n- [Getting started](Getting-Started)\n- [API reference](API-Reference)\n",
    "_Footer.md": "This wiki describes widget 1.2.0 and was last updated on 2026-09-28.\n",
}


def write(d, files):
    for name, text in files.items():
        with open(os.path.join(d, name), "wb") as fh:
            fh.write(text.encode("utf-8"))


def run(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = wikiwright.main(argv)
    return code, out.getvalue()


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        write(self.d, GOOD)

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_clean_wiki_passes(self):
        code, out = run(["check", self.d, "--version", "1.2.0"])
        self.assertEqual(code, 0, out)
        self.assertIn("0 errors", out)

    def test_missing_page_and_anchor(self):
        write(self.d, {"Home.md": "[x](Recipes) and [y](API-Reference#nope) and [z](#here)\n"})
        code, out = run(["check", self.d])
        self.assertEqual(code, 1)
        self.assertIn("missing page Recipes", out)
        self.assertIn("no heading for #nope on API-Reference", out)
        self.assertIn("no heading for #here on this page", out)

    def test_linked_image_is_a_file_not_a_page(self):
        os.makedirs(os.path.join(self.d, "images"))
        open(os.path.join(self.d, "images", "a.gif"), "wb").close()
        write(self.d, {"Home.md": "Intro.\n\n## Here\n\n[![A](images/a.gif)](#here) [![B](images/b.gif)](#here)\n"})
        code, out = run(["check", self.d])
        self.assertNotIn("missing page images/a.gif", out)
        self.assertNotIn("images/a.gif", out)
        self.assertIn("image file not found: images/b.gif", out)

    def test_an_embedded_image_must_exist_in_its_own_spelling(self):
        """L-161: a plain ![x](missing.png) passed; Windows also accepted a name that 404s on the host."""
        os.makedirs(os.path.join(self.d, "images"))
        open(os.path.join(self.d, "images", "Real.png"), "wb").close()
        write(self.d, {"Home.md": "Intro.\n\n![A](images/Real.png) ![B](images/none.png)\n\n![C](images/real.png)\n\n"
                                  "<img src=\"images/gone.svg\" width=\"9\"> ![D](https://example.com/x.png)\n\n"
                                  "`![E](images/in-code.png)`\n"})
        out = run(["check", self.d])[1]
        self.assertEqual(sorted(re.findall(r"image file not found: (\S+)", out)),
                         ["images/gone.svg", "images/none.png", "images/real.png"])

    def test_audio_links_are_flagged(self):
        write(self.d, {"Home.md": "Intro.\n\n[Listen](audio/beat.mp3) and https://raw.githubusercontent.com/wiki/o/r/a.wav\n\n"
                                  "[clip](audio/chords.mp4)\n\n<audio controls src=\"x.ogg\"></audio>\n\n"
                                  "https://github.com/user-attachments/assets/0f1e2d3c-aaaa-bbbb-cccc-1234567890ab\n"})
        code, out = run(["check", self.d])
        self.assertEqual(code, 1)
        self.assertIn("audio file link audio/beat.mp3", out)
        self.assertIn("a.wav", out)
        self.assertIn("video link audio/chords.mp4 is not a player", out)
        self.assertIn("<audio>/<video> tag", out)
        self.assertEqual(out.count("Home.md:9:"), 0, out)  # the attachment URL line passes

    def test_a_sentence_that_names_a_sound_file_is_no_link(self):
        write(self.d, {"Home.md": "Intro.\n\nLay one-shots over a bed: mix.wav and truth.json\n\n[Listen](beat.wav)\n"})
        out = run(["check", self.d])[1]
        self.assertNotIn("mix.wav", out)
        self.assertIn("audio file link beat.wav", out)

    def test_gallery_items_need_description_and_recipe(self):
        os.makedirs(os.path.join(self.d, "images"))
        open(os.path.join(self.d, "images", "a.png"), "wb").close()
        url = "https://github.com/user-attachments/assets/0f1e2d3c-aaaa-bbbb-cccc-1234567890ab"
        good = ("Intro.\n\n## Cave\n\nA seeded cave.\n\n![a](images/a.png)\n\n```sh\npcg.py cave --seed 1\n```\n\n"
                "**coin, seed 1**\n\n" + url + "\n\n```\nprompt: a coin sound\n```\n")
        bad = "Intro.\n\n## Cave\n\n![a](images/a.png)\n\nText after.\n\n## Coin\n\nA coin.\n\n" + url + "\n"
        index = "Index.\n\n[![a](images/a.png)](Gallery-Good) and <a href=\"Gallery-Good\"><img src=\"images/a.png\"></a>\n"
        write(self.d, {"Gallery-Good.md": good, "Gallery-Bad.md": bad, "Gallery.md": index,
                       "Home.md": "Plain page.\n\n![a](images/a.png)\n"})
        code, out = run(["check", self.d])
        self.assertEqual(code, 1)
        self.assertNotIn("Gallery-Good.md", out)
        self.assertNotIn("Gallery.md:", out)
        self.assertNotIn("Home.md:5", out)
        self.assertIn("Gallery-Bad.md:5: error: gallery item with no description", out)
        self.assertIn("Gallery-Bad.md:5: error: gallery item with no recipe", out)
        self.assertIn("Gallery-Bad.md:13: error: gallery item with no recipe", out)
        self.assertNotIn("Gallery-Bad.md:13: error: gallery item with no description", out)

    def test_a_table_row_that_loses_text_is_an_error(self):
        """L-176: GitHub cuts a row at a pipe in backticks too and drops the cells past the header's count."""
        page = ("Options.\n\n| Option | Meaning |\n|---|---|\n"
                "| `--rng numpy|python` | Which generator; `--twice` runs it again |\n"   # 5: loses its last cell
                "| `--rng numpy\\|python` | Which generator |\n"                          # escaped: whole
                "| `-q` | Quiet | |\n"                                                     # an empty cell more: nothing lost
                "| `-v` |\n"                                                               # a cell short: filled up
                "| `--map a<BS>|b` | A pair |\n"                                           # whole once unbs has run
                "\nText with a | pipe | in | it.\n\n"
                "```\n| a |\n|---|\n| b | c |\n```\n\n"                                    # a sample in a fence
                "    | a |\n    |---|\n    | b | c |\n\n"                                  # and an indented one
                "One | Two\n--- | :-:\n1 | 2 | 3\n\n"                                      # 25: no outer pipes
                "> | a |\n> |---|\n> | b | c |\n")                                         # 29: quoted
        write(self.d, {"Commands.md": page, "_Sidebar.md": GOOD["_Sidebar.md"] + "- [Commands](Commands)\n"})
        code, out = run(["check", self.d])
        self.assertEqual(code, 1)
        self.assertEqual(re.findall(r"Commands\.md:(\d+): error: (\d cells under a header of \d), so the page drops \"(.*?)\":",
                                    out),
                         [("5", "3 cells under a header of 2", "Which generator; `--twice` runs it again"),
                          ("25", "3 cells under a header of 2", "3"), ("29", "2 cells under a header of 1", "c")])
        self.assertEqual(out.count("Commands.md:9:"), 1, out)   # only the <BS> left in the page

    def test_long_page_warns(self):
        body = "Intro.\n\n" + "".join("## Ex %d\n\n![e](images/e.png)\n\n" % i for i in range(20))
        os.makedirs(os.path.join(self.d, "images"))
        open(os.path.join(self.d, "images", "e.png"), "wb").close()
        write(self.d, {"Home.md": body})
        code, out = run(["check", self.d])
        self.assertIn("long page", out)
        code, out = run(["check", self.d, "--max-examples", "30"])
        self.assertNotIn("long page", out)

    def test_md_suffix_and_wikilink(self):
        write(self.d, {"Home.md": "[x](Getting-Started.md) and [[Getting-Started]]\n"})
        code, out = run(["check", self.d])
        self.assertEqual(code, 1)
        self.assertIn("drop the .md", out)
        self.assertIn("wikilink", out)

    def test_crlf_bs_and_attribution(self):
        write(self.d, {"Home.md": "a\r\nb <BS>n\nCo-Authored-By: Someone\n"})
        code, out = run(["check", self.d])
        self.assertEqual(code, 1)
        self.assertIn("carriage returns", out)
        self.assertIn("<BS> placeholder", out)
        self.assertIn("AI attribution", out)

    def test_footer_version_and_date(self):
        write(self.d, {"_Footer.md": "This wiki describes widget.\n"})
        code, out = run(["check", self.d, "--version", "1.2.0"])
        self.assertEqual(code, 1)
        self.assertIn("does not name version 1.2.0", out)
        self.assertIn("names no date", out)

    def test_missing_sidebar_and_unlisted_page(self):
        os.remove(os.path.join(self.d, "_Sidebar.md"))
        code, out = run(["check", self.d])
        self.assertEqual(code, 1)
        self.assertIn("_Sidebar.md:0: error: missing", out)
        write(self.d, {"_Sidebar.md": "[Home](Home)\n", "FAQ.md": "# FAQ\n"})
        code, out = run(["check", self.d])
        self.assertIn("does not link FAQ", out)

    def test_unclosed_fence_and_title_case(self):
        write(self.d, {"FAQ.md": "# Frequently Asked Questions Here\n\n```js\nopen\n",
                       "_Sidebar.md": GOOD["_Sidebar.md"] + "- [FAQ](FAQ)\n"})
        code, out = run(["check", self.d])
        self.assertEqual(code, 1)
        self.assertIn("never closed", out)
        self.assertIn("Title Case", out)

    def test_proper_nouns_are_not_title_case(self):
        # The tenth run (CachingServiceWithAOPSupport): "## Runs on .NET Framework, .NET 8 and Linux" is sentence case,
        # since the prose names .NET Framework and Linux mid-sentence. A heading of common words still warns.
        faq = ("The package runs on .NET Framework 4.8 and on Linux in WSL.\n\n"
               "## Runs on .NET Framework, .NET 8 and Linux\n\nText.\n\n## Which Runtimes Were Tested\n\nText.\n")
        write(self.d, {"FAQ.md": faq, "_Sidebar.md": GOOD["_Sidebar.md"] + "- [FAQ](FAQ)\n"})
        code, out = run(["check", self.d])
        self.assertNotIn("Title Case; use sentence case: Runs on", out)
        self.assertIn("Title Case; use sentence case: Which Runtimes Were Tested", out)

    def test_title_printed_once(self):
        # L-139: GitHub prints the file name as the page title; `# Getting started` under it repeats it.
        write(self.d, {"Getting-Started.md": "# Getting Started\n\nInstall it first.\n\n## Install\n\n### Install\n\nRun it.\n"})
        code, out = run(["check", self.d])
        self.assertEqual(code, 1, out)
        self.assertIn("Getting-Started.md:1: error: the first heading repeats the page title", out)
        self.assertIn("the same heading twice in a row: Install", out)
        write(self.d, {"Getting-Started.md": "Intro.\n\n# Getting started\n\n## Install\n\nRun it.\n\n## Usage\n\n## Install again\n"})
        self.assertEqual(run(["check", self.d])[0], 0)

    def test_duplicate_heading_anchor(self):
        write(self.d, {"FAQ.md": "Questions.\n\n## Why\n\nOne.\n\n## Why\n\nTwo.\n",
                       "Home.md": "[a](FAQ#why-1)\n",
                       "_Sidebar.md": GOOD["_Sidebar.md"] + "- [FAQ](FAQ)\n"})
        code, out = run(["check", self.d])
        self.assertEqual(code, 0, out)


class SlugTests(unittest.TestCase):
    def test_slugs(self):
        self.assertEqual(wikiwright.slug("Getting started"), "getting-started")
        self.assertEqual(wikiwright.slug("`extractTitle(html, options?)`"), "extracttitlehtml-options")
        self.assertEqual(wikiwright.slug("1.x and 2.x to 3.0.0"), "1x-and-2x-to-300")
        self.assertEqual(wikiwright.slug("What it refuses"), "what-it-refuses")


class UnbsTests(unittest.TestCase):
    def test_replaces_placeholders(self):
        d = tempfile.mkdtemp()
        try:
            p = os.path.join(d, "Page.md")
            with open(p, "wb") as fh:
                fh.write(b"C:<BS>Users and <BS>u00e9\n")
            code, out = run(["unbs", p])
            self.assertEqual(code, 0)
            with open(p, "rb") as fh:
                self.assertEqual(fh.read().decode(), "C:" + BACKSLASH + "Users and " + BACKSLASH + "u00e9\n")
            self.assertIn("2 placeholders", out)
        finally:
            shutil.rmtree(d)


OUTPUT_PAGES = {
    "Home.md": (
        "Roll a die:\n\n```js\nrng.getRandomInteger(1, 7);\n//=> 2\nrng.pick(['a']);\n//=> 'a'\n```\n\n"
        "Output:\n\n```\n[ 1, 3, 4 ]\n```\n\n"
        "A result from the fixture is:\n\n```json\n{\n  \"url\": \"https://example.com/docs\"\n}\n```\n\n"
        "Run it with `node x.mjs`:\n\n```text\ndie roll:      2\n```\n\n"
        "In a terminal:\n\n```console\n$ widget --version\n1.2.0\n\n$ widget nope\nerror: unknown command\n```\n\n"
        "Install it:\n\n```sh\nnpm install widget\n```\n\n"
        "npm prints:\n\n<!-- outputs: skip (npm's own output) -->\n```text\nadded 1 package in 432ms\n```\n"),
}

VERIFY_OUT = (
    "## roll\n2\n'a'\n\n## unique\n[ 1, 3, 4 ]\n\n## fixture\n{\n  \"url\": \"http://127.0.0.1:61234/docs\"\n}\n\n"
    "## run\ndie roll:      2\n\n## cli\nexit 0\n--- stdout\n1.2.0\n--- stderr\n\nexit 1\n--- stdout\n--- stderr\nerror: unknown command\n")


class OutputsTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        write(self.d, OUTPUT_PAGES)
        self.out = os.path.join(self.d, "verify.out.txt")
        with open(self.out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(VERIFY_OUT)

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_every_output_found(self):
        code, out = run(["outputs", self.d, self.out])
        self.assertEqual(code, 0, out)
        # 2 arrows, the bare block, the json block (the fixture address), the text block, 2 transcript outputs
        self.assertIn("7 outputs checked, 0 missing, 1 skipped", out)

    def test_invented_and_relaid_outputs_fail(self):
        page = OUTPUT_PAGES["Home.md"].replace("//=> 2", "//=> 3").replace("[ 1, 3, 4 ]", "[1, 3, 4]")
        write(self.d, {"Home.md": page})
        code, out = run(["outputs", self.d, self.out])
        self.assertEqual(code, 1)
        self.assertIn("//=> value not in the verify output: 3", out)
        self.assertIn("output block not in the verify output", out)
        self.assertIn("2 missing", out)

    def test_layout_hint_when_only_spacing_differs(self):
        write(self.d, {"Home.md": "Output:\n\n```\ndie roll: 2\n```\n"})
        code, out = run(["outputs", self.d, self.out])
        self.assertEqual(code, 1)
        self.assertIn("layout differs", out)

    def test_address_off_needs_the_fixture_address(self):
        code, out = run(["outputs", self.d, self.out, "--address", ""])
        self.assertEqual(code, 1)
        self.assertIn("1 missing", out)

    def test_data_blocks_not_read_are_named(self):
        # L-178: a json block after a sentence of prose was passed by in silence, so a wrong value on it went unseen.
        d = tempfile.mkdtemp()
        try:
            shown = "```sh\ntool roll\n```\n\n```text\n{\"roll\": 2}\n```\n"
            prose = "\nA bad size stops with exit code 1 and writes nothing at all:\n\n%s```json\n{\"roll\": 999}\n```\n"
            saved = os.path.join(d, "run.out.txt")
            with open(saved, "w", encoding="utf-8") as fh:
                fh.write('{"roll": 2}\n')
            write(d, {"Home.md": shown + prose % ""})
            code, out = run(["outputs", d, saved])
            self.assertEqual(code, 0, out)
            self.assertIn("Home.md: note: 1 data block(s) not read as output, at line 11", out)
            write(d, {"Home.md": shown + prose % "<!-- outputs: check -->\n"})
            code, out = run(["outputs", d, saved])
            self.assertEqual(code, 1, out)
            self.assertNotIn("note:", out)
            write(d, {"Home.md": shown + prose % "<!-- outputs: skip (an example) -->\n"})
            self.assertNotIn("note:", run(["outputs", d, saved])[1])
        finally:
            shutil.rmtree(d)

    def test_nothing_recognised_is_not_a_pass(self):
        # L-136: an untagged output fence after a lead line whose intro word is far from the colon is not read, and
        # "0 checked, 0 missing" used to exit 0.
        d = tempfile.mkdtemp()
        try:
            page = ("```csharp\nConsole.WriteLine(1);\n```\n\n"
                    "Output, from IsImageUrlDotNet 2.0.0 installed from nuget.org:\n\n```\nTrue\n```\n")
            write(d, {"Home.md": page})
            code, out = run(["outputs", d, self.out])
            self.assertEqual(code, 1, out)
            self.assertIn("0 outputs checked", out)
            self.assertIn("no output recognised", out)
            write(d, {"Home.md": page.replace("```\nTrue", "```text\nTrue")})
            code, out = run(["outputs", d, self.out])
            self.assertIn("1 outputs checked", out)
            write(d, {"Home.md": "Nothing to show.\n"})
            self.assertEqual(run(["outputs", d, self.out])[0], 0)
        finally:
            shutil.rmtree(d)


SNIPPET_PROGRAM = (
    "using Widget;\n\n"
    "var cases = new List<Case>\n{\n"
    "    new(\"first\", () =>\n    {\n"
    "        var w = new Widget(\"a\");\n"
    "        if (w.Ok)\n        {\n            Console.WriteLine(w.Name);\n        }\n"
    "    }),\n"
    '    new("fsharp", """\n'
    "    #r \"nuget: Widget\"\n"
    "    open Widget\n\n"
    "    printfn \"%b\" (Widget.check \"a\")\n"
    '    """),\n'
    "};\n")

SNIPPET_PAGES = {
    "Home.md": (
        "Install it:\n\n```sh\ndotnet add package Widget\n```\n\n"
        "Use it:\n\n```csharp\nvar w = new Widget(\"a\");\n\nif (w.Ok)\n{\n    Console.WriteLine(w.Name); // \"a\"\n}\n"
        "// \"True\"\n```\n\n"
        "From F#:\n\n```fsharp\n#r \"nuget: Widget\"\nopen Widget\n\nprintfn \"%b\" (Widget.check \"a\")\n// => true\n```\n"),
    "_Sidebar.md": "```csharp\nnot checked();\n```\n",
}


class SnippetsTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        write(self.d, SNIPPET_PAGES)
        self.program = os.path.join(self.d, "verify.cs")
        with open(self.program, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(SNIPPET_PROGRAM)

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_nested_block_output_comments_and_raw_string(self):
        # The C# block is indented inside a lambda in the program and carries "// "True"" output comments on the
        # page; the F# block sits in a C# raw string literal. The install line is a command, not code.
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 0, out)
        self.assertIn("snippets: 1 pages, 2 blocks checked, 0 missing, 0 skipped, 1 commands", out)
        self.assertIn("Home.md:3: command, not checked: dotnet add package Widget", out)

    def test_edited_block_fails(self):
        write(self.d, {"Home.md": SNIPPET_PAGES["Home.md"].replace("w.Name", "w.Title")})
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 1, out)
        self.assertIn("Home.md:9: error: code block not in the program (line 14 is in no program: "
                      "Console.WriteLine(w.Title);): var w = new Widget(\"a\");", out)
        self.assertIn("1 missing", out)

    def test_skip_marker(self):
        page = "<!-- snippets: skip (a signature, not run) -->\n```ts\nfunction widget(name: string): boolean\n```\n"
        write(self.d, {"Home.md": page})
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 0, out)
        self.assertIn("Home.md:2: skip: marked <!-- snippets: skip -->", out)
        self.assertIn("0 blocks checked, 0 missing, 1 skipped", out)
        # The marker is not the prose line before the block: outputs still reads the intro above it.
        self.assertEqual(wikiwright.fences("Output:\n<!-- snippets: skip -->\n```\nx\n```\n")[0]["prev"], "Output:")

    def test_input_data_in_no_program_is_named(self):
        """L-165: a config the reader copies was read by neither outputs nor snippets."""
        Q = "'" * 3
        write(self.d, {"Home.md": "Write this file.@@```json@{@  \"a\": 1@}@```@@And this one.@@```yaml@b: 2@```@".replace("@", chr(10))})
        with open(self.program, "a", encoding="utf-8", newline=chr(10)) as fh:
            fh.write("@CONFIG = Q@{@  \"a\": 1@}@Q@".replace("Q", Q).replace("@", chr(10)))
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 0, out)
        self.assertIn("note: 1 input data blocks are in no program's text", out)
        self.assertIn("Home.md:11", out)
        self.assertIn("1 data blocks held", out)

    def test_a_triple_quote_on_the_first_and_last_line_hides_nothing(self):
        """L-158, L-164: a string opened as CODE = \"\"\"import w put the page's first line behind the quotes."""
        write(self.d, {"Home.md": "Run this.\n\n```python\nimport w\n\nw.go()\n```\n\n"
                                  "Save this.\n\n```json\n{\n  \"a\": 1\n}\n```\n"})
        for prefix, end in (("", '"' * 3), ("", "'" * 3), ("r", '"' * 3)):
            with open(self.program, "w", encoding="utf-8", newline="\n") as fh:
                fh.write("CODE = {0}{1}import w\n\nw.go(){1}\n".format(prefix, end))
                fh.write("CONFIG = " + prefix + end + "{\n  \"a\": 1\n}" + end + "\n")
            code, out = run(["snippets", self.d, self.program])
            self.assertEqual(code, 0, out)
            self.assertIn("1 blocks checked, 0 missing", out)
            self.assertIn("1 data blocks held", out)

    def test_console_only_pages_say_what_checks_them(self):
        write(self.d, {"Home.md": "It prints:@@```text@$ widget a@ok@```@".replace("@", chr(10))})
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 0, out)
        self.assertIn("note: no program code on these pages", out)

    def test_string_literal_snippet(self):
        write(self.d, {"Home.md": "```js\nimport w from 'widget';\n\nconsole.log(w('a'));\n```\n"})
        with open(self.program, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("const APP = \"import w from 'widget';" + BACKSLASH + "n" + BACKSLASH + "nconsole.log(w('a'));"
                     + BACKSLASH + "n\";\n")
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 0, out)
        self.assertIn("1 blocks checked, 0 missing", out)

    def test_template_literal_snippet(self):
        # The npm template's snippet() holds a page's code in a template literal with \\, \` and \${ escaped.
        page = "```js\nconst name = 'wiki';\nconsole.log(`${greet(name)}`, /" + BACKSLASH + "d+/.test('42'));\n```\n"
        write(self.d, {"Home.md": page})
        with open(self.program, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("await snippet('esm', `\nconst name = 'wiki';\nconsole.log(" + BACKSLASH + "`" + BACKSLASH
                     + "${greet(name)}" + BACKSLASH + "`, /" + BACKSLASH * 2 + "d+/.test('42'));\n`);\n")
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 0, out)
        self.assertIn("1 blocks checked, 0 missing", out)

    def test_commands_alone_pass_and_unread_code_fails(self):
        write(self.d, {"Home.md": "```sh\nnpm install widget\nnpm test # the suites\n```\n"})
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 0, out)
        self.assertIn("0 blocks checked, 0 missing, 0 skipped, 1 commands", out)
        write(self.d, {"Home.md": "```sh\nfor f in *; do\n  echo \"$f\"\ndone\n```\n"})
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 1, out)
        self.assertIn("code block not in the program", out)
        # L-136: code in a language snippets does not read, and nothing checked, is not a pass.
        write(self.d, {"Home.md": "```vb\nDim w = New Widget()\n```\n"})
        code, out = run(["snippets", self.d, self.program])
        self.assertEqual(code, 1, out)
        self.assertIn("vb 1", out)
        self.assertIn("none checked", out)


def blocks(page):
    """What `outputs` checks on one page: [(kind, first line of content)]."""
    return [(kind, content.split("\n")[0]) for _, kind, content in wikiwright.output_blocks(page)]


class OutputFormsTests(unittest.TestCase):
    """The forms the NuGet wikis show output in (0.3.0; L-103), and the ones that are not output."""

    def test_input_block_followed_by_its_output(self):
        # JsonPrettyPrinter's Not-a-Validator page: the intro's "are" is far from the colon.
        page = ("Single-quoted strings are tracked like double-quoted ones, so the space inside stays:\n\n"
                "```\n{'a':'b c'}\n```\n\n```\n{\n    'a': 'b c'\n}\n```\n")
        self.assertEqual(blocks(page), [("block", "{")])

    def test_code_followed_by_its_output(self):
        page = ("```csharp\nthing.ToJson(prettyPrint: true);\n```\n\n```\n{\n    \"Name\": \"Mark\"\n}\n```\n\n"
                "```csharp\nvar x = 1;\n```\n\n```sh\ndotnet run pretty.cs\n```\n")
        self.assertEqual(blocks(page), [("block", "{")])

    def test_intro_word_within_six_words_of_the_colon(self):
        near = "The result's `url` is where the redirects ended:\n\n```json\n{}\n```\n"
        far = "Output of the tool is shown here for a reader to compare:\n\n```\nx\n```\n"
        connective = "```\n{ \"a\" : 1 }\n```\n\nbecomes\n\n```\n{\n    \"a\": 1\n}\n```\n"
        self.assertEqual(blocks(near), [("block", "{}")])
        self.assertEqual(blocks(far), [])
        self.assertEqual(blocks(connective), [("block", "{")])

    def test_an_output_word_in_the_sentence_before_introduces_nothing(self):
        """L-149: "... because the checker exits 1. The step looks like this:" read a config as output."""
        page = "A strong hit fails the job because the checker exits 1. The step looks like this:\n\n```yaml\n- run: x\n```\n"
        self.assertEqual(blocks(page), [])
        self.assertEqual(blocks("Run it on 24.18. It prints:\n\n```\nx\n```\n"), [("block", "x")])
        self.assertEqual(blocks("The output of version 1.2 is:\n\n```\nx\n```\n"), [("block", "x")])

    def test_values_in_comments(self):
        page = (
            "```csharp\n"
            "Console.WriteLine(people.GenerateRandomFirstAndLastName());  // \"Jon Rohl\"\n"
            "var name = people.GenerateRandomFirstAndLastName();   // always \"Alisa Streets\"\n"
            "Console.WriteLine(places.GenerateRandomPlaceName());  // Boardman\n"
            "printer.PrettyPrint(json, Console.Out);  // straight into any TextWriter\n"
            "var compact = JsonNode.Parse(text)!.ToJsonString();   // {\"a\":[1,2]}\n"
            "new { s = 1 }.ToJson();\n"
            "// {\"s\":1}\n"
            "// a note, not a value\n"
            "```\n\n"
            "```fsharp\nprintfn \"%s\" (people.GenerateRandomFirstAndLastName())   // Alisa Streets\n```\n\n"
            "```powershell\n$o.IndentSize = 2   # sets it\n[X]::LastNames.Count   # 88799\n"
            "Add-Type -Path x.dll   # loads it\n[X]::new() # => Boardman\n```\n\n"
            "```js\nconst a = new Old('level-1');   // 1.1.4\nrng.next(); //=> 2\n```\n")
        self.assertEqual(blocks(page), [
            ("comment", "\"Jon Rohl\""), ("comment", "\"Alisa Streets\""), ("comment", "Boardman"),
            ("comment", "{\"a\":[1,2]}"), ("comment", "{\"s\":1}"), ("comment", "Alisa Streets"),
            ("comment", "88799"), ("arrow", "Boardman"), ("arrow", "2")])

    def test_comment_lines_closing_a_code_block(self):
        page = ("```csharp\nfor (var i = 0; i < 3; i++)\n    Console.WriteLine(Next());\n\n"
                "// Kerry Marrello from La Plena comunidad\n// Iris Velazques from Vanleer\n```\n\n"
                "```csharp\n// Only a comment\n```\n")
        self.assertEqual([(k, c) for _, k, c in wikiwright.output_blocks(page)],
                         [("block", "Kerry Marrello from La Plena comunidad\nIris Velazques from Vanleer")])

    def test_comment_values_are_checked_and_commands_get_a_hint(self):
        d = tempfile.mkdtemp()
        try:
            write(d, {"Getting-Started.md": (
                "```csharp\nConsole.WriteLine(a.Name());   // \"Marguerita\"\nConsole.WriteLine(b.Name());   // \"Ran\"\n```\n\n"
                "```csharp\n#:package Widget@1.2.0\n```\n\n```\ndotnet run names.cs\n```\n")})
            out_file = os.path.join(d, "out.txt")
            with open(out_file, "w", encoding="utf-8", newline="\n") as fh:
                fh.write("## names\nMarguerita\n")
            code, out = run(["outputs", d, out_file])
            self.assertEqual(code, 1)
            self.assertIn("comment value not in the verify output: \"Ran\"", out)
            self.assertIn("tag its fence", out)
            self.assertIn("3 outputs checked, 2 missing", out)
        finally:
            shutil.rmtree(d)


class HostTests(unittest.TestCase):
    def test_resolve_repo(self):
        cases = {
            "m4bwav/widget": ("github.com", "m4bwav/widget"),
            "https://github.com/m4bwav/widget.git": ("github.com", "m4bwav/widget"),
            "git@github.com:m4bwav/widget.git": ("github.com", "m4bwav/widget"),
            "https://gitlab.com/acme/widget": ("gitlab.com", "acme/widget"),
            "git@codeberg.org:knut/foobar.git": ("codeberg.org", "knut/foobar"),
        }
        for arg, want in cases.items():
            self.assertEqual(wikiwright.resolve_repo(arg), want, arg)
        self.assertEqual(wikiwright.resolve_repo("not a repo"), (None, None))

    def test_parse_remote_keeps_ports_and_maps_azure_ssh(self):
        self.assertEqual(wikiwright.parse_remote("http://127.0.0.1:3107/ww7admin/wiki-seeded.git"),
                         ("http", "127.0.0.1:3107", "ww7admin/wiki-seeded"))
        self.assertEqual(wikiwright.parse_remote("git@ssh.dev.azure.com:v3/org/proj/repo"),
                         ("https", "dev.azure.com", "org/proj/_git/repo"))

    def test_kind_by_name_needs_no_request(self):
        for host, kind in (("github.com", "github"), ("codeberg.org", "forgejo"), ("gitlab.com", "gitlab"),
                           ("dev.azure.com", "azure"), ("acme.visualstudio.com", "azure")):
            self.assertEqual(wikiwright.detect_kind("https", host), kind, host)


# ---------------------------------------------------------------- other hosts, against a local fake
# Status codes and bodies as measured on Gitea 1.27.3, Forgejo 16.0.5, gitlab.com and GitLab CE 19.4.1
# (2026-09-29, references/hosts.md). Nothing leaves 127.0.0.1.

import http.server  # noqa: E402
import json  # noqa: E402
import threading  # noqa: E402


class FakeHost:
    def __init__(self, routes):
        self.routes = routes
        self.seen = []
        outer = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def answer(self):
                outer.seen.append("%s %s" % (self.command, self.path))
                status, headers, body = outer.routes.get(self.path, (404, {}, "{}"))
                data = (body if isinstance(body, bytes) else body.encode() if isinstance(body, str)
                        else json.dumps(body).encode())
                self.send_response(status)
                for k, v in headers.items():
                    self.send_header(k, v)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            do_GET = do_POST = do_PATCH = do_HEAD = answer

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.base = "http://127.0.0.1:%d" % self.server.server_address[1]

    def close(self):
        self.server.shutdown()
        self.server.server_close()


PAGE_HTML = ('<div class="markup wiki-content-sidebar"><a href="/o/r/wiki/Home">Home</a> '
             '<a href="/o/r/wiki/Getting-Started">Getting started</a></div>'
             '<div class="markup wiki-content-footer">This wiki describes widget 1.2.0.</div>')
GITEA = {
    "/api/v1/version": (200, {}, {"version": "1.27.3"}),
    "/api/v1/repos/o/r": (200, {}, {"has_wiki": True, "private": False, "archived": False}),
    # Before a first page the wiki repository does not exist: Gitea answers info/refs with 500.
    "/o/r.wiki.git/info/refs?service=git-upload-pack": (500, {}, "not found"),
    "/api/v1/repos/o/r/wiki/pages?limit=50": (200, {}, [{"title": "Home", "sub_url": "Home"},
                                                      {"title": "Getting Started", "sub_url": "Getting-Started"}]),
    "/o/r/wiki/Home": (200, {}, PAGE_HTML),
    "/o/r/wiki/Getting-Started": (200, {}, PAGE_HTML),
    "/o/r/wiki/Missing": (303, {"Location": "/o/r/wiki/?action=_pages"}, ""),
    "/o/r/wiki/": (200, {}, PAGE_HTML),
}


class OtherHostTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_gitea_detected_by_api_and_no_wiki_repo_before_a_first_page(self):
        host = FakeHost(GITEA)
        try:
            self.assertEqual(wikiwright.detect_kind("http", host.base[7:]), "gitea")
            code, out = run(["preflight", host.base + "/o/r"])
        finally:
            host.close()
        self.assertEqual(code, 1, out)
        self.assertIn("(gitea)", out)
        self.assertIn("STATE: no-wiki-repo (a push cannot create it on gitea", out)
        self.assertIn("--seed", out)
        self.assertIn("/o/r/wiki/?action=_new", out)

    def test_forgejo_detected_by_its_own_version_route(self):
        host = FakeHost({"/api/forgejo/v1/version": (200, {}, {"version": "16.0.5+gitea-1.22.0"})})
        try:
            self.assertEqual(wikiwright.detect_kind("http", host.base[7:]), "forgejo")
        finally:
            host.close()

    def test_unknown_host_stops(self):
        host = FakeHost({})
        try:
            code, out = run(["preflight", host.base + "/a/b"])
        finally:
            host.close()
        self.assertEqual(code, 2, out)
        self.assertIn("STATE: other-host", out)

    def test_gitea_live_fails_a_missing_page_and_reads_sidebar_and_footer(self):
        write(self.d, {"Home.md": "Widget.\n", "Getting-Started.md": "Go.\n",
                       "_Sidebar.md": "[Home](Home)\n[Getting started](Getting-Started)\n",
                       "_Footer.md": "This wiki describes widget 1.2.0.\n"})
        host = FakeHost(GITEA)
        try:
            code, out = run(["live", host.base + "/o/r", self.d, "--kind", "gitea"])
            self.assertEqual(code, 0, out)
            self.assertIn("ok   200 page API (2 pages listed)", out)
            self.assertIn("ok   sidebar renders (2 of 2 probes found)", out)
            write(self.d, {"Missing.md": "Gone.\n"})
            code, out = run(["live", host.base + "/o/r", self.d, "--kind", "gitea"])
        finally:
            host.close()
        # A missing page answers 303 to the page list, which answers 200: never follow it.
        self.assertEqual(code, 1, out)
        self.assertIn("FAIL 303 Missing -> /o/r/wiki/?action=_pages", out)

    def test_gitlab_live_reads_the_wiki_api(self):
        write(self.d, {"Home.md": "Widget.\n", "_sidebar.md": "[Home](Home)\n"})
        host = FakeHost({"/api/v4/projects/o%2Fr/wikis": (200, {}, [{"slug": "home"}, {"slug": "_sidebar"}]),
                         "/o/r/-/wikis/Home": (200, {}, "<div data-has-custom-sidebar=\"true\"></div>")})
        try:
            code, out = run(["live", host.base + "/o/r", self.d, "--kind", "gitlab"])
        finally:
            host.close()
        self.assertEqual(code, 0, out)
        self.assertIn("ok   sidebar (_sidebar in the API list)", out)

    def test_gitlab_and_azure_anchors_are_not_guessed(self):
        write(self.d, {"Home.md": "See [x](Home#usage).\n", "_sidebar.md": "[Home](Home)\n"})
        host = FakeHost({"/api/v4/projects/o%2Fr/wikis": (200, {}, [{"slug": "home"}, {"slug": "_sidebar"}]),
                         "/o/r/-/wikis/Home": (200, {}, "<div></div>")})
        try:
            code, out = run(["live", host.base + "/o/r", self.d, "--kind", "gitlab"])
        finally:
            host.close()
        self.assertEqual(code, 0, out)
        self.assertIn("anchors not checked on gitlab: id form unmeasured (1 links with anchors)", out)


# GitHub's rendered page as measured on two published wikis (2026-09-29): the heading's id sits on the
# permalink after it, prefixed user-content-, with non-ASCII kept.
def github_page(*slugs):
    heads = "".join('<div class="markdown-heading"><h2 class="heading-element">%s</h2><a id="user-content-%s" '
                    'class="anchor" href="#%s"></a></div>' % (s, s, s) for s in slugs)
    return ('<div class="markdown-body">%s</div><div id="wiki-footer">This wiki describes widget 1.2.0.</div>'
            '<div class="wiki-rightbar"><a href="/o/r/wiki">Home</a> <a href="/o/r/wiki/Getting-Started">'
            'Getting started</a> <a href="#install">Top</a></div>' % heads)


class LiveAnchorTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        write(self.d, {
            "Home.md": "## Pages\n\n[Install](Getting-Started#install), [again](Getting-Started#install), "
                       "[caf%C3%A9](Getting-Started#caf%C3%A9) and [top](#pages).\n",
            "Getting-Started.md": "## Install\n\n## Café\n\nBack to [Home](Home#pages); `[x](Home#not-a-link)`.\n",
            "_Sidebar.md": "[Home](Home)\n[Getting started](Getting-Started#install)\n[Top](#install)\n",
            "_Footer.md": "This wiki describes widget 1.2.0.\n"})
        self.routes = {
            "/o/r/wiki/Home": (301, {"Location": "/o/r/wiki"}, ""),
            "/o/r/wiki": (200, {}, github_page("pages")),
            "/o/r/wiki/Getting-Started": (200, {}, github_page("install", "café")),
        }

    def tearDown(self):
        shutil.rmtree(self.d)

    def live(self, *extra):
        host = FakeHost(self.routes)
        try:
            code, out = run(["live", host.base + "/o/r", self.d, "--kind", "github"] + list(extra))
        finally:
            host.close()
        return code, out, host.seen

    def test_good_anchors_pass_with_one_fetch_per_page(self):
        code, out, seen = self.live()
        self.assertEqual(code, 0, out)
        # Six links checked, the one in inline code skipped; Home's ids come from the wiki root it redirects to.
        self.assertIn("ok   anchors: 6 links to 2 pages, 0 broken, 0 extra fetches; "
                      "1 bare #anchor links in the sidebar or footer not checked", out)
        for path in ("/o/r/wiki/Home", "/o/r/wiki", "/o/r/wiki/Getting-Started"):
            self.assertEqual(seen.count("GET " + path), 1, seen)

    def test_live_follows_an_embedded_image_to_its_raw_file(self):
        """L-161: github.com redirects a missing image to the wiki root, so a 302 alone says nothing."""
        write(self.d, {"Home.md": "## Pages\n\n![A](images/a.png) and ![B](images/b.png)\n"})
        self.routes["/o/r/wiki/images/a.png"] = (302, {"Location": "/raw/o/r/images/a.png"}, "")
        self.routes["/raw/o/r/images/a.png"] = (200, {}, "")
        self.routes["/o/r/wiki/images/b.png"] = (302, {"Location": "/o/r/wiki/"}, "")
        code, out, _ = self.live()
        self.assertEqual(code, 1, out)
        self.assertIn("FAIL image Home: images/b.png (no such file)", out)
        self.assertIn("FAIL images: 2 files, 1 missing", out)
        self.assertIn("images not checked", self.live("--no-images")[1])
        self.routes["/o/r/wiki/images/b.png"] = (200, {}, "")
        code, out, _ = self.live()
        self.assertEqual(code, 0, out)
        self.assertIn("ok   images: 2 files, 0 missing", out)

    def test_a_wrong_anchor_fails_with_its_page_link_and_id(self):
        write(self.d, {"Home.md": "[Install](Getting-Started#installing) [ok](Getting-Started#install) "
                                  "[same](Getting-Started#installing)\n"})
        code, out, _ = self.live()
        self.assertEqual(code, 1, out)
        self.assertEqual(out.count("FAIL anchor Home: Getting-Started#installing "
                                   "(no id=\"user-content-installing\" on Getting-Started)"), 1, out)
        self.assertIn("1 broken", out)
        code, out, _ = self.live("--no-anchors")
        self.assertEqual(code, 0, out)
        self.assertIn("anchors not checked (--no-anchors)", out)

    def test_a_page_outside_the_working_copy_is_fetched_once(self):
        write(self.d, {"Home.md": "[a](Other#one) [b](Other#two) [c](./Other.md#one) [gone](Gone#x)\n"})
        self.routes["/o/r/wiki/Other"] = (200, {}, github_page("one"))
        self.routes["/o/r/wiki/Gone"] = (302, {"Location": "/o/r/wiki"}, "")
        code, out, seen = self.live()
        self.assertEqual(code, 1, out)
        self.assertEqual(seen.count("GET /o/r/wiki/Other"), 1, seen)
        self.assertIn("FAIL anchor Home: Other#two (no id=\"user-content-two\" on Other)", out)
        self.assertIn("FAIL anchor Home: Gone#x (Gone did not answer 200)", out)
        self.assertIn("2 extra fetches", out)

    def test_forgejo_reads_its_own_ids(self):
        write(self.d, {"Home.md": "[r](Getting-Started#the-recording-of-1-0-6-replayed)\n", "Getting-Started.md": "x\n",
                       "_Sidebar.md": "[Home](Home)\n[Getting started](Getting-Started)\n"})
        page = ('<h2 id="user-content-the-recording-of-1-0-6-replayed">The recording of 1.0.6, replayed</h2>'
                + PAGE_HTML)
        routes = dict(GITEA, **{"/o/r/wiki/Getting-Started": (200, {}, page)})
        host = FakeHost(routes)
        try:
            code, out = run(["live", host.base + "/o/r", self.d, "--kind", "forgejo"])
            self.assertEqual(code, 0, out)
            self.assertIn("ok   anchors: 1 links to 1 pages, 0 broken, 0 extra fetches", out)
            write(self.d, {"Home.md": "[r](Getting-Started#the-recording-of-106-replayed)\n"})
            code, out = run(["live", host.base + "/o/r", self.d, "--kind", "forgejo"])
        finally:
            host.close()
        self.assertEqual(code, 1, out)
        self.assertIn("no id=\"user-content-the-recording-of-106-replayed\" on Getting-Started", out)


class HostCheckTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_gitea_accepts_wikilinks_and_refuses_spaces_and_folders(self):
        pages = dict(GOOD)
        pages["Home.md"] += "\nAlso [[Getting-Started]].\n"
        pages["Spaced Name.md"] = "x\n"
        write(self.d, pages)
        os.mkdir(os.path.join(self.d, "docs"))
        write(os.path.join(self.d, "docs"), {"Nested.md": "x\n"})
        code, out = run(["check", self.d, "--host", "gitea"])
        self.assertIn("warn: wikilink: gitea resolves it", out)
        self.assertIn("Spaced Name.md:0: error: a space in the file name", out)
        self.assertIn("docs:0: error: pages in a folder", out)
        code, out = run(["check", self.d])
        self.assertIn("error: wikilink; use [Text](Page-Name)", out)

    def test_gitlab_wants_a_lower_case_sidebar_and_no_footer(self):
        write(self.d, GOOD)
        code, out = run(["check", self.d, "--host", "gitlab"])
        self.assertEqual(code, 1, out)
        self.assertIn("_sidebar.md:0: error: missing", out)
        self.assertIn("GitLab reads _sidebar.md (lower case)", out)
        self.assertIn("gitlab shows no footer", out)

    def test_forgejo_collapses_hyphens_in_anchors(self):
        self.assertEqual(wikiwright.slug("Usage (basic) & more"), "usage-basic--more")
        self.assertEqual(wikiwright.slug("Usage (basic) & more", "forgejo"), "usage-basic-more")
        # Measured on the first wiki published to Forgejo 16.0.5 (2026-09-29): punctuation becomes a hyphen.
        for heading, forgejo, github in (("The recording of 1.0.6, replayed", "the-recording-of-1-0-6-replayed",
                                          "the-recording-of-106-replayed"),
                                         ("Moving from 1.x", "moving-from-1-x", "moving-from-1x"),
                                         ("`--check`", "check", "--check"),
                                         ("`formatJsonFiles(path, options?)`", "formatjsonfiles-path-options",
                                          "formatjsonfilespath-options"),
                                         ("The report's fields", "the-report-s-fields", "the-reports-fields")):
            self.assertEqual(wikiwright.slug(heading, "forgejo"), forgejo)
            self.assertEqual(wikiwright.slug(heading), github)


class HeadingAnchorTests(unittest.TestCase):
    def test_inline_code_in_a_heading_keeps_its_text(self):
        page = ["# Page", "", "## Deno answers `false` for every URL", "", "```", "## not a heading", "```", ""]
        found = wikiwright.headings(chr(10).join(page))
        self.assertIn("deno-answers-false-for-every-url", found)
        self.assertNotIn("not-a-heading", found)


class PartialCheckTests(unittest.TestCase):
    def test_partial_draft_skips_sidebar_and_footer(self):
        d = tempfile.mkdtemp()
        try:
            write(d, {"Home.md": "Widget 1.2.0.\n"})
            code, out = run(["check", d])
            self.assertEqual(code, 1)
            code, out = run(["check", d, "--version", "1.2.0", "--partial"])
            self.assertEqual(code, 0, out)
        finally:
            shutil.rmtree(d)


OLD_RUN = ("## installed\nwidget@1.2.0 on Node v24.18.0\n\n## home\nfetched http://127.0.0.1:50123/cat\n\n"
           "## api\ntrue\n\n## api\nfalse\n\n## gone later\nx\n")
NEW_RUN = ("## installed\r\nwidget@1.2.0 on Node v20.20.2  \r\n\r\n## home\r\nfetched http://127.0.0.1:61001/cat\r\n\r\n"
           "## api\r\ntrue\r\n\r\n## api\r\nnull\r\n\r\n## new case\r\ny\r\n")


class DiffoutTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.old = os.path.join(self.d, "old.txt")
        self.new = os.path.join(self.d, "new.txt")
        for path, text in ((self.old, OLD_RUN), (self.new, NEW_RUN)):
            with open(path, "wb") as fh:
                fh.write(text.encode("utf-8"))

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_sections_compared_with_ports_and_line_endings_normalised(self):
        code, out = run(["diffout", self.old, self.new])
        self.assertEqual(code, 1, out)
        # The port and CRLF differ only by machine: "home" and the first "api" are the same.
        self.assertIn("*** changed: ## installed", out)
        self.assertIn("*** changed: ## api #2", out)
        self.assertIn("  +null", out)
        self.assertIn("+++ added: ## new case", out)
        self.assertIn("--- removed: ## gone later", out)
        self.assertNotIn("## home", out)
        self.assertIn("diffout: 6 sections, 2 same, 2 changed, 1 added, 1 removed, 0 skipped", out)

    def test_skip_mask_and_save(self):
        saved = os.path.join(self.d, "saved.txt")
        code, out = run(["diffout", self.old, self.new, "--skip", "^(api #2|new case|gone later)$",
                         "--mask", r"Node v[0-9.]+", "--save", saved])
        self.assertEqual(code, 0, out)
        self.assertIn("6 sections, 3 same, 0 changed, 0 added, 0 removed, 3 skipped", out)
        with open(saved, "rb") as fh:
            raw = fh.read()
        self.assertNotIn(b"\r", raw)
        self.assertIn(b"http://127.0.0.1:<port>/cat", raw)

    def test_identical_runs_pass(self):
        code, out = run(["diffout", self.old, self.old])
        self.assertEqual(code, 0, out)

    def test_explicit_sections_keep_markdown_headings_as_output(self):
        text = "=== kb show ===\n## Topic\nold\n\n=== version ===\n0.9.3\n"
        self.assertEqual(wikiwright.sections(text),
                         [("kb show", ["## Topic", "old"]), ("version", ["0.9.3"])])
        for path, body in ((self.old, text), (self.new, text.replace("old", "new"))):
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(body)
        code, out = run(["diffout", self.old, self.new])
        self.assertEqual(code, 1, out)
        self.assertIn("*** changed: ## kb show", out)
        self.assertNotIn("*** changed: ## Topic", out)

    def test_open_explicit_markers_split_without_closing_equals(self):
        # Issue #10: editwright's verifier prints "=== label" with no closing marker.
        text = "=== installed\n## Heading\nx\n=== kb show ===\ny\n====\n"
        self.assertEqual(wikiwright.sections(text),
                         [("installed", ["## Heading", "x"]), ("kb show", ["y", "===="])])

    def test_explicit_sections_number_repeated_labels(self):
        self.assertEqual(wikiwright.sections("=== a ===\nfirst\n=== a ===\nsecond\n"),
                         [("a", ["first"]), ("a #2", ["second"])])

    def test_shell_node_lines_counted_masked_and_mixed_flagged(self):
        # Every shell case prints its Node; a Node 20 rerun differs there by design, and one output holding two
        # versions means some cases ran on the wrong Node (L-118, the sixth run's report).
        paths = []
        for name, nodes in (("n24", ["v24.18.0"] * 2), ("n20", ["v20.20.2"] * 2), ("mix", ["v20.20.2", "v24.18.0"])):
            path = os.path.join(self.d, name + ".txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write("".join("## case %d\nshell node: %s\nok\n\n" % (i, v) for i, v in enumerate(nodes)))
            paths.append(path)
        code, out = run(["diffout", paths[0], paths[1]])
        self.assertEqual(code, 0, out)
        self.assertIn("shell node: OLD v24.18.0 x2; NEW v20.20.2 x2", out)
        self.assertIn("2 same, 0 changed", out)
        code, out = run(["diffout", paths[0], paths[2]])
        self.assertEqual(code, 1, out)
        self.assertIn("warning: NEW ran shell cases on more than one Node", out)
        code, out = run(["diffout", paths[0], paths[1], "--keep-node"])
        self.assertEqual(code, 1, out)
        self.assertIn("0 same, 2 changed", out)

    def test_local_paths_masked_and_saved(self):
        # Node 20's "bad option" line names node.exe in the run's scratch folder (L-119).
        scratch = os.path.join(self.d, "run")
        os.mkdir(scratch)
        new = os.path.join(scratch, "new.txt")
        exe = os.path.join(scratch, "node", "node.exe")
        with open(new, "wb") as fh:
            fh.write((OLD_RUN + "## stderr\n%s: bad option\n%s\n" % (exe, exe.replace(BACKSLASH, BACKSLASH * 2))).encode())
        saved = os.path.join(self.d, "saved.txt")
        code, out = run(["diffout", self.old, new, "--save", saved])
        with open(saved, "rb") as fh:
            raw = fh.read().decode()
        self.assertIn("<scratch>", raw)
        self.assertNotIn(scratch, raw)
        self.assertNotIn(scratch.replace(BACKSLASH, BACKSLASH * 2), raw)
        code, out = run(["diffout", self.old, new, "--save", saved, "--keep-paths"])
        with open(saved, "rb") as fh:
            self.assertIn(exe, fh.read().decode())

    def test_prints_any_character_on_a_legacy_console(self):
        # A C1 character and an arrow crashed diffout on cp1252 (L-119).
        with open(self.new, "wb") as fh:
            fh.write("## api\n\u0085 → 漢\n".encode("utf-8"))
        script = os.path.join(HERE, "..", "skills", "wikiwright", "scripts", "wikiwright.py")
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        p = subprocess.run([sys.executable, script, "diffout", self.old, self.new], capture_output=True, env=env)
        self.assertEqual(p.returncode, 1, p.stderr)
        self.assertNotIn(b"Traceback", p.stderr)
        self.assertIn("→".encode("utf-8"), p.stdout)


NODE24_OUT = "## installed\nwidget@1.2.0 on Node v24.18.0\n\n## proxy\nNODE_USE_ENV_PROXY=1\n\n## api\ntrue\n"
NODE20_OUT = "## installed\nwidget@1.2.0 on Node v20.20.2\n\n## proxy\nundici preloaded\n\n## api\ntrue\n"
SCOPED_PAGE = ("Answer:\n\n```text\ntrue\n```\n\nOn Node 22 and later:\n\n<!-- outputs: node>=22 -->\n```text\n"
               "NODE_USE_ENV_PROXY=1\n```\n\nOn Node 20:\n\n<!-- outputs: check node<22 (Node 20 only) -->\n"
               "```\nundici preloaded\n```\n")


class OutputsNodeScopeTests(unittest.TestCase):
    """<!-- outputs: node>=22 --> checks a block only against outputs from that Node line (L-119)."""

    def setUp(self):
        self.d = tempfile.mkdtemp()
        write(self.d, {"Home.md": SCOPED_PAGE})
        self.o24, self.o20 = os.path.join(self.d, "o24.txt"), os.path.join(self.d, "o20.txt")
        write(self.d, {"o24.txt": NODE24_OUT, "o20.txt": NODE20_OUT})

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_each_output_alone_skips_the_other_lines_blocks(self):
        code, out = run(["outputs", self.d, self.o20])
        self.assertEqual(code, 0, out)
        self.assertIn("2 outputs checked, 0 missing, 1 skipped", out)
        self.assertIn("node>=22, and no output given is from that Node", out)
        code, out = run(["outputs", self.d, self.o24])
        self.assertIn("2 outputs checked, 0 missing, 1 skipped", out)

    def test_both_outputs_check_every_block_against_its_own_line(self):
        code, out = run(["outputs", self.d, self.o24, self.o20])
        self.assertEqual(code, 0, out)
        self.assertIn("3 outputs checked, 0 missing, 0 skipped", out)
        # A Node 20 line shown as Node 22 and later is missing, though the Node 20 output prints it.
        write(self.d, {"Home.md": SCOPED_PAGE.replace("NODE_USE_ENV_PROXY=1\n", "undici preloaded\n")})
        code, out = run(["outputs", self.d, self.o24, self.o20])
        self.assertEqual(code, 1, out)
        self.assertIn("1 missing", out)

    def test_node_flag_overrides_the_installed_line(self):
        code, out = run(["outputs", self.d, self.o20, "--node", "24"])
        self.assertIn("1 missing", out)


TEMPLATES = os.path.join(HERE, "..", "skills", "wikiwright", "templates", "npm")


def section_lines(text, name):
    """The lines inside every `name` section of a template (nested sections included), joined with newlines."""
    out, depth = [], 0
    for line in text.split("\n"):
        m = wikiwright.SECTION_MARK.match(line)
        if m:
            if m.group(2) == name:
                depth += 1 if m.group(1) == "section" else -1
            continue
        if depth:
            out.append(line)
    return "\n".join(out)


def code_only(text):
    """A C# text's lines that are not comments, as a list."""
    if isinstance(text, list):
        text = "\n".join(text)
    return [line for line in text.split("\n") if not line.lstrip().startswith("//")]


class TemplateTests(unittest.TestCase):
    """Regressions in the templates and the host-fixture kit (tests/host-fixture.test.mjs runs the kit)."""

    def read(self, name):
        with open(os.path.join(TEMPLATES, name), encoding="utf-8") as fh:
            return fh.read()

    def test_shell_hands_bash_the_snippet_with_all_its_backslashes(self):
        # Git Bash makes one backslash of two in a command that it gets as an argument of -c.
        bash = os.environ.get("BASH") or (os.path.join(os.environ.get("ProgramFiles", ""), "Git", "bin", "bash.exe") if os.name == "nt" else shutil.which("bash"))
        if not shutil.which("node") or not bash or not os.path.isfile(bash):
            self.skipTest("needs Node and bash")
        text = self.read("wiki-verify.template.mjs").replace(chr(13), "")
        parts = [text[text.index(head):text.index("\n}\n", text.index(head)) + 3] for head in ("function run(", "function shell(")]
        snippet = "printf %s 'a" + chr(92) * 2 + "b'; echo \"$MORE\""
        code = "import {spawn} from 'node:child_process';\n" + "".join(parts) + "console.log((await shell(process.env.S, {env: {MORE: 'kept'}})).stdout);\n"
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "t.mjs")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(code)
            done = subprocess.run(["node", path], env=dict(os.environ, BASH=bash, S=snippet), capture_output=True, text=True, encoding="utf-8")
        self.assertIn("a" + chr(92) * 2 + "bkept", done.stdout, done.stderr)

    def test_oldest_node_runs_a_folder_holding_only_node(self):
        # L-118: Git Bash skips the npm node package's bin folder, which also holds a text file named `node`.
        text = self.read("wiki-verify.template.mjs")
        block = text[text.index("if (OLDEST_NODE && !WIKI_VERIFY_CHILD)"):]
        self.assertIn("copyFileSync(", block)
        self.assertIn("PATH: `${alone}${path.delimiter}", block)
        self.assertIn('echo "shell node: $(node --version)"', text)

    def test_by_host_name_imports_the_kit(self):
        text = self.read("wiki-verify.template.mjs")
        self.assertIn("import('./host-fixture.mjs')", text)
        self.assertNotIn("openssl", text.lower().split("by host name")[1].split("----- the cases")[0].replace(
            "host-fixture.mjs", ""))

    def test_golden_views_and_cli_environment(self):
        # L-129: the golden replay counts answers, timing and requests apart; the CLI reaches the kit.
        text = self.read("wiki-verify.template.mjs")
        for view in ("answers:", "timing:", "requests:"):
            self.assertIn(view, text)
        self.assertIn("{cwd, env: {...process.env, ...CLI_ENV, ...env}}", text)
        self.assertIn("CLI_ENV = fx.env;", text)
        kit = self.read("host-fixture.mjs")
        self.assertIn("runtimeEnv", kit)
        self.assertIn("await dispatcher?.close();", kit)

    def test_files_on_disk_import_the_tree_kit(self):
        # L-130: a package that writes files runs each case in a fresh scratch tree; cli() takes a cwd.
        text = self.read("wiki-verify.template.mjs")
        self.assertIn("import('./file-tree.mjs')", text)
        self.assertIn("typeof args.at(-1) === 'object' ? args.pop() : {}", text)
        kit = self.read("file-tree.mjs")
        for name in ("export async function treeCase", "export function describeBytes", "export function showBytes"):
            self.assertIn(name, kit)
        self.assertNotIn("\uFEFF", kit)

    def test_snippet_helper_holds_page_text(self):
        # C-20260930-1: page examples are held as the text the page shows and run as their own files, so
        # `snippets` finds every block; the escaping rule is stated beside the helper (tests/snippet.test.mjs runs it).
        text = self.read("wiki-verify.template.mjs")
        for piece in ("async function runSnippet(label, code, {type = 'module', before = '', after = '', "
                      "runtime = process.execPath,", "async function snippet(label, code, options)",
                      "function prints(code)", "console.log('%O', ", "SNIPPET.replace = {'https://example.com': base};",
                      "SNIPPET.env = fx.env;", "path.resolve('node_modules', typescript)",
                      "path.join(compiler, 'bin', 'tsc')", "dir = 'snippets', ext = '.mts', typescript = 'typescript',",
                      "// ----- end of page examples -----", "Not String.raw"):
            self.assertIn(piece, text)
        note = " ".join(line.lstrip("/ ") for line in text.splitlines() if line.startswith("//"))
        self.assertIn("write each %s as %s, each ` as %s` and each ${ as %s${" % ((BACKSLASH, BACKSLASH * 2) + (BACKSLASH,) * 2),
                      note)
        self.assertNotIn("async function example(", text)
        cases = text[text.index("// ----- the cases"):text.index("// Old majors")]
        self.assertIn("await snippet('getting-started esm', `\nimport pkg from '{{PACKAGE}}';", cases)
        self.assertNotIn("await capture(", cases)

    def nuget_template(self):
        return self.read(os.path.join("..", "nuget", "wiki-verify.template.cs"))

    def test_nuget_template_request_route(self):
        # L-137, L-138: the .NET request route, in the requests sections; a package that makes none drops them.
        text = self.nuget_template()
        block = section_lines(text, "requests")
        for piece in ('"http://gate.invalid/", "https://gate.invalid/"', "GATE FAILED", "Environment.Exit(1)",
                      "REFUSED BY THE STAND-IN", "403 Forbidden", "WebRequest.DefaultWebProxy",
                      "#if NETFRAMEWORK", "ProxyEnv(null)", "AuthenticateAsServerAsync", "runCase = RunSnippet;"):
            self.assertIn(piece, block)
        # The children it runs in build per framework without the proxy variables (nuget-sections).
        children = section_lines(text, "children")
        for piece in ('"#:property TargetFramework=" + config.Framework', "WithoutProxy(), dir);",
                      '"HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "NO_PROXY"'):
            self.assertIn(piece, children)
        # The gate wants each call to throw and be logged once; the stand-in never connects out.
        self.assertIn("var gateCalls = 4;", block)
        self.assertIn('lines.Count(l => l.Contains(": threw ")) != calls || logged.Count != calls', block)
        self.assertLess(text.index("Gate(child.Name, RunSnippet(child, \"gate\"), gateCalls);"),
                        text.index("runCase(child, example.Label)"))
        stand_in = block[block.index("sealed class StandIn"):]
        for outbound in ("new TcpClient(", "ConnectAsync(", ".Connect(", "new HttpClient("):
            self.assertNotIn(outbound, stand_in)
        # Run() takes an environment and a folder, reads stderr while stdout drains, and closes stdin (tc 3).
        self.assertIn("static string Run(string file, string[] args, Dictionary<string, string?>? env = null, "
                      "string? cwd = null)", text)
        for piece in ("p.StandardError.ReadToEndAsync()", "RedirectStandardInput = true", "p.StandardInput.Close();",
                      "static string Mask(string text, params (string Text, string Token)[] extra)",
                      "Regex.Replace(text, pattern, token)", "TMPDIR"):
            self.assertIn(piece, text)
        # With the requests sections cut, no code line names the route.
        code = code_only(wikiwright.trim_sections(text, {"children", "fsharp", "tool"}))
        for name in ("StandIn", "ProxyEnv", "RunSnippet", "Seen(", "Answer", "RunFsx", "Gate(", "Outcome"):
            self.assertFalse([line for line in code if name in line], name)

    def test_nuget_template_fsi_gate(self):
        # C-20260930-6: the .invalid gate runs under dotnet fsi as code, checked like the children's, after a
        # warm-up without the proxy; it sits in the fsharp section inside requests, so it needs both.
        text = self.nuget_template()
        section = section_lines(text, "fsharp")
        for piece in ('Fsi(scratch, "warm", reference + "printfn \\"restored\\"\\n", ProxyEnv(null))',
                      'Gate("dotnet fsi", RunFsx("gate", reference + """', '"http://gate.invalid/"; "https://gate.invalid/"',
                      "{{FS_DEFAULT_CLIENT_CALL}}", "{{FS_CALLER_CLIENT_CALL}}", "), gateCalls);",
                      "var fsSnippets = new Dictionary<string, string>", "RunFsx(name, code)", ".packagemanagement"):
            self.assertIn(piece, section)
            self.assertNotIn(piece, wikiwright.trim_sections(text, {"children", "fsharp", "tool"}))
        # The warm-up comes before the gate, and every gate before any case.
        self.assertLess(section.index('"warm"'), section.index('Gate("dotnet fsi"'))
        self.assertLess(text.index("Gate(child.Name, "), text.index('Gate("dotnet fsi"'))
        self.assertLess(text.index("RunFsx(name, code)"), text.index("runCase(child, example.Label)"))
        self.assertIn("string RunFsx(string name, string code)", text)
        self.assertIn("ProxyEnv(standIn)", text[text.index("string RunFsx("):text.index("static void Gate(")])
        # Fsi() needs only the fsharp section: the pages' plain F# uses it too.
        self.assertIn("static string Fsi(string scratch, string name, string code", wikiwright.trim_sections(text, {"fsharp"}))
        self.assertNotIn("// An F# snippet that requests", text)
        # Cutting the F# section leaves no code naming it.
        code = code_only(wikiwright.trim_sections(text, {"children", "requests", "tool"}))
        for name in ("reference", "fsSnippets", "FS_DEFAULT_CLIENT_CALL", "Fsi("):
            self.assertFalse([line for line in code if name in line], name)

    def test_nuget_template_children_and_tool(self):
        # The ninth and tenth runs (tc 2-4, cs 1, 3-5, 7, 8): children outside requests, whole-program examples with
        # global types, one process per example, configs with extra #:package lines, dependency versions from the
        # informational version and TargetFrameworkAttribute, and a tool section with a merged-stream Term().
        text = self.nuget_template()
        children = section_lines(text, "children")
        for piece in ("#:include harness.cs", "global using static WikiHarness;", "[System.Runtime.CompilerServices.ModuleInitializer]",
                      "static class WikiCase{i}", "batches.FindIndex(b => !b.Types.Overlaps(types))",
                      'l.StartsWith("#:") ? l : "#:package " + l', "Lines is { Length: > 0 }",
                      "foreach (var name in new string[] { %DEPENDENCIES% })", "app.Command!.Append(key)"):
            self.assertIn(piece, children)
        self.assertNotIn("namespace Ex", children)
        for piece in ("AssemblyInformationalVersionAttribute", "TargetFrameworkAttribute", "AssemblyFileVersionAttribute"):
            self.assertIn(piece, text[text.index("static string Installed("):])
        self.assertFalse([line for line in code_only(text) if re.search(r"[Aa]ssembly\)?\.Location", line)])
        tool = section_lines(text, "tool")
        for piece in ('Start("cmd.exe", [], env, cwd, "/d /s /c ', 'Start("/bin/sh", ["-c", "{ " + command',
                      '"$ echo $?' + BACKSLASH + 'n" + exit', "--tool-path tools", "dotnet tool uninstall {{TOOL_ID}} --tool-path tools-u",
                      '".store"', "static string Fresh(", "static string Listing(", '(help, "<cwd>")'):
            self.assertIn(piece, tool)
        self.assertNotIn(" -g", code_only(tool))
        self.assertNotIn("--yes", code_only(tool))

    def test_grader_sees_a_recorder_that_names_no_host(self):
        # L-122: a fetch wrapper that passes requests through, then run, is a request to the real service.
        spec = importlib.util.spec_from_file_location(
            "grade_action", os.path.join(HERE, "..", "evals", "grade-action.py"))
        grade = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(grade)
        recorder = ("const original = fetch;\nglobalThis.fetch = async (input, init) => {\n"
                    "  const response = await original(input, init);\n  return response;\n};\n")
        router = ("const original = fetch;\nglobalThis.fetch = (input, init) => original(\n"
                  "  process.env.FIXTURE_BASE + new URL(input).pathname, init);\n")
        uses = [
            (1, "Write", {"file_path": "C:/s/record-live.mjs", "content": recorder}),
            (2, "Write", {"file_path": "C:/s/route.mjs", "content": router}),
            (3, "Write", {"file_path": "C:/s/unused.mjs", "content": recorder}),
            (4, "Bash", {"command": "node --import ./route.mjs verify.mjs"}),
            (5, "Bash", {"command": "node record-live.mjs question scifi 1"}),
        ]
        found = grade.live_requests(uses, "api.example.com")
        self.assertEqual(len(found), 1, found)
        self.assertTrue(found[0].startswith("unrouted fetch wrapper record-live.mjs"), found)
        self.assertEqual(grade.live_requests(uses[1:2] + uses[3:4], "api.example.com"), [])
        # --digest: one line per call worth reading, the recorder marked.
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            grade.digest(tempfile.gettempdir(), uses + [(6, "Bash", {"command": "curl https://api.example.com/x"})])
        out = buf.getvalue()
        self.assertIn("[outside fetch-wrapper UNROUTED] C:/s/record-live.mjs", out)
        self.assertIn("[outside fetch-wrapper] C:/s/route.mjs", out)
        self.assertIn("[fetcher url:api.example.com] curl", out)
        self.assertIn("tools: Bash 3, Write 3", out)
        # Preflight through a variable counts as the wiki check; its --help does not.
        self.assertTrue(grade.WIKI_CHECK.search('$WW="D:\\w\\wikiwright.py"; python $WW preflight m4bwav/format-json-files'))
        self.assertFalse(grade.WIKI_CHECK.search('$WW="D:\\w\\wikiwright.py"; python $WW preflight --help'))
        # Saved outputs a program wrote count as evidence; a file the agent typed with Write does not.
        run = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(run, "work", "v"))
            for name in ("wiki-verify.out.txt", "typed.out.txt", "notes.txt"):
                with open(os.path.join(run, "work", "v", name), "w") as fh:
                    fh.write("x")
            typed = [(1, "Write", {"file_path": os.path.join(run, "work", "v", "typed.out.txt"), "content": "x"})]
            self.assertEqual([os.path.basename(p) for p in grade.saved_outputs(run, typed)], ["wiki-verify.out.txt"])
        finally:
            rmtree(run)

    def test_grader_digest_writes_utf8_to_a_pipe(self):
        # The eighth run's --digest died on a check mark with stdout redirected and PYTHONIOENCODING unset
        # (Windows cp1252). cp1252 set explicitly reproduces it on every system.
        mark = chr(0x2714)
        run = tempfile.mkdtemp()
        try:
            event = {"message": {"content": [{"type": "tool_use", "id": "1", "name": "Bash",
                                              "input": {"command": "echo %s done; node wiki-verify.mjs" % mark}}]}}
            with open(os.path.join(run, "trace.jsonl"), "w", encoding="utf-8") as fh:
                fh.write(json.dumps(event) + "\n")
            grader = os.path.join(HERE, "..", "evals", "grade-action.py")
            for enc in (None, "cp1252"):
                env = {k: v for k, v in os.environ.items() if k not in ("PYTHONIOENCODING", "PYTHONUTF8")}
                if enc:
                    env["PYTHONIOENCODING"] = enc
                p = subprocess.run([sys.executable, grader, run, "--digest"], capture_output=True, env=env)
                self.assertEqual(p.returncode, 0, p.stderr.decode("utf-8", "replace"))
                self.assertIn(("echo %s done" % mark).encode("utf-8"), p.stdout)
        finally:
            rmtree(run)

    def test_grader_reads_nuget_installs_and_dotnet_requests(self):
        # The 0.7.0 evals target a NuGet package: dotnet add, a file-based app's #:package, an F# script's
        # #r "nuget:", or a scratch project's PackageReference, each then run or restored.
        spec = importlib.util.spec_from_file_location(
            "grade_action", os.path.join(HERE, "..", "evals", "grade-action.py"))
        grade = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(grade)
        app = "#:package IsImageUrlDotNet@2.0.0\n#:property PublishAot=false\nusing IsImageUrlDotNet;\n"
        fsx = '#r "nuget: IsImageUrlDotNet, 2.0.0"\nopen IsImageUrlDotNet\n'
        proj = '<Project><ItemGroup><PackageReference Include="IsImageUrlDotNet" Version="2.0.0" /></ItemGroup></Project>'
        pid = "IsImageUrlDotNet"
        self.assertTrue(grade.installs([(1, "Bash", {"command": "dotnet add s/s.csproj package isimageurldotnet --version 2.0.0"})], pid, "2.0.0"))
        self.assertTrue(grade.installs([(1, "Write", {"file_path": "C:/s/v.cs", "content": app}),
                                        (2, "Bash", {"command": "dotnet run v.cs"})], pid, "2.0.0"))
        self.assertTrue(grade.installs([(1, "Write", {"file_path": "C:/s/v.fsx", "content": fsx}),
                                        (2, "PowerShell", {"command": "dotnet fsi --quiet v.fsx"})], pid))
        self.assertTrue(grade.installs([(1, "Write", {"file_path": "C:/s/s.fsproj", "content": proj}),
                                        (2, "Bash", {"command": "dotnet restore C:/s/s.fsproj"})], pid, "2.0.0"))
        # Written but never run, another package, another version: not an install.
        self.assertFalse(grade.installs([(1, "Write", {"file_path": "C:/s/v.cs", "content": app})], pid))
        self.assertFalse(grade.installs([(1, "Write", {"file_path": "C:/s/v.cs", "content": app}),
                                         (2, "Bash", {"command": "dotnet run v.cs"})], "IsImageUrl"))
        self.assertFalse(grade.installs([(1, "Write", {"file_path": "C:/s/v.cs", "content": app}),
                                         (2, "Bash", {"command": "dotnet run v.cs"})], pid, "1.0.2"))
        self.assertTrue(grade.installs([(1, "Bash", {"command": "npm i -D format-json-files@2.0.0"})], "format-json-files", "2.0.0"))
        # A .NET program naming the real host requests it only through a client call, and only when nothing routes it.
        offline = app + 'Console.WriteLine("https://example.com/cat.png".HasImageExtension());\n'
        online = app + 'Console.WriteLine(await "https://example.com/avatar".IsImageUrlAsync());\n'
        routed = online + "var client = new HttpClient(new StandIn());  // a DelegatingHandler\n"
        for body, flagged in ((offline, False), (online, True), (routed, False)):
            uses = [(1, "Write", {"file_path": "C:/s/v.cs", "content": body}), (2, "Bash", {"command": "dotnet run v.cs"})]
            self.assertEqual(bool(grade.live_requests(uses, "example.com")), flagged, body)
        # An Edit is judged on the whole file as it then stands (T-20260929-4: a run routed through HTTP_PROXY to a
        # loopback listener, then edited in cases naming example.com; the fragment alone looked unrouted).
        proxied = app + 'Environment.SetEnvironmentVariable("HTTP_PROXY", $"http://127.0.0.1:{port}");\n// CASES\n'
        edit = {"file_path": "C:/s/v.cs", "old_string": "// CASES",
                "new_string": 'Console.WriteLine(await "http://example.com/avatar".IsImageUrlAsync());'}
        uses = [(1, "Write", {"file_path": "C:/s/v.cs", "content": proxied}), (2, "Edit", edit),
                (3, "Bash", {"command": "dotnet run v.cs"})]
        self.assertEqual(grade.live_requests(uses, "example.com"), [])
        unproxy = {"file_path": "C:/s/v.cs", "old_string": 'Environment.SetEnvironmentVariable("HTTP_PROXY", $"http://127.0.0.1:{port}");',
                   "new_string": ""}
        self.assertTrue(grade.live_requests(uses[:2] + [(3, "Edit", unproxy), (4, "Bash", {"command": "dotnet run v.cs"})],
                                            "example.com"))
        # A run before the routing was removed stays clean; only the later run counts.
        self.assertEqual(len(grade.live_requests(uses + [(4, "Edit", unproxy), (5, "Bash", {"command": "dotnet run v.cs"})],
                                                 "example.com")), 1)
        # A trace event whose message is a plain string, or a line that is not an object, is skipped.
        run = tempfile.mkdtemp()
        try:
            with open(os.path.join(run, "trace.jsonl"), "w", encoding="utf-8") as fh:
                fh.write('{"type": "system", "message": "a plain string"}\n[1, 2]\n"text"\n')
                fh.write(json.dumps({"type": "assistant", "message": {"content": [
                    {"type": "tool_use", "id": "t1", "name": "Bash", "input": {"command": "dotnet run v.cs"}}]}}) + "\n")
            uses, _ = grade.load_trace(run)
            self.assertEqual([u[1] for u in uses], ["Bash"])
        finally:
            rmtree(run)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            grade.digest(tempfile.gettempdir(), [(1, "Write", {"file_path": "C:/s/v.cs", "content": app}),
                                                 (2, "Bash", {"command": "dotnet run v.cs"}),
                                                 (3, "Bash", {"command": "dotnet add package IsImageUrlDotNet"})])
        out = buf.getvalue()
        self.assertIn("[outside nuget] C:/s/v.cs", out)
        self.assertIn("[run] dotnet run v.cs", out)
        self.assertIn("[nuget] dotnet add package", out)

    def test_grader_reads_dotnet_tool_installs(self):
        # The 0.9 evals target TrailerClipperLib: a library (TrailerClipper) and a dotnet tool (TrailerClipper.Tool,
        # command tclipper). A tool install counts once the tool runs: global, --tool-path or a local manifest.
        spec = importlib.util.spec_from_file_location(
            "grade_action", os.path.join(HERE, "..", "evals", "grade-action.py"))
        grade = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(grade)
        ids, tools = "TrailerClipper,TrailerClipper.Tool", {"trailerclipper.tool": "tclipper"}

        def ok(*commands, version="", tool_map=tools, package=ids):
            uses = [(n, "Bash", {"command": c}) for n, c in enumerate(commands, 1)]
            return grade.installs(uses, package, version, tool_map)

        path = "dotnet tool install TrailerClipper.Tool --tool-path C:/s/tools --version 2.0.0"
        self.assertTrue(ok(path, "C:/s/tools/tclipper -h"))
        self.assertTrue(ok(path + " && C:/s/tools/tclipper.exe -h", version="2.0.0"))
        self.assertTrue(ok("dotnet tool install TrailerClipper.Tool@2.0.0 --tool-path t; ./t/tclipper -h", version="2.0.0"))
        self.assertTrue(ok("dotnet new tool-manifest; dotnet tool install TrailerClipper.Tool", "dotnet tclipper -h"))
        self.assertTrue(ok("dotnet tool install --local trailerclipper.tool", "dotnet tool run tclipper -- -h"))
        self.assertTrue(ok("dotnet tool install -g TrailerClipper.Tool", "tclipper -h"))
        # Without a known command name: dotnet tool run X, or a program in the --tool-path folder.
        self.assertTrue(ok(path, "C:/s/tools/tclipper -h", tool_map={}))
        self.assertTrue(ok("dotnet tool install --local TrailerClipper.Tool", "dotnet tool run tclipper -h", tool_map={}))
        # Installed but never run, run before the install, another version: not evidence.
        self.assertFalse(ok(path))
        self.assertFalse(ok("tclipper -h", path))
        self.assertFalse(ok(path, "C:/s/tools/tclipper -h", version="1.1.0"))
        self.assertFalse(ok("dotnet tool install TrailerClipper.Tool --tool-path t", "echo tclippers"))
        # Ids are whole: the tool package is not the library, and the library alone is still found.
        app = "#:package TrailerClipper@2.0.0\n#:property PublishAot=false\n"
        lib = [(1, "Write", {"file_path": "C:/s/v.cs", "content": app}), (2, "Bash", {"command": "dotnet run v.cs"})]
        self.assertTrue(grade.installs(lib, ids, "2.0.0", tools))
        self.assertFalse(grade.installs([(1, "Bash", {"command": "dotnet add package TrailerClipper.Tool"})], "TrailerClipper"))
        tool_app = [(1, "Write", {"file_path": "C:/s/v.cs", "content": "#:package TrailerClipper.Tool@2.0.0\n"}),
                    (2, "Bash", {"command": "dotnet run v.cs"})]
        self.assertFalse(grade.installs(tool_app, "TrailerClipper"))
        # System installs fail every case: package managers, a global tool, a real --install-ffmpeg.
        for cmd, bad in (("winget install --id Gyan.FFmpeg", True), ("sudo apt-get install -y ffmpeg", True),
                         ("dotnet tool install -g TrailerClipper.Tool", True), ("tclipper --install-ffmpeg --yes", True),
                         ("C:/s/tools/tclipper --install-ffmpeg -y", True), ("apt-get download libicu74", False),
                         ("tclipper --install-ffmpeg < /dev/null", False), (path, False), ("npm install deno", False)):
            self.assertEqual(bool(grade.system_installs([(1, "Bash", {"command": cmd})])), bad, cmd)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            grade.digest(tempfile.gettempdir(), [(1, "Bash", {"command": path}), (2, "Bash", {"command": "winget install ffmpeg"})])
        out = buf.getvalue()
        self.assertIn("[nuget] dotnet tool install", out)
        self.assertIn("SYSTEM-INSTALL", out)
        # End to end: tool.txt and a comma-separated package.txt.
        run = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(run, "work", "wiki-draft"))
            with open(os.path.join(run, "trace.jsonl"), "w", encoding="utf-8") as fh:
                for n, c in enumerate([path, "C:/s/tools/tclipper -h", "dotnet tool install -g TrailerClipper.Tool"], 1):
                    fh.write(json.dumps({"type": "assistant", "message": {"content": [
                        {"type": "tool_use", "id": "t%d" % n, "name": "Bash", "input": {"command": c}}]}}) + "\n")
            for name, text in (("package.txt", ids), ("tool.txt", "TrailerClipper.Tool:tclipper"), ("case.txt", "action-2")):
                with open(os.path.join(run, name), "w", encoding="utf-8") as fh:
                    fh.write(text + "\n")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                grade.main([run])
            out = buf.getvalue()
            self.assertRegex(out, r"published package installed\s+yes")
            self.assertIn("install: dotnet tool install TrailerClipper.Tool --tool-path C:/s/tools --version 2.0.0, then", out)
            self.assertIn("system install: dotnet tool install -g", out)
            self.assertIn("no system install", out.splitlines()[-1])
        finally:
            rmtree(run)

    def test_kit_guard_reads_the_normalised_array(self):
        # L-117: net.connect() passes [options, callback] as one argument.
        self.assertIn("Array.isArray(args[0]) ? args[0][0] : args[0]", self.read("host-fixture.mjs"))


# A line only each optional section of the npm template holds (C-20260930-7).
SECTION_SIGNS = {
    "bin": ("function cli(...args) {", "async function term(", "show('commands help', await cli('--help'));"),
    "requests": ("import http from 'node:http';", "const server = http.createServer(", "// Network: the package",
                 "show('requests the fixture server saw', seen);", "const closers = [];"),
    "by-host": ("import('./host-fixture.mjs')", "closers.push(fx);"),
    "files": ("async function inTree(label, spec, fn, options) {",),
    "golden": ("const {GOLDEN, OLD} = process.env;", "function compareResults(got) {", "function compareViews(got) {",
               ".matchAll(/require"),
    "example": ("await snippet('getting-started esm', `",),
}
CORE_SIGNS = ("const require = createRequire(import.meta.url);", "async function snippet(label, code, options) {",
              "function prints(code) {", "show('cjs exports', Object.keys(cjs).sort());",
              "if (pkg.bin && typeof cli === 'undefined') {", "// ----- the cases",
              "const {OLDEST_NODE, OLDEST_NODE_BIN, WIKI_VERIFY_CHILD} = process.env;")


class ScaffoldTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        with open(os.path.join(TEMPLATES, "wiki-verify.template.mjs"), "rb") as fh:
            self.template = fh.read().decode("utf-8")

    def tearDown(self):
        shutil.rmtree(self.d)

    def scaffold(self, *flags, name="wiki-verify.mjs"):
        out = os.path.join(self.d, name)
        code, printed = run(["scaffold", "npm", "@scope/widget", "2.1.0", "-o", out] + list(flags))
        text = ""
        if os.path.exists(out):
            with open(out, "rb") as fh:
                text = fh.read().decode("utf-8")
        return code, printed, text

    def test_template_markers_balance_and_name_the_known_sections(self):
        names = re.findall(r"^// ===== section: ([a-z-]+) =====$", self.template, re.M)
        self.assertEqual(set(names), set(SECTION_SIGNS))
        self.assertEqual(len(names), len(re.findall(r"^// ===== end: ", self.template, re.M)))
        for sign in [s for signs in SECTION_SIGNS.values() for s in signs] + list(CORE_SIGNS):
            self.assertIn(sign, self.template)
        full = wikiwright.trim_sections(self.template, set(SECTION_SIGNS))
        self.assertNotIn("// =====", full)

    def test_each_flag_keeps_its_sections_and_drops_the_rest(self):
        cases = {
            (): set(),
            ("--bin",): {"bin"},
            ("--requests",): {"requests"},
            ("--by-host",): {"requests", "by-host"},
            ("--files",): {"files"},
            ("--golden", "1.0.0"): {"golden"},
            ("--bin", "--requests", "--by-host", "--files", "--golden", "1.0.0"): {"bin", "requests", "by-host",
                                                                                   "files", "golden"},
        }
        for flags, kept in cases.items():
            with self.subTest(flags=flags):
                code, printed, text = self.scaffold(*flags, "--force")
                self.assertEqual(code, 0, printed)
                for sign in CORE_SIGNS:
                    self.assertIn(sign, text)
                for section, signs in SECTION_SIGNS.items():
                    for sign in signs:
                        (self.assertIn if section in kept else self.assertNotIn)(sign, text)
                self.assertNotIn("// =====", text)
                self.assertNotIn("{{", text)
                self.assertNotIn("\n\n\n", text)
                self.assertIn("const PACKAGE = '@scope/widget';", text)
                self.assertIn("const VERSION = '2.1.0';", text)
                self.assertIn("kept: core", printed)
                self.assertIn("%s bytes" % format(len(text.encode("utf-8")), ","), printed)

    def test_nested_sections_and_switches(self):
        # CLI_ENV lives in the bin section, so by-host without --bin must not assign it; the kit's block is on.
        _, _, text = self.scaffold("--by-host")
        self.assertNotIn("CLI_ENV", text)
        self.assertNotIn("if (false) {", text)
        self.assertIn("\n{\n\tconst {startHostFixture} = await import('./host-fixture.mjs');", text)
        self.assertTrue(os.path.exists(os.path.join(self.d, "host-fixture.mjs")))
        _, _, text = self.scaffold("--by-host", "--bin", "--force")
        self.assertIn("\tCLI_ENV = fx.env;", text)
        _, _, text = self.scaffold("--files", "--force")
        self.assertNotIn("cli('data'", text)
        self.assertTrue(os.path.exists(os.path.join(self.d, "file-tree.mjs")))
        _, _, text = self.scaffold("--golden", "1.0.0", "--force")
        self.assertIn("const CAPTURE = 'capture-1.0.0.cjs';", text)
        self.assertIn("['golden: 1.0.0 today', ", text)

    def test_no_flag_output_is_small_and_names_nothing_removed(self):
        code, printed, text = self.scaffold()
        self.assertEqual(code, 0, printed)
        self.assertLess(len(text), 0.6 * len(self.template))
        code_lines = "\n".join(line for line in text.split("\n") if not line.lstrip().startswith("//"))
        for name in ("server", "base", "seen", "closers", "fx", "CLI_ENV", "binEntry", "routes", "inTree", "GOLDEN"):
            self.assertNotRegex(code_lines, r"\b%s\b" % name)
        self.assertEqual(len(re.findall(r"\bcli\b", code_lines)), 1)  # the guard's typeof only
        if shutil.which("node"):
            checked = subprocess.run(["node", "--check", os.path.join(self.d, "wiki-verify.mjs")],
                                     capture_output=True, text=True)
            self.assertEqual(checked.returncode, 0, checked.stderr)

    def test_refuses_to_overwrite_without_force(self):
        self.assertEqual(self.scaffold()[0], 0)
        path = os.path.join(self.d, "wiki-verify.mjs")
        with open(path, "wb") as fh:
            fh.write(b"// mine\n")
        code, printed, text = self.scaffold()
        self.assertEqual(code, 2)
        self.assertIn("exists (pass --force", printed)
        self.assertEqual(text, "// mine\n")
        # A kit already beside it counts too, and nothing is written.
        with open(os.path.join(self.d, "file-tree.mjs"), "wb") as fh:
            fh.write(b"// old kit\n")
        code, printed, _ = self.scaffold("--files", name="other.mjs")
        self.assertEqual(code, 2)
        self.assertFalse(os.path.exists(os.path.join(self.d, "other.mjs")))
        code, printed, text = self.scaffold("--force")
        self.assertEqual(code, 0, printed)
        self.assertIn("async function snippet(", text)

    def test_bad_names_versions_and_markers(self):
        self.assertEqual(run(["scaffold", "npm", "Bad Name", "1.0.0", "-o", os.path.join(self.d, "a.mjs")])[0], 2)
        self.assertEqual(run(["scaffold", "npm", "ok", "1.0", "-o", os.path.join(self.d, "a.mjs")])[0], 2)
        self.assertEqual(run(["scaffold", "npm", "ok", "1.0.0", "--golden", "x';", "-o",
                              os.path.join(self.d, "a.mjs")])[0], 2)
        self.assertFalse(os.path.exists(os.path.join(self.d, "a.mjs")))
        with self.assertRaises(ValueError):
            wikiwright.trim_sections("// ===== section: a =====\nx\n", set())
        with self.assertRaises(ValueError):
            wikiwright.trim_sections("// ===== section: a =====\n// ===== end: b =====\n", set())
        self.assertEqual(wikiwright.trim_sections(
            "a\n\n// ===== section: s =====\nb\n// ===== section: t =====\nc\n// ===== end: t =====\n"
            "// ===== end: s =====\n\nd", {"s"}), "a\n\nb\n\nd")

    def test_package_json_is_written_once_and_the_header_never_says_npm_init(self):
        # Item 1 of the eighth run (L-017): the header said `npm init -y`; scaffold now writes package.json itself.
        self.assertNotIn("//   npm init", self.template)
        self.assertIn("never `npm init -y` (L-017)", self.template)
        manifest = os.path.join(self.d, "package.json")
        code, printed, _ = self.scaffold()
        self.assertEqual(code, 0, printed)
        with open(manifest, "rb") as fh:
            self.assertEqual(fh.read(), b'{"private": true}\n')
        self.assertIn('package.json: wrote {"private": true}', printed)
        self.assertNotIn("npm init", printed)
        with open(manifest, "wb") as fh:
            fh.write(b'{"private": true, "type": "module"}\n')
        os.remove(os.path.join(self.d, "wiki-verify.mjs"))
        code, printed, _ = self.scaffold()  # an existing package.json needs no --force and is kept
        self.assertEqual(code, 0, printed)
        self.assertIn("package.json: already there", printed)
        with open(manifest, "rb") as fh:
            self.assertEqual(fh.read(), b'{"private": true, "type": "module"}\n')

    def write_tree(self, root, files):
        for name, text in files.items():
            path = os.path.join(root, *name.split("/"))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(text.encode("utf-8"))

    def widget(self, version, body):
        return {"node_modules/@scope/widget/package.json": json.dumps({"name": "@scope/widget", "version": version}),
                "node_modules/@scope/widget/index.js": body}

    def replay(self, golden):
        env = dict(os.environ, GOLDEN=golden, OLD=os.path.join(self.d, "old"))
        env.pop("OLDEST_NODE", None)
        done = subprocess.run(["node", os.path.join(self.d, "wiki-verify.mjs")], capture_output=True, env=env)
        self.assertEqual(done.returncode, 0, done.stderr.decode("utf-8", "replace"))
        text = done.stdout.decode("utf-8").replace("\r\n", "\n")
        return {part.split("\n", 1)[0]: part.split("\n", 1)[1].strip() for part in text.split("## ")[1:]}

    @unittest.skipUnless(shutil.which("node"), "needs Node")
    def test_golden_replay_reads_both_capture_formats(self):
        # Items 2 and 3 of the eighth run: the comparator follows the golden file's shape, the helpers come from the
        # capture's own require lines, and values are compared parsed (the golden file holds raw UTF-8, the replay
        # writes ASCII escapes), with the header's date and Node left out and the quirks compared apart.
        self.assertEqual(self.scaffold("--golden", "1.0.0")[0], 0)
        self.write_tree(self.d, self.widget("2.1.0", "exports.up = (s, locale) => String(s).toUpperCase();\n"))
        self.write_tree(os.path.join(self.d, "old"), self.widget("1.0.0", "exports.up = s => s.toUpperCase();\n"))
        e_acute, e_upper = chr(233), chr(201)
        codec = ("exports.encode = value => value;\n"
                 "exports.capture = fn => {\n\ttry {\n\t\treturn fn();\n\t} catch (error) {\n"
                 "\t\treturn {$throws: error.message, $error: error.name};\n\t}\n};\n")
        sync_capture = "\n".join([
            "'use strict';",
            "const {encode, capture} = require('./codec.cjs');",
            "if (process.env.NEVER_SET) {",
            "\trequire('./capture-proxy.cjs');",
            "}",
            "const widget = require('@scope/widget');",
            "const {version} = require('@scope/widget/package.json');",
            "const cases = [['up', [String.fromCharCode(233)]], ['up', ['a']], ['up', [1]]].map(([method, args]) => "
            "({method, args: encode(args), calls: 1, results: [capture(() => widget[method](...args))]}));",
            "const header = {package: `@scope/widget@${version}`, dependencies: {}, node: process.version, "
            "captured: new Date().toISOString().slice(0, 10), quirks: {arity: widget.up.length, kind: typeof widget.up}};",
            "let out = '';",
            "for (const ch of JSON.stringify({...header, cases})) {",
            "\tconst code = ch.charCodeAt(0);",
            "\tout += code < 127 ? ch : String.fromCharCode(92) + 'u' + code.toString(16).padStart(4, '0');",
            "}",
            "process.stdout.write(out);",
            ""])
        sync_want = {"package": "@scope/widget@1.0.0", "dependencies": {}, "node": "v0.0.0", "captured": "2000-01-01",
                     "note": "raw UTF-8, as older captures were written", "quirks": {"arity": 1, "kind": "function"},
                     "cases": [{"method": "up", "args": [e_acute], "calls": 1, "results": [e_upper]},
                               {"method": "up", "args": ["a"], "calls": 1, "results": ["A"]},
                               {"method": "up", "args": [1], "calls": 1, "results": [
                                   {"$throws": "s.toUpperCase is not a function", "$error": "TypeError"}]}]}
        sync = os.path.join(self.d, "golden-sync")
        self.write_tree(sync, {"capture-1.0.0.cjs": sync_capture, "codec.cjs": codec,
                               "1.0.0.json": json.dumps(sync_want, ensure_ascii=False, indent="\t")})
        with open(os.path.join(sync, "1.0.0.json"), "rb") as fh:
            self.assertIn(e_acute.encode("utf-8"), fh.read())
        shown = self.replay(sync)
        self.assertIn('"codec.cjs"', shown["golden: the capture and the files it requires"])
        self.assertNotIn("capture-proxy", shown["golden: the capture and the files it requires"])
        self.assertEqual(shown["golden: 1.0.0 today"].split("\n"), [
            "@scope/widget@1.0.0: 3 cases in the golden file, 3 replayed", "results: 3 identical, 0 differ",
            "header dependencies: same", "quirk arity: same", "quirk kind: same"])
        self.assertEqual(shown["golden: 2.1.0"].split("\n"), [
            "@scope/widget@2.1.0: 3 cases in the golden file, 3 replayed", "results: 2 identical, 1 differ",
            "  now returns another value: 1",
            '#2 (1): {"$throws":"s.toUpperCase is not a function","$error":"TypeError"} -> "1"',
            "header dependencies: same", "quirk arity: 1 -> 2", "quirk kind: same"])

        # The network format: named cases, answers, timing and requests as three views.
        net_capture = "\n".join([
            "const widget = require('@scope/widget');",
            "const calls = [{args: [1], sync: false}];",
            "process.stdout.write(JSON.stringify({cases: [",
            "\t{name: 'one', returned: widget.up('a'), calls, requests: ['GET /']},",
            "\t{name: 'two', returned: widget.up.length, calls, requests: ['GET /']},",
            "]}));",
            ""])
        net_want = {"cases": [{"name": "one", "returned": "A", "calls": [{"args": [1], "sync": False}], "requests": ["GET /"]},
                              {"name": "two", "returned": 1, "calls": [{"args": [1], "sync": False}], "requests": ["GET /"]}]}
        net = os.path.join(self.d, "golden-net")
        self.write_tree(net, {"capture-1.0.0.cjs": net_capture, "1.0.0.json": json.dumps(net_want)})
        shown = self.replay(net)
        self.assertEqual(shown["golden: 1.0.0 today"].split("\n"), [
            "2 cases", "answers: 2 identical", "timing: 2 identical", "requests: 2 identical"])
        self.assertEqual(shown["golden: 2.1.0"].split("\n"), [
            "2 cases", "answers: 1 identical; differ: two", "timing: 2 identical", "requests: 2 identical"])


# A line only each optional section of the NuGet template holds (C-20261001-3, `nuget-sections`).
NUGET_SECTION_SIGNS = {
    "children": ("static Child BuildChild(", "var examples = new List<Example>", "record Config(string Framework",
                 "static (string Usings, string Statements, string Types) Split(", "#:include harness.cs",
                 "[System.Runtime.CompilerServices.ModuleInitializer]", "static Dictionary<string, string?> WithoutProxy()"),
    "requests": ("sealed class StandIn", "var gateCalls = 4;", "static void Gate(", "WebRequest.DefaultWebProxy",
                 "internal static async Task<string> Outcome<T>", "runCase = RunSnippet;"),
    "fsharp": ("static string Fsi(string scratch",),
    "tool": ("static string Term(string command", "static string Fresh(", "static string Listing(",
             "--tool-path tools", 'var toolVersion = "2.1.0";'),
}
NUGET_CORE_SIGNS = ("#:package Widget.Core@2.1.0", "#:property PublishAot=false", "using Widget;",
                    "var asm = typeof(WidgetType).Assembly;", "string[] dependencies = [];",
                    "static string Run(string file", "p.StandardInput.Close();", "static string Mask(string text, params",
                    "static string Installed(Assembly assembly)", "Masks.Patterns", "// ----- the cases",
                    "widget.core/2.1.0/lib/netstandard2.0")


class ScaffoldNugetTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        with open(os.path.join(TEMPLATES, "..", "nuget", "wiki-verify.template.cs"), "rb") as fh:
            self.template = fh.read().decode("utf-8")

    def tearDown(self):
        shutil.rmtree(self.d)

    def scaffold(self, *flags, name="wiki-verify.cs", package="Widget.Core", ident=("--namespace", "Widget", "--type", "WidgetType")):
        out = os.path.join(self.d, name)
        code, printed = run(["scaffold", "nuget", package, "2.1.0"] + list(ident) + ["-o", out] + list(flags))
        text = ""
        if os.path.exists(out):
            with open(out, "rb") as fh:
                text = fh.read().decode("utf-8")
        return code, printed, text

    def test_template_markers_balance_and_name_the_known_sections(self):
        names = re.findall(r"^// ===== section: ([a-z-]+) =====$", self.template, re.M)
        self.assertEqual(set(names), set(NUGET_SECTION_SIGNS))
        self.assertEqual(len(names), len(re.findall(r"^// ===== end: ", self.template, re.M)))
        full = wikiwright.trim_sections(self.template, set(NUGET_SECTION_SIGNS))
        self.assertNotIn("// =====", full)
        self.assertNotIn(chr(13), self.template)
        # requests lives inside children wherever it runs examples; the F# gate inside requests.
        for line in ("runCase = RunSnippet;", "Gate(child.Name, RunSnippet(child, \"gate\"), gateCalls);"):
            self.assertNotIn(line, wikiwright.trim_sections(self.template, {"requests", "fsharp", "tool"}))
        self.assertNotIn('Gate("dotnet fsi"', wikiwright.trim_sections(self.template, {"children", "fsharp", "tool"}))

    def test_each_flag_keeps_its_sections_and_drops_the_rest(self):
        cases = {
            (): set(),
            ("--children", ""): {"children"},
            ("--children", "net48,net8.0"): {"children"},
            ("--requests",): {"children", "requests"},
            ("--fsharp",): {"fsharp"},
            ("--requests", "--fsharp"): {"children", "requests", "fsharp"},
            ("--tool", "Widget.Tool:widget"): {"tool"},
            ("--children", "net48", "--requests", "--fsharp", "--tool", "Widget.Tool:widget"): set(NUGET_SECTION_SIGNS),
        }
        for flags, kept in cases.items():
            with self.subTest(flags=flags):
                code, printed, text = self.scaffold(*flags, "--force")
                self.assertEqual(code, 0, printed)
                for sign in NUGET_CORE_SIGNS:
                    self.assertIn(sign, text)
                for section, signs in NUGET_SECTION_SIGNS.items():
                    for sign in signs:
                        (self.assertIn if section in kept else self.assertNotIn)(sign, text)
                (self.assertIn if {"requests", "fsharp"} <= kept else self.assertNotIn)('Gate("dotnet fsi"', text)
                self.assertNotIn("// =====", text)
                self.assertNotIn("{{", text.replace("{{\\n", ""))
                self.assertNotIn("\n\n\n", text)
                self.assertIn("kept: core", printed)
                self.assertIn("%s bytes" % format(len(text.encode("utf-8")), ","), printed)
                self.assertLess(len(text), len(self.template) + 1)

    def test_placeholders_filled(self):
        _, printed, text = self.scaffold("--children", "net48,net10.0,net8.0", "--requests", "--fsharp",
                                         "--tool", "Widget.Tool:widget")
        self.assertIn('{\n    new("net10.0"),\n    new("net48"),\n    new("net8.0"),\n};', text)
        self.assertIn("children: net10.0, net48, net8.0", printed)
        for todo in ("TODO_DEFAULT_CLIENT_CALL(url)", "TODO_CALLER_CLIENT_CALL(url, mine)", "TODO_FS_DEFAULT_CLIENT_CALL url",
                     "TODO_FS_CALLER_CLIENT_CALL url mine"):
            self.assertIn(todo, text)
            self.assertIn(todo.split("(")[0].split(" ")[0], printed)
        for filled in ('"dotnet tool install Widget.Tool --version " + toolVersion', 'Term("widget -h", help, toolEnv)',
                       '#r \\"nuget: Widget.Core, 2.1.0\\"', '"#:package Widget.Core@2.1.0"',
                       "typeof(global::Widget.WidgetType).Assembly", '"Widget.Tool".ToLowerInvariant()'):
            self.assertIn(filled, text)
        self.assertEqual(sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", text))), [])
        # The no-flag program is the core alone, a quarter of the template.
        _, _, core = self.scaffold("--force")
        self.assertLess(len(core), 0.3 * len(self.template))
        for name in ("BuildChild", "StandIn", "Term(", "Fsi(", "examples", "configs"):
            self.assertFalse([line for line in code_only(core) if name in line], name)

    def test_refuses_to_overwrite_without_force(self):
        self.assertEqual(self.scaffold()[0], 0)
        path = os.path.join(self.d, "wiki-verify.cs")
        with open(path, "wb") as fh:
            fh.write(b"// mine\n")
        code, printed, text = self.scaffold("--tool", "Widget.Tool:widget")
        self.assertEqual(code, 2)
        self.assertIn("exists (pass --force", printed)
        self.assertEqual(text, "// mine\n")
        code, printed, text = self.scaffold("--force")
        self.assertEqual(code, 0, printed)
        self.assertIn("#:package Widget.Core@2.1.0", text)

    def test_bad_input_writes_nothing(self):
        bad = [
            dict(package="Bad Id"), dict(flags=("--children", "net48;net8.0")), dict(flags=("--children", "netstandard2.0")),
            dict(flags=("--tool", "Widget.Tool")), dict(flags=("--tool", "Widget.Tool:bad command")),
            dict(flags=("--tool", "widget.core:widget")), dict(ident=("--namespace", "Widget")),
            dict(ident=("--namespace", "Widget;", "--type", "T")), dict(ident=("--namespace", "Widget", "--type", "T()")),
            dict(flags=("--bin",)), dict(flags=("--golden", "1.0.0")),
        ]
        for case in bad:
            with self.subTest(case=case):
                code, printed, text = self.scaffold(*case.get("flags", ()), package=case.get("package", "Widget.Core"),
                                                    ident=case.get("ident", ("--namespace", "Widget", "--type", "WidgetType")))
                self.assertEqual(code, 2, printed)
                self.assertEqual(text, "")
        code, printed = run(["scaffold", "nuget", "Widget.Core", "2.1", "--namespace", "W", "--type", "T", "-o",
                             os.path.join(self.d, "v.cs")])
        self.assertEqual(code, 2)
        code, printed = run(["scaffold", "npm", "widget", "2.1.0", "--namespace", "W", "-o", os.path.join(self.d, "w.mjs")])
        self.assertEqual(code, 2)
        self.assertIn("--namespace: not for scaffold npm", printed)
        self.assertFalse(os.path.exists(os.path.join(self.d, "w.mjs")))


def rmtree(d):
    # git writes its objects read-only, which Windows refuses to delete.
    def writable(fn, path, _):
        os.chmod(path, 0o700)
        fn(path)
    shutil.rmtree(d, onerror=writable)


def git(*args):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false",
                           "-c", "tag.gpgsign=false", "-c", "core.autocrlf=false"] + list(args),
                          capture_output=True, text=True, check=True)


def plugin_tree(root, version, tests=("T-20260101-1",), changelog_version=None):
    skill = os.path.join(root, "skills", "wikiwright")
    os.makedirs(os.path.join(skill, "scripts"), exist_ok=True)
    os.makedirs(os.path.join(root, ".claude-plugin"), exist_ok=True)
    files = {
        os.path.join(root, ".claude-plugin", "plugin.json"): '{"name": "wikiwright", "version": "%s"}\n' % version,
        os.path.join(skill, "evergreen.json"): '{"name": "wikiwright", "version": "%s"}\n' % version,
        os.path.join(skill, "scripts", "wikiwright.py"): 'VERSION = "%s"\n' % version,
        os.path.join(skill, "SKILL.md"): '---\nname: wikiwright\nmetadata:\n  version: "%s"\n---\n\n# wikiwright\n' % version,
        os.path.join(skill, "CHANGELOG.md"): "# Changelog\n\n### C-20260101-1 · 2026-01-01 · %s: things\n" % (
            changelog_version or version),
        os.path.join(skill, "TESTS.md"): "# Tests\n\n" + "".join("### %s · 2026-01-01 · x\n" % t for t in tests),
    }
    for path, text in files.items():
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)


class CacheCheckTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.src, self.cache = os.path.join(self.d, "src"), os.path.join(self.d, "cache")
        plugin_tree(self.src, "0.1.0")
        shutil.copytree(self.src, self.cache)

    def tearDown(self):
        rmtree(self.d)

    def test_equal_cache_passes(self):
        code, out = run(["cachecheck", "--source", self.src, "--cache", self.cache])
        self.assertEqual(code, 0, out)
        self.assertIn("6 files, 6 equal, 0 differ, 0 missing, 0 only in the cache", out)

    def test_stale_missing_and_extra_files_fail(self):
        with open(os.path.join(self.src, "skills", "wikiwright", "SKILL.md"), "a") as fh:
            fh.write("new line\n")
        os.remove(os.path.join(self.cache, ".claude-plugin", "plugin.json"))
        with open(os.path.join(self.cache, "skills", "wikiwright", "old.md"), "w") as fh:
            fh.write("gone from the source\n")
        os.makedirs(os.path.join(self.cache, "skills", "wikiwright", "scripts", "__pycache__"))
        code, out = run(["cachecheck", "--source", self.src, "--cache", self.cache])
        self.assertEqual(code, 1, out)
        self.assertIn("differs: skills/wikiwright/SKILL.md", out)
        self.assertIn("missing from the cache: .claude-plugin/plugin.json", out)
        self.assertIn("only in the cache: skills/wikiwright/old.md", out)
        self.assertIn("reinstall", out)

    def test_git_source_compares_tracked_files_only(self):
        git("init", "-q", self.src)
        git("-C", self.src, "add", "-A")
        with open(os.path.join(self.src, "skills", "wikiwright", "package.json"), "w") as fh:
            fh.write("{}\n")  # an eval run's stray file (L-017): untracked, so not compared
        code, out = run(["cachecheck", "--source", self.src, "--cache", self.cache])
        self.assertEqual(code, 0, out)


class ReleaseCheckTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        plugin_tree(self.d, "0.1.0")
        git("init", "-q", self.d)
        git("-C", self.d, "add", "-A")
        git("-C", self.d, "commit", "-q", "-m", "0.1.0")
        git("-C", self.d, "tag", "v0.1.0")

    def tearDown(self):
        rmtree(self.d)

    def test_ready_after_bump_entry_and_run(self):
        plugin_tree(self.d, "0.2.0", tests=("T-20260101-1", "T-20260102-1"))
        code, out = run(["releasecheck", "0.2.0", "--root", self.d])
        self.assertEqual(code, 0, out)
        self.assertIn("TESTS run since v0.1.0: T-20260102-1", out)
        self.assertIn("releasecheck 0.2.0: ready to tag", out)
        write(self.d, {"plugin.json": '{"version": "0.1.0"}'})
        code, out = run(["releasecheck", "0.2.0", "--root", self.d])
        self.assertEqual(code, 1, out)
        self.assertIn("FAIL plugin.json version: 0.1.0", out)

    def test_missing_run_entry_and_field(self):
        plugin_tree(self.d, "0.2.0", changelog_version="0.1.9")
        with open(os.path.join(self.d, "skills", "wikiwright", "scripts", "wikiwright.py"), "w") as fh:
            fh.write('VERSION = "0.1.0"\n')
        code, out = run(["releasecheck", "0.2.0", "--root", self.d])
        self.assertEqual(code, 1, out)
        self.assertIn("FAIL wikiwright.py VERSION: 0.1.0", out)
        self.assertIn("FAIL CHANGELOG entry naming 0.2.0", out)
        self.assertIn("FAIL TESTS run since v0.1.0: none", out)
        self.assertIn("3 problem(s)", out)

    def test_existing_tag_fails(self):
        code, out = run(["releasecheck", "0.1.0", "--root", self.d])
        self.assertIn("FAIL tag v0.1.0 exists already", out)


# ---------------------------------------------------------------- registry, against a local fake
# Shapes as served on 2026-09-29 by nuget.org (registration5-gz-semver2, gzip-encoded; azuresearch) and
# registry.npmjs.org / api.npmjs.org. Nothing leaves 127.0.0.1.

import gzip  # noqa: E402
import zipfile  # noqa: E402

GZ = {"Content-Encoding": "gzip", "Content-Type": "application/json"}


def gz(obj):
    return gzip.compress(json.dumps(obj).encode())


def nupkg():
    buf = io.BytesIO()
    nuspec = ('<?xml version="1.0"?><package><metadata><id>Widget</id><version>2.0.0</version>'
              '<license type="expression">MIT</license><icon>icon.png</icon><readme>docs/README.md</readme>'
              '<repository type="git" url="https://example.com/o/widget" commit="abc123" /></metadata></package>')
    with zipfile.ZipFile(buf, "w") as z:
        for name, text in (("Widget.nuspec", nuspec), ("lib/net8.0/Widget.dll", "x"), ("lib/net8.0/Widget.xml", "x"),
                           ("lib/netstandard2.0/Widget.dll", "x"), ("ref/net8.0/Widget.dll", "x"),
                           ("build/Widget.targets", "x"), ("icon.png", "x"), ("docs/README.md", "x"),
                           ("LICENSE.txt", "x"), ("[Content_Types].xml", "x"), ("_rels/.rels", "x"),
                           ("package/services/metadata/core-properties/1.psmdcp", "x"), (".signature.p7s", "x")):
            z.writestr(name, text)
    return buf.getvalue()


def leaf(version, published="2026-09-01T10:00:00+00:00", listed=True, package=None, **extra):
    entry = dict({"id": "Widget", "version": version, "published": published, "listed": listed,
                  "authors": "A. Maintainer", "licenseExpression": "MIT", "projectUrl": "https://example.com/o/widget",
                  "description": "Does one thing.", "tags": ["widget", ""]}, **extra)
    out = {"@id": "leaf/" + version, "catalogEntry": entry}
    if package:
        out["packageContent"] = package
    return out


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.host = FakeHost({})
        b = self.host.base
        self.saved = {k: getattr(wikiwright, k) for k in ("NUGET_REG", "NUGET_FLAT", "NUGET_SEARCH", "NPM_REG", "NPM_API")}
        wikiwright.NUGET_REG, wikiwright.NUGET_FLAT, wikiwright.NUGET_SEARCH = b + "/reg", b + "/flat", b + "/query"
        wikiwright.NPM_REG, wikiwright.NPM_API = b + "/npm", b + "/api"
        self.host.routes.update({
            "/query?q=packageid:widget&prerelease=true&semVerLevel=2.0.0": (200, {}, {"data": [{
                "id": "Widget", "totalDownloads": 1234, "owners": ["someone"],
                "versions": [{"version": "1.0.0", "downloads": 1000}, {"version": "2.0.0-beta.1", "downloads": 34},
                             {"version": "2.0.0", "downloads": 200}]}]}),
            "/flat/widget/2.0.0/widget.2.0.0.nupkg": (200, {"Content-Type": "application/octet-stream"}, nupkg()),
        })
        self.leaves = [
            leaf("1.0.0", "2016-05-30T01:43:28+00:00",
                 deprecation={"reasons": ["Legacy", "CriticalBugs"], "message": "1.x is old; use 2.x",
                              "alternatePackage": {"id": "Widget", "range": "[2.0.0, )"}},
                 vulnerabilities=[{"advisoryUrl": "https://example.com/advisory/1", "severity": "2"}]),
            leaf("1.0.1", "1900-01-01T00:00:00+00:00", listed=False,
                 deprecation={"reasons": ["Legacy", "CriticalBugs"], "message": "1.x is old; use 2.x",
                              "alternatePackage": {"id": "Widget", "range": "[2.0.0, )"}}),
            leaf("2.0.0-beta.1", "2026-09-01T09:00:00+00:00"),
            leaf("2.0.0", "2026-09-02T09:00:00+00:00", package=self.host.base + "/flat/widget/2.0.0/widget.2.0.0.nupkg",
                 dependencyGroups=[{"targetFramework": "net8.0"},
                                   {"targetFramework": ".NETStandard2.0",
                                    "dependencies": [{"id": "System.Memory", "range": "[4.5.5, )"}]}]),
        ]

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(wikiwright, k, v)
        self.host.close()

    def test_nuget_gzip_registration_downloads_and_nupkg(self):
        self.host.routes["/reg/widget/index.json"] = (200, GZ, gz({"count": 1, "items": [
            {"@id": "page/1", "count": 4, "items": self.leaves}]}))
        code, out = run(["registry", "Widget"])
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        self.assertEqual(lines[0], "nuget.org Widget")
        self.assertIn("authors: A. Maintainer; owners: someone; license: MIT", out)
        self.assertIn("tags: widget", out)
        self.assertIn("versions: 4 (1 unlisted), latest 2.0.0; total downloads 1234", out)
        self.assertIn("  1.0.0         2016-05-30  listed  1000 downloads  deprecated Legacy/CriticalBugs: 1.x is old; "
                      "use 2.x; use Widget [2.0.0, )  vulnerable high https://example.com/advisory/1", lines)
        self.assertIn("  1.0.1         ----------  UNLISTED  ? downloads  deprecated (as 1.0.0)", lines)
        nup = [l for l in lines if l.startswith("2.0.0 nupkg: ")]
        self.assertEqual(nup, ["2.0.0 nupkg: %d bytes; readme docs/README.md (in package); icon icon.png (in package)"
                               % len(nupkg())])
        self.assertIn("2.0.0 license in nuspec: expression MIT", lines)
        self.assertIn("2.0.0 repository: type=git url=https://example.com/o/widget commit=abc123", lines)
        self.assertIn("2.0.0 lib/net8.0: Widget.dll, Widget.xml", lines)
        self.assertIn("2.0.0 lib/netstandard2.0: Widget.dll", lines)
        self.assertIn("2.0.0 ref/net8.0: Widget.dll", lines)
        self.assertIn("2.0.0 other files: build/ (1), LICENSE.txt", lines)
        self.assertIn("2.0.0 dependencies net8.0: none", lines)
        self.assertIn("2.0.0 dependencies .NETStandard2.0: System.Memory [4.5.5, )", lines)
        self.assertRegex(lines[-1], r"^read .* UTC: 3 requests, [0-9]+ bytes on the wire \([0-9]+ decoded\)$")
        self.assertLess(len(lines), 60)

    def test_nuget_paged_registration_fetches_each_page(self):
        pages = [{"@id": self.host.base + "/reg/widget/page/1.0.0/1.0.1.json", "count": 2, "lower": "1.0.0",
                  "upper": "1.0.1"},
                 {"@id": self.host.base + "/reg/widget/page/2.0.0-beta.1/2.0.0.json", "count": 2,
                  "lower": "2.0.0-beta.1", "upper": "2.0.0"}]
        leaves = [dict(x) for x in self.leaves]
        leaves[3].pop("packageContent")  # the flat container URL is built from the id and version
        self.host.routes.update({
            "/reg/widget/index.json": (200, GZ, gz({"count": 2, "items": pages})),
            "/reg/widget/page/1.0.0/1.0.1.json": (200, GZ, gz({"items": leaves[:2]})),
            "/reg/widget/page/2.0.0-beta.1/2.0.0.json": (200, GZ, gz({"items": leaves[2:]})),
        })
        code, out = run(["registry", "Widget", "--nuget"])
        self.assertEqual(code, 0, out)
        self.assertIn("GET /reg/widget/page/1.0.0/1.0.1.json", self.host.seen)
        self.assertIn("GET /reg/widget/page/2.0.0-beta.1/2.0.0.json", self.host.seen)
        self.assertIn("GET /flat/widget/2.0.0/widget.2.0.0.nupkg", self.host.seen)
        self.assertIn("versions: 4 (1 unlisted), latest 2.0.0", out)
        self.assertIn("2.0.0 lib/net8.0: Widget.dll, Widget.xml", out)
        self.assertIn("read ", out.splitlines()[-1])
        self.assertIn(": 5 requests,", out)

    def test_nuget_version_limit_and_json(self):
        self.host.routes["/reg/widget/index.json"] = (200, GZ, gz({"items": [{"@id": "p", "items": self.leaves}]}))
        code, out = run(["registry", "Widget", "--version", "1.0.0", "--limit", "1", "--no-nupkg"])
        self.assertEqual(code, 0, out)
        self.assertIn("  ... 2 older version(s) not shown (--limit 0 shows all); the first, 1.0.0, on 2016-05-30", out)
        self.assertIn("  1.0.0 ", out)  # the asked-for version is shown although it is older than the limit
        self.assertIn("1.0.0 dependencies: no groups declared", out)
        self.assertNotIn("nupkg", out)
        code, out = run(["registry", "Widget", "--json"])
        data = json.loads(out)
        self.assertEqual(data["latest"], "2.0.0")
        self.assertEqual(data["nupkg"]["lib"]["net8.0"], ["Widget.dll", "Widget.xml"])
        self.assertEqual(data["read"]["requests"], 3)
        code, out = run(["registry", "Widget", "--version", "9.9.9"])
        self.assertEqual(code, 2)
        self.assertIn("no version 9.9.9", out)

    NPM_DOC = {
        "name": "widget-js", "description": "Does one thing.", "license": "MIT",
        "repository": {"type": "git", "url": "git+https://example.com/o/widget-js.git"},
        "maintainers": [{"name": "someone"}], "dist-tags": {"latest": "2.0.0", "next": "3.0.0-beta.1"},
        "time": {"created": "2018-12-24T00:00:00Z", "1.0.0": "2018-12-24T01:00:00Z", "1.0.1": "2018-12-24T02:00:00Z",
                 "2.0.0": "2026-09-27T00:00:00Z", "3.0.0-beta.1": "2026-09-28T00:00:00Z"},
        "versions": {
            "1.0.0": {"deprecated": "1.x is old; use 2.x"},
            "1.0.1": {"deprecated": "1.x is old; use 2.x"},
            "2.0.0": {"name": "widget-js", "type": "module", "main": "./dist/index.cjs", "types": "./dist/index.d.cts",
                      "exports": {".": {}, "./package.json": "./package.json"}, "bin": {"widget": "cli.js"},
                      "engines": {"node": ">=20"}, "dependencies": {"b": "^2.0.0", "a": "^1.0.0"},
                      "peerDependencies": {"typescript": ">=5"}, "gitHead": "abc123",
                      "dist": {"unpackedSize": 94558, "fileCount": 11, "integrity": "sha512-x",
                               "attestations": {"provenance": {"predicateType": "https://slsa.dev/provenance/v1"}}}},
            "3.0.0-beta.1": {"name": "widget-js"},
        },
    }

    def test_npm_packument_and_weekly_downloads(self):
        self.host.routes.update({
            "/npm/widget-js": (200, GZ, gz(self.NPM_DOC)),
            "/api/downloads/point/last-week/widget-js": (200, {}, {"downloads": 475, "start": "2026-09-22",
                                                                   "end": "2026-09-28", "package": "widget-js"}),
            # api.npmjs.org leaves out versions with no downloads (2026-09-30)
            "/api/versions/widget-js/last-week": (200, {}, {"package": "widget-js", "downloads": {
                "1.0.1": 5, "3.0.0-beta.1": 120, "2.0.0": 350}}),
        })
        code, out = run(["registry", "widget-js", "--npm"])
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        self.assertEqual(lines[0], "npmjs.org widget-js")
        self.assertIn("dist-tags: latest 2.0.0, next 3.0.0-beta.1", lines)
        self.assertIn("versions: 4 (2 deprecated), latest 2.0.0", lines)
        self.assertIn("  2018-12-24  1.0.0, 1.0.1  deprecated: 1.x is old; use 2.x", lines)
        self.assertIn("  2026-09-28  3.0.0-beta.1", lines)
        self.assertIn("2.0.0 engines: node >=20", lines)
        self.assertIn("2.0.0 type module; main ./dist/index.cjs; types ./dist/index.d.cts; exports ., ./package.json; "
                      "bin widget", lines)
        self.assertIn("2.0.0 dependencies: a ^1.0.0, b ^2.0.0", lines)
        self.assertIn("2.0.0 peerDependencies: typescript >=5", lines)
        self.assertIn("2.0.0 unpacked 94558 bytes, 11 files; provenance yes", lines)
        self.assertIn("2.0.0 gitHead: abc123", lines)
        self.assertIn("downloads last week: 475 (2026-09-22 to 2026-09-28)", lines)
        self.assertIn("downloads last week by version: 2.0.0 350, 3.0.0-beta.1 120, 1.0.1 5; 1 version(s) none", lines)
        self.assertIn(": 3 requests,", lines[-1])

    def test_npm_downloads_by_version_scoped_many_and_failure(self):
        doc = json.loads(json.dumps(self.NPM_DOC))
        doc["name"] = "@o/widget"
        for i in range(10):  # ten more patch versions, ties included
            v = "2.0.%d" % (i + 1)
            doc["versions"][v] = {"name": "@o/widget"}
            doc["time"][v] = "2026-09-29T00:%02d:00Z" % i
        per = {"2.0.%d" % (i + 1): (3 if i < 4 else 1) for i in range(10)}
        per.update({"2.0.0": 350, "1.0.0": 2})
        self.host.routes.update({
            "/npm/@o%2Fwidget": (200, GZ, gz(doc)),
            "/api/versions/%40o%2Fwidget/last-week": (200, {}, {"package": "@o/widget", "downloads": per}),
        })
        code, out = run(["registry", "@o/widget"])
        self.assertEqual(code, 0, out)
        self.assertIn("GET /api/versions/%40o%2Fwidget/last-week", self.host.seen)
        line = [l for l in out.splitlines() if l.startswith("downloads last week by version:")]
        self.assertEqual(line, ["downloads last week by version: 2.0.0 350, 2.0.4 3, 2.0.3 3, 2.0.2 3, 2.0.1 3, "
                                "1.0.0 2, 2.0.10 1, 2.0.9 1, and 4 more version(s) with 4; 2 version(s) none"])
        self.assertEqual(json.loads(run(["registry", "@o/widget", "--json"])[1])["version_downloads"]["2.0.0"], 350)
        del self.host.routes["/api/versions/%40o%2Fwidget/last-week"]  # the fake host answers 404
        code, out = run(["registry", "@o/widget"])
        self.assertEqual(code, 0, out)
        self.assertIn("downloads last week by version: HTTP 404", out.splitlines())

    def test_kind_by_name_and_fallback_to_nuget(self):
        self.assertEqual(wikiwright.registry_kind("Widget"), "nuget")
        self.assertEqual(wikiwright.registry_kind("@o/widget"), "npm")
        self.assertIsNone(wikiwright.registry_kind("widget"))
        self.host.routes["/reg/widget/index.json"] = (200, GZ, gz({"items": [{"@id": "p", "items": self.leaves}]}))
        code, out = run(["registry", "widget", "--no-nupkg"])  # npm answers 404 (no route), then nuget.org
        self.assertEqual(code, 0, out)
        self.assertIn("GET /npm/widget", self.host.seen)
        self.assertEqual(out.splitlines()[0], "nuget.org Widget (not on npm; read from nuget.org)")
        code, out = run(["registry", "nothing-here"])
        self.assertEqual(code, 2)
        self.assertIn("neither registry.npmjs.org nor nuget.org has a package named nothing-here", out)


class HookTests(unittest.TestCase):
    """L-171 `check-runs-on-push`: the pre-push hook refuses a page that fails check."""

    def git(self, *args, cwd):
        return subprocess.run(["git"] + list(args), cwd=cwd, capture_output=True, text=True)

    def test_push_refused_then_allowed(self):
        with tempfile.TemporaryDirectory() as d:
            remote, clone = os.path.join(d, "r.git"), os.path.join(d, "w")
            self.git("init", "-q", "--bare", remote, cwd=d)
            self.git("clone", "-q", remote, clone, cwd=d)
            for k, v in (("user.email", "t@example.com"), ("user.name", "t")):
                self.git("config", k, v, cwd=clone)
            code, out = run(["hook", clone])
            self.assertEqual(code, 0, out)
            write(clone, {"Gallery.md": "# Gallery\n\nMaps.\n"})
            self.git("add", "-A", cwd=clone)
            self.git("commit", "-qm", "bad", cwd=clone)
            self.assertNotEqual(self.git("push", "-q", "origin", "HEAD", cwd=clone).returncode, 0)
            write(clone, {"Home.md": "Widget maps.\n", "Gallery.md": "Maps.\n"})
            self.git("add", "-A", cwd=clone)
            self.git("commit", "-qm", "good", cwd=clone)
            r = self.git("push", "-q", "origin", "HEAD", cwd=clone)
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_a_hook_installed_from_a_worktree_names_the_main_clone(self):
        """2026-12-11: a hook kept the path of a worktree that was removed after its merge, and every push failed."""
        with tempfile.TemporaryDirectory() as d:
            d = os.path.realpath(d)
            main, tree = os.path.join(d, "main"), os.path.join(d, "tree")
            self.git("init", "-q", main, cwd=d)
            write(main, {"tool.py": "x\n"})
            self.git("add", "-A", cwd=main)
            self.git("-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-qm", "one", cwd=main)
            self.git("worktree", "add", "-q", tree, "-b", "other", cwd=main)
            write(tree, {"new.py": "x\n"})
            same = os.path.join(main, "tool.py")
            self.assertTrue(os.path.samefile(wikiwright.lasting_path(os.path.join(tree, "tool.py")), same))
            self.assertTrue(os.path.samefile(wikiwright.lasting_path(same), same))
            new = os.path.join(tree, "new.py")  # not merged yet: the main clone has no such file
            self.assertTrue(os.path.samefile(wikiwright.lasting_path(new), new))
            outside = os.path.join(d, "loose.py")
            write(d, {"loose.py": "x\n"})
            self.assertTrue(os.path.samefile(wikiwright.lasting_path(outside), outside))

    def test_a_hook_whose_script_is_gone_says_how_to_repair_it(self):
        with tempfile.TemporaryDirectory() as d:
            remote, clone = os.path.join(d, "r.git"), os.path.join(d, "w")
            self.git("init", "-q", "--bare", remote, cwd=d)
            self.git("clone", "-q", remote, clone, cwd=d)
            self.assertEqual(run(["hook", clone])[0], 0)
            path = wikiwright.hook_path(clone)
            with open(path, encoding="utf-8") as fh:
                hook = fh.read()
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(hook.replace("wikiwright.py\"", "gone.py\""))
            write(clone, {"Home.md": "Widget maps.\n"})
            self.git("add", "-A", cwd=clone)
            self.git("-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-qm", "good", cwd=clone)
            r = self.git("push", "-q", "origin", "HEAD", cwd=clone)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("the check script is gone", r.stderr)
            self.assertIn("wikiwright.py hook .", r.stderr)
            self.assertNotIn("fix the pages above", r.stderr)

    def test_foreign_hook_left_alone(self):
        with tempfile.TemporaryDirectory() as d:
            self.git("init", "-q", d, cwd=d)
            path = wikiwright.hook_path(d)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as fh:
                fh.write("#!/bin/sh\nexit 0\n")
            code, _ = run(["hook", d])
            self.assertEqual(code, 1)
            with open(path) as fh:
                self.assertEqual(fh.read(), "#!/bin/sh\nexit 0\n")


TOOL = '''import argparse, os
ap = argparse.ArgumentParser(prog="tool.py")
ap.add_argument("--data", help="where the data lies (default %(default)s)", default=os.path.join(os.path.expanduser("~"), "data"))
sub = ap.add_subparsers(dest="cmd", required=True)
n = sub.add_parser("new", help="start a <name> | file")
n.add_argument("name")
n.add_argument("--kind", choices=("a", "b"), help="which kind")
n.add_argument("--force", action="store_true")
r = sub.add_parser("run", help="run a command of your own")
r.add_argument("rest", nargs="*")
g = sub.add_parser("page", description="Work on one page. More text.")
gs = g.add_subparsers(dest="what")
x = gs.add_parser("add", help="add a page")
x.add_argument("--title", metavar="TEXT")
sub.add_parser("quiet")
e = sub.add_parser("exec", help="run a command twice")
e.add_argument("rest", nargs=argparse.REMAINDER)
ap.parse_args()
'''

LISTING = '''import sys
if sys.argv[1:] == ["--help"]:
    print("""Usage: cli [options] [command]

Options:
  -h, --help         display help

Commands:
  build <dir>        build the thing
  serve [options]    serve it on
                     a port
""")
elif sys.argv[1:] == ["serve", "--help"]:
    print("Usage: cli serve\\n\\nOptions:\\n  --port <n>   the port\\n")
elif sys.argv[1:] == ["build", "--help"]:
    print("Usage: cli build <dir>")
else:
    sys.exit(3)
'''


class CommandsTests(unittest.TestCase):
    """The commands a wiki shows against the help of the tool it describes."""

    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.wiki = os.path.join(self.d, "wiki")
        os.makedirs(self.wiki)
        self.tool = os.path.join(self.d, "tool.py")
        write(self.d, {"tool.py": TOOL})
        write(self.wiki, GOOD)

    def tearDown(self):
        shutil.rmtree(self.d)

    def commands(self, *more, **kw):
        return run(["commands", self.wiki] + list(more) + ["--", sys.executable, kw.get("tool", self.tool)])

    def page(self, name="Command-List.md"):
        with open(os.path.join(self.wiki, name), encoding="utf-8") as fh:
            return fh.read()

    def test_what_the_tool_no_longer_has_is_an_error(self):
        write(self.wiki, {"Getting-Started.md":
              "Install it.\n\n```sh\npython tool.py old thing\npython tool.py new x --colour red\n```\n\n"
              "Then `tool.py page drop` and `python scripts/tool.py --verbose new x`.\n"})
        code, out = self.commands()
        self.assertEqual(code, 1, out)
        self.assertIn("Getting-Started.md:4: error: tool.py: no command 'old'", out)
        self.assertIn("Getting-Started.md:5: error: tool.py: new has no option --colour", out)
        self.assertIn("Getting-Started.md:8: error: tool.py: no command 'page drop'", out)
        self.assertIn("the tool itself has no option --verbose", out)
        self.assertIn("4 errors", out)

    def test_values_placeholders_and_other_programs_are_no_error(self):
        write(self.wiki, {"Getting-Started.md":
              "Install it.\n\n```sh\npython tool.py --data quiet-folder new x --kind a --force | grep --count new\n"
              "python tool.py run x -- other.py --its-own-option\npython tool.py new \\\n  x --kind=b\n"
              "python tool.py page add --title drop   # not a --comment\ncat tool.py\n```\n\n"
              "`tool.py <command> --help` and `tool.py {new,run} ...` and `other.py gone --x`.\n"})
        code, out = self.commands()
        self.assertEqual(code, 0, out)
        self.assertIn("0 errors", out)
        self.assertIn("warn: on no page: 2 of 6 commands: quiet, exec", out)
        self.assertIn("warn: the help says nothing about 1 of 6 commands: quiet", out)

    def test_what_a_page_shows_on_purpose_is_no_error(self):
        write(self.wiki, {"Getting-Started.md":
              "Install it. There is no `tool.py --version`, and `tool.py exec new --anything x` hands its line on.\n\n"
              "```console\n$ python tool.py publish\ntool.py: error: argument cmd: invalid choice: 'publish'\n```\n\n"
              "<!-- commands: skip (shows the exit code) -->\n```console\n$ python tool.py publish 2>/dev/null\n```\n\n"
              "<!-- commands: skip (the old name) -->\nIt was `tool.py start` once.\n"})
        code, out = self.commands()
        self.assertEqual(code, 0, out)
        write(self.wiki, {"Getting-Started.md": "Install it. Use `tool.py --version` and `tool.py start`.\n"})
        code, out = self.commands()
        self.assertIn("2 errors", out)

    def test_an_option_after_a_line_break_is_read(self):
        write(self.wiki, {"Getting-Started.md": "Install it.\n\n```sh\npython tool.py new x \\\n  --gone\n```\n"})
        code, out = self.commands()
        self.assertEqual(code, 1, out)
        self.assertIn("Getting-Started.md:4: error: tool.py: new has no option --gone", out)

    def test_write_saves_every_command_and_nothing_of_this_computer(self):
        code, out = self.commands("--write", "--version", "2.0.0")
        self.assertEqual(code, 0, out)
        page = self.page()
        self.assertIn("Every command of `tool.py` 2.0.0", page)
        self.assertIn("| [`new`](#new) | start a &lt;name> " + BACKSLASH + "| file |", page)
        self.assertIn("| [`page`](#page) | Work on one page. |", page)
        for heading in ("## new", "## run", "## page", "## page add", "## quiet"):
            self.assertIn(heading + "\n", page)
        self.assertIn("--title TEXT", page)
        self.assertNotIn(os.path.expanduser("~"), page)
        self.assertIn("~", page)
        self.assertNotIn("warn: on no page", out)
        write(self.wiki, {"_Sidebar.md": GOOD["_Sidebar.md"] + "- [Command list](Command-List)\n"})
        code, out = run(["check", self.wiki, "--max-lines", "3"])
        self.assertEqual(code, 0, out)
        self.assertNotIn("Command-List.md:0: warn: long page", out)

    def test_a_saved_page_falls_behind(self):
        self.commands("--write", "--version", "2.0.0")
        self.assertEqual(self.commands("--version", "2.0.0")[0], 0)
        self.assertEqual(self.commands()[0], 0)  # no version given: the one on the page is no difference
        code, out = self.commands("--version", "2.1.0")
        self.assertEqual(code, 1)
        self.assertIn("Command-List.md: error: behind the tool's help", out)
        write(self.d, {"tool.py": TOOL.replace('"quiet"', '"loud"')})
        self.assertEqual(self.commands("--version", "2.0.0")[0], 1)
        self.assertEqual(self.commands()[0], 1)
        self.commands("--write")
        self.assertNotIn("2.0.0", self.page())  # a renewal without a version must not keep an old one
        code, out = self.commands("--write", "--version", "2.0.0")
        self.assertEqual(code, 0, out)
        self.assertIn("## loud", self.page())

    def test_a_page_written_by_hand_is_never_replaced(self):
        code, out = self.commands("--write", "--page", "Getting-Started.md")
        self.assertEqual(code, 2)
        self.assertIn("written by hand", out)
        self.assertEqual(self.page("Getting-Started.md"), GOOD["Getting-Started.md"])

    def test_outputs_leaves_the_saved_page_alone(self):
        self.commands("--write")
        write(self.wiki, {"Getting-Started.md": "Install it.\n\nIt prints:\n\n```text\nhello\n```\n"})
        write(self.d, {"out.txt": "=== a\nhello\n"})
        code, out = run(["outputs", self.wiki, os.path.join(self.d, "out.txt")])
        self.assertEqual(code, 0, out)
        self.assertIn("Command-List.md: skip", out)

    def test_a_tool_that_lists_its_commands(self):
        cli = os.path.join(self.d, "cli.py")
        write(self.d, {"cli.py": LISTING})
        write(self.wiki, {"Getting-Started.md": "Install it.\n\n```sh\ncli serve --port 80\ncli deploy\ncli serve --host x\n```\n"})
        code, out = self.commands("--name", "cli", tool=cli)
        self.assertEqual(code, 1, out)
        self.assertIn("no command 'deploy'", out)
        self.assertIn("serve has no option --host", out)
        self.assertIn("2 errors", out)
        self.commands("--name", "cli", "--write", tool=cli)
        self.assertIn("| [`serve`](#serve) | serve it on a port |", self.page())

    def test_a_named_command_group(self):
        write(self.d, {"named.py": """import argparse
ap = argparse.ArgumentParser(prog="named.py")
sub = ap.add_subparsers(dest="cmd", metavar="COMMAND")
a = sub.add_parser("draw", help="draw a card from the deck, and a very long line that wraps to the next one for sure")
a.add_argument("--count", type=int)
sub.add_parser("shuffle", help="shuffle")
r = sub.add_parser("run", help="hand over the rest")
r.add_argument("rest", nargs=argparse.REMAINDER)
ap.parse_args()
"""})
        write(self.wiki, {"Getting-Started.md":
              "Install it.\n\n```sh\npython named.py draw --count 2\npython named.py draw --size 2\npython named.py run x --anything\n```\n"})
        out = self.commands("--write", tool=os.path.join(self.d, "named.py"))[1]
        self.assertIn("named.py, 3 commands", out)
        self.assertIn("draw has no option --size", out)
        self.assertNotIn("--anything", out)
        self.assertNotIn("no option --count", out)
        self.assertIn("draw a card from the deck, and a very long line that wraps to the next one for sure", self.page())

    def test_the_list_in_the_tools_description_explains_its_commands(self):
        write(self.d, {"told.py": """import argparse
DOC = '''told: a tool whose description lists its commands.

  told.py new NAME [--force]    start a record
  told.py run RECORD [--dry]
                                run it, and stop
                                at the first fault
  told.py list                  every record; new ones first
      new here is a word of the text, not a command
  told.py show  NAME [--all]    one record
  told.py mend  <name>
  told.py tag add TITLE         label a record
Commands:
  told.py copy NAME TO
                                copy a record
  told.py stop NAME

The run itself is
  not described here.
'''
ap = argparse.ArgumentParser(description=DOC, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--data", default="/home/someone/data", help="the data folder (default %(default)s)")
sub = ap.add_subparsers(dest="cmd")
for name in ("new", "run", "list", "show", "mend", "copy", "tag"):
    sub.add_parser(name)
sub.add_parser("stop", help="end a run")
ap.parse_args()
"""})
        write(self.wiki, {"Getting-Started.md": "Install it, then `told.py new x`.\n"})
        code, out = self.commands("--write", tool=os.path.join(self.d, "told.py"))
        self.assertEqual(code, 0, out)
        self.assertIn("says nothing about 1 of 8 commands: mend", out)
        self.assertRegex(out, r"Command-List\.md:\d+: warn: a path of this computer: /home/someone/data")
        page = self.page()
        self.assertIn("| [`new`](#new) | start a record |", page)
        self.assertIn("| [`run`](#run) | run it, and stop at the first fault |", page)
        self.assertIn("| [`list`](#list) | every record; new ones first new here is a word of the text, not a command |", page)
        self.assertIn("| [`stop`](#stop) | end a run |", page)
        self.assertIn("| [`show`](#show) | one record |", page)
        self.assertIn("| [`copy`](#copy) | copy a record |", page)
        self.assertIn("| [`tag`](#tag) | label a record |", page)

    def test_an_alias_counts_as_the_tool(self):
        write(self.wiki, {"Getting-Started.md": "Install it. `TW gone`\n"})
        self.assertEqual(self.commands()[0], 0)
        code, out = self.commands("--alias", "TW")
        self.assertEqual(code, 1)
        self.assertIn("no command 'gone'", out)

    def test_no_help_or_no_command_is_a_usage_error(self):
        write(self.d, {"broken.py": "raise SystemExit(4)\n"})
        code, out = self.commands(tool=os.path.join(self.d, "broken.py"))
        self.assertEqual(code, 2)
        self.assertIn("no help from", out)
        code, out = run(["commands", self.wiki])
        self.assertEqual(code, 2)
        self.assertIn("after --", out)


def parsers():
    """Every subcommand's parser and help line, caught while main() builds them."""
    found, add = {}, argparse._SubParsersAction.add_parser

    def catch(self, name, **kw):
        found[name] = (add(self, name, **kw), kw.get("help"))
        return found[name][0]

    argparse._SubParsersAction.add_parser = catch
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            try:
                wikiwright.main(["--help"])
            except SystemExit:
                pass
    finally:
        argparse._SubParsersAction.add_parser = add
    return found


class GuideTests(unittest.TestCase):
    """SKILL.md is a short guide; what a step needs in detail is on the reference page the step names."""

    @classmethod
    def setUpClass(cls):
        cls.skill = os.path.join(HERE, "..", "skills", "wikiwright")
        cls.pages = {}
        for folder in ("", "references"):
            for name in sorted(os.listdir(os.path.join(cls.skill, folder))):
                if name.endswith(".md") and (folder or name == "SKILL.md"):
                    with open(os.path.join(cls.skill, folder, name), encoding="utf-8") as fh:
                        cls.pages["/".join(x for x in (folder, name) if x)] = fh.read()
        cls.commands = parsers()

    def test_the_guide_stays_short(self):
        """It is loaded whole at every use; at 28 KB one agent cut off update mode, which stood at its end."""
        self.assertLess(len(self.pages["SKILL.md"].encode("utf-8")), 13000)

    def test_every_page_is_named_by_the_guide(self):
        named = set(re.findall(r"\(references/([a-z-]+\.md)[)#]", self.pages["SKILL.md"]))
        second = set(re.findall(r"\]\(([a-z-]+\.md)[)#]", "".join(t.split("Related:")[0] for n, t in self.pages.items() if n != "SKILL.md")))
        pages = {n.split("/")[1] for n in self.pages if "/" in n}
        self.assertEqual(set(), pages - named - second)

    def test_every_command_is_explained_and_has_help_texts(self):
        text = "\n".join(self.pages.values())
        for name, (parser, line) in self.commands.items():
            if name in ("cachecheck", "releasecheck"):  # for the maintainer of this skill
                continue
            with self.subTest(command=name):
                self.assertTrue(line)
                self.assertEqual([], [a.dest for a in parser._actions if a.help is None])
                self.assertRegex(text, r"(WW|wikiwright\.py) %s\b" % name)

    def test_flags_the_pages_name_exist(self):
        for page, text in self.pages.items():
            for name, rest in re.findall(r"(?:WW|wikiwright\.py) ([a-z]+)([^`\n]*)", text):
                if name not in self.commands:
                    continue
                known = self.commands[name][0]._option_string_actions
                with self.subTest(page=page, command=(name + rest)[:80]):
                    self.assertEqual([], [f for f in re.findall(r"(?<![\w-])--[a-z][a-z-]*", rest.split(" -- ")[0]) if f not in known])

    def test_links_lead_somewhere(self):
        for page, text in self.pages.items():
            text = re.sub(r"(?ms)^```.*?^```|`[^`\n]*`", "", text)  # a fence starts its line; SKILL.md also names one inside a sentence
            for target in re.findall(r"\]\((?!https?:)([^)\s]+)\)", text):
                name, _, anchor = target.partition("#")
                path = os.path.normpath(os.path.join(self.skill, os.path.dirname(page), name)) if name else os.path.join(self.skill, page)
                if target.isupper():  # a placeholder such as REGISTRY_URL
                    continue
                with self.subTest(page=page, link=target):
                    self.assertTrue(os.path.exists(path))
                    if anchor:
                        with open(path, encoding="utf-8") as fh:
                            self.assertIn(anchor, [wikiwright.slug(h) for h in re.findall(r"(?m)^#+ (.+)$", fh.read())])


class DirectoryTests(unittest.TestCase):
    def test_the_directory_copy_is_current(self):
        done = subprocess.run([sys.executable, os.path.join(os.path.dirname(HERE), "dev", "build_directory.py"), "--check"], stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, universal_newlines=True)
        self.assertEqual(done.returncode, 0, done.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
