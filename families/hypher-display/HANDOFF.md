# Handoff: Hypher Display

Written 2026-12-29 by a coding agent at the end of a session. Everything below that is not a commit, a file or a check result is an agent report, not a recorded decision. The owner's choices are quoted from chat. None is a pinned decision capture.

## Identity

| | |
| --- | --- |
| Repository | `litterthanlit/maker` |
| Branch | `claude/hopeful-bell-czssxw` (0.620), stacked on `claude/bold-ride-0tb4b4` (0.410 to 0.610, PR 3) |
| Font version | 0.620 |

Memory does not move code: inspect the tree before acting on anything here.

## Goal

A display font for the Hypher wordmark (today set in Michroma, SIL OFL 1.1). The logo keeps its look and gains a weight axis (300 to 700). It will be open-sourced under OFL 1.1. The aim is Google Fonts' standard, reached by the default design, **Wordmark** (family "Hypher Display").

## Constraints

- Litt Grotesk must build byte-identical. Every change to `src/core/fontbuild.py` is an opt-in `Family` field that only Hypher Display sets. Check: build Litt with `SOURCE_DATE_EPOCH=1767225600` using the old and the new `fontbuild.py` in the same environment, and compare all 12 files. The committed Litt fonts differ from any rebuild only in `head.modified`.
- Michroma is credited, not copied. No outline is taken from it. Widths, spacing, landmark heights and kerning are measured from it. The credit is in the description (name ID 10), `FONTLOG.md` and `README.md`. Google Fonts' copyright format left no room for it in name ID 0.
- Never publish a page under Vercel's or anyone else's branding (the font page copies vercel.com/font's structure only).

## Decisions and reasons (owner's words from chat; not pinned)

1. **Wordmark is the main design** ("stick with wordmark, feels right"). The alternates in `fonts/versions/` stay for comparison.
2. **The e is Datum's** ("this e is the move", given as a screenshot). Done with `e_from` in `STYLES`.
3. **Every curve follows that e** ("all curves should follow the e"). It replaced Wordmark's Michroma-fitted corners.
4. **The shoulder notch stays** ("I like those notches"). Where a square stem end meets a bowl or arch (n m h r p b d q u g a), the round corner leaves a small step. Version 0.550 squared these off as faults; 0.560 restored them. They are a setting (`notch`), and `check_shapes.py` treats them as intended. **Do not "fix" them.**
5. **v, w, y cut flat like the x** (the owner asked for this).
6. **3, 4, 7, 8 and & follow Michroma's construction** (the owner called them "bad"; overlays against Michroma were the reference).

## Added in 0.620

- Kerning for the new letters and for punctuation, with a guard against touching pairs (`kerning.py`, `clearance.py`, `proof/check_kerning.py`). The punctuation values are the agent's; the owner has not reviewed them.
- The tilde redrawn after Michroma's. The owner has not reviewed it.
- The three proof scripts run in CI.
- `check_kerning.py` finds tight pairs in the Bold of some alternates (Datum, Weld, Mill, Chamfer, Billet Compact): their own plain pairs are tight there. Wordmark has none.

## Completed and checked (on 0.610)

Re-checked in a fresh container when this was written: 378 characters, `fsType` 0, the `ccmp`, `kern` and `mark` features present, Latin Core 319 of 319, 0 shape faults and 0 reversed loops in Wordmark. The Fontbakery and Litt results below come from the earlier container and were not re-run.

- **Characters:** 378 in every version: Google Fonts Latin Core and Kernel complete, plus the auxiliary letters Fontbakery's language check lists. A full script reports 0 missing.
- **Fontbakery `check-googlefonts`:** 1 failure on the variable font and every static: the version below 1.000.
- **Language check:** every language in Google Fonts' Latin glyph sets shapes without failure. That covers the `mark` feature with anchors on letters and accented letters, and the `ccmp` rule that drops the dot from i, j and į under an accent.
- **Shape check:** `proof/check_shapes.py` reports 0 faults for Wordmark across all glyphs at 300, 400 and 700.
- **Outline check:** `proof/check_outlines.py` reports 0 reversed loops in all 15 versions.
- **Litt Grotesk:** byte-identical, 12 of 12 files, by the old and new `fontbuild.py` compared in the same environment.

## Not done, or not verified

- **Version:** 0.610 fails Google Fonts' rule of at least 1.000. Calling it 1.000 is the owner's release call; it has not been made.
- **Kerning for € £ ¥ $ and figures:** none, except the 7 before a period or comma.
- **Not reviewed by the owner:** ¿ § ð ~ and the rare letters (ʒ ǥ ŋ ŧ Ŀ ĳ and their capitals). At Bold, three look crowded: the ð's top nearly closes on its bowl, the ʒ's diagonal fills in, and the Ǥ's bar runs into the G's own.
- **Alternate versions:** the shape check was run only on Wordmark. Datum, Billet and Mill have about 30 faults each (the stem-end notch, which needs a different fix for round stem tops). Weld and Lathe have about 15 heavy joints at Light. Chamfer's cut corners trip the step test by design.
- **Licence file:** Fontbakery run inside the repository also fails `OFL_copyright` and `name/license`, at 0.610 too. It finds the root `LICENSE.txt`, which is Litt Grotesk's. Google Fonts wants an `OFL.txt` with this family's own copyright line.
- **Remaining Fontbakery warnings:**
  - By design: ď ľ Ľ ť take a comma, not a caron; overlaps are kept in the variable font; no `avar` table.
  - Points on three glyphs (k, ™, ǯ) sit 2 units off a line.
  - Need the owner: no registered vendor ID (currently `NONE`); the Google Fonts submission items (article, METADATA.pb).
- **Litt Grotesk's `fsType` is 4** (preview and print), wrong for an OFL font, the same fault fixed in Hypher Display. Not changed, because Litt must stay byte-identical; the owner should decide.
- **The README's overlap figures** for the alternates date from before the curve changes. Wordmark's lowercase overlap with Michroma is about 87%.

## Blockers

None in the code. Two items wait on the owner: whether to release as 1.000, and a vendor ID.

## Next action

1. The owner reviews and merges PR 3, then the 0.620 PR.
2. Then: the crowded Bold letters above, an `OFL.txt`, and the 1.000 decision.

## How to build and check

```bash
SOURCE_DATE_EPOCH=$(git log -1 --format=%ct) python3 families/hypher-display/build.py --versions
python3 families/hypher-display/lockup.py
HYPHER_STYLE=Wordmark python3 families/hypher-display/proof/check_shapes.py
HYPHER_STYLE=Wordmark python3 families/hypher-display/proof/check_outlines.py
fontbakery check-googlefonts -l WARN --succinct -n "families/hypher-display/fonts/variable/HypherDisplay[wght].ttf"
```

The Google Fonts profile needs `fontbakery[googlefonts]`. In the agent's environment, `docopt` failed to build, so the extras were installed one by one: `docopt-ng shaperglot axisregistry gfsubsets collidoscope font-v`. None of this is installed in a fresh container.

## Sources

- `families/hypher-display/README.md`: design, versions, checks.
- `families/hypher-display/FONTLOG.md`: changelog 0.200 to 0.610.
- `families/hypher-display/glyphs.py`: every glyph, `STYLES`, `mark()`, `ACCENTS`, `OVERSHOOT`.
- `families/hypher-display/build.py`: family settings, kerning, `ccmp` and `mark` features.
- `families/hypher-display/proof/check_shapes.py`: its `ALLOW`, `WAISTS`, `SHOULDERS`, `CROSSINGS` and `SOLID` lists name what is intended.
- `families/hypher-display/lockup.py`: the optically set logo, written to `lockup/`.
- Font page, private to the owner: https://claude.ai/artifact/X6ZrUWdsVSJTyhpJWxjW27 (Wordmark, Weld, Datum at 0.610).
