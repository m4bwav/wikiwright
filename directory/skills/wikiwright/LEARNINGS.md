# Learnings: wikiwright

Procedural lessons for [SKILL.md](SKILL.md). Research findings live in [RESEARCH.md](RESEARCH.md); every change is logged in [CHANGELOG.md](CHANGELOG.md); test runs in [TESTS.md](TESTS.md); state in `evergreen.json`. Format and write-time gate: MAINTENANCE.md (LEARNINGS-FORMAT). Promoted, retired and merged entries are in [LEARNINGS-ARCHIVE.md](https://github.com/m4bwav/wikiwright/blob/master/skills/wikiwright/LEARNINGS-ARCHIVE.md), each with where its rule now lives. An ID cited anywhere resolves in one of the two files.

Write an entry the moment a real signal happens: a user correction, the same error twice, a discovered workaround, an environment fact, a stated preference, a failed test or a failure in use. Check existing entries first, by meaning (`evergreen.py search "<the lesson>" --kinds learnings` finds near-duplicates in every registered unit): add / update / retire / none. Trigger and Hypothesis are required. Promote after three confirmations; retire when harmful > helpful.

## Active

None but the two newest: every other lesson has a home in the skill and stands in [LEARNINGS-ARCHIVE.md](https://github.com/m4bwav/wikiwright/blob/master/skills/wikiwright/LEARNINGS-ARCHIVE.md) with it (C-20261221-3).

### L-178 · 2026-12-24 · `outputs` passed by data blocks in silence, so "0 missing" covered part of a page (`unread-blocks-named`)
- Trigger: a page with five `json` output blocks read "1 outputs checked, 0 missing, 1 skipped". Three blocks stood after a sentence that did not introduce output in the words the reader knows. A script written on the spot compared them by hand.
- Hypothesis: L-136 caught only the page where nothing at all was read; a page read in part looked like a pass.
- Rule: read the count against the number of output blocks on the page. `outputs` now names the data blocks it did not read; put `<!-- outputs: check -->` before each one that is output.
- Evidence: the pixelwright wiki's Aseprite page: 3 blocks named, all read once marked; test_data_blocks_not_read_are_named
- Scope: skill
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-12-24

### L-177 · 2026-12-22 · A wiki falls behind by leaving things out, not by showing what is gone (`wikis-fall-behind-by-omission`)
- Trigger: 44 of the 71 plugin wikis that name a version described an older release than the newest one, by up to 91 releases. A comparison of the pages with the tools' help found no command or option that had gone. 26 tools had commands on no page of their wiki (24 of 31 in one of them), several under the words "every command".
- Hypothesis: tools add commands and rarely drop them. Update mode compares old examples with new output, so it cannot see what never had an example, and a release made in a hurry skips the wiki.
- Rule: at a release run `WW commands <wiki dir> --version X -- <command>`; renew the generated list even when the other pages wait. Promise "every command" only on the generated page.
- Evidence: T-20261222-2; five wikis rewritten by hand that day gave no error in their old state either
- Scope: skill
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-12-22

### L-176 · 2026-12-22 · A pipe in backticks still ends a table cell, and the row loses its end (`pipe-in-code-cuts-the-row`)
- Trigger: three published wiki pages each showed one row cut short. An options table that names `--rng python|splitmix` lost the second value and the two flags after it, a table of errors lost the end of a message with `||` in it, and a version table lost the end of a command and its link. `check`, the reread and `live` passed all three: the page answers 200, and the source looks right in an editor.
- Hypothesis: whoever writes the page takes code in backticks as closed to Markdown. GitHub cuts the row into cells before it reads inline code, and it drops the cells past the header's count without a word.
- Rule: write every pipe inside a table cell as `\|`, in backticks too. `check` fails the row and names the lost text. If that text is a whole second row, a line break is missing instead.
- Evidence: R-20261222-1, T-20261222-1
- Scope: skill
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-12-22

### L-175 · 2026-12-21 · A lesson that names a fix in the helper is owed work, not a rule (`named-fix-is-owed`)
- Trigger: L-149 (2026-10-03), L-153 (10-08), L-161 (10-24) and L-165 (10-25) each ended with "Fix in the helper: ..." and a check to do by hand until then. L-158 and L-164 wrote down one trap twice as a rule for writing programs. None of the fixes existed on 2026-12-21, so a page with a missing picture still passed `check`.
- Hypothesis: a lesson that carries a working hand check reads as settled, and nothing lists it as open. The consolidation was the first time anyone read the four together.
- Rule: when the fix is a few lines and a test, make it in the session that found the gap. Otherwise put it in `ai-docs/HANDOFF.md` as owed, with the lesson's ID, and say so in the lesson. A trap met twice goes into the code, not into a second rule.
- Evidence: C-20261221-1 made all five fixes with six tests; over 67 local wikis (1,066 pages, 2,781 output blocks) no earlier reading changed
- Scope: skill
- Status: active · helpful 0 · harmful 0 · last_confirmed 2026-12-21
