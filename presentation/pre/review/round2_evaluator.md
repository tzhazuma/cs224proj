# Round 2 evaluator review: deck v4.9 (`main.pdf`, 72 pages)

**What I checked:**
- Rendered all pages at 100 dpi into `/tmp/eval_r2/` and looked at every main slide (p3–p36). Skimmed the backup slides (p37–p72) on 60 dpi contact sheets.
- Measured text sizes with `pdftotext -bbox`, and figure scale as natural PDF size vs. the size drawn on the slide.
- Checked every "slide n" cross-reference on the slides and in the notes.
- Ran `tools/count_say.py` (2,082 SAY words, 17:55, 116 wpm) and `tools/check_citations.py` (ok).
- Read `notes.md` in full and checked it against round1_decisions.md.

**Page map v4.9:**

| Slides | Pages |
|---|---|
| 1–4 | p3–p6 |
| 5–17 (Methods) | p8–p20 |
| 18–26 (Results) | p22–p30 |
| 27–30 (Discussion) | p32–p35 |
| Closing | p36 |
| Backup | p37–p72 |

## Scores

**Readability 8/10 · Logic 8/10 · Delivery 7/10**

Round 1 was v4.8, scored 6 / 7 / 5. v4.9 fixes nearly all of round 1, cleanly:
- The L4/L4-D slides now fit their time.
- "Near-cloud" and "gap" are defined before they are used.
- The over-claim is corrected.
- The worked example now follows the rules.
- No main-slide text is below 7 pt except superscripts and citation footers.
- All "slide n" references resolve correctly. The two on the slides use `\ref`, so they survive reordering.

What remains is mostly timing realism and a few new small slips introduced by the edits.

## 1. Verification of ACCEPT / PARTIAL rows

| # | Status | Page | Evidence |
|---|---|---|---|
| 1 SAY / IF ASKED | **FIXED** (timing see issue 1) | notes.md | Every slide has SAY and IF ASKED. SAY total is 2,082 words in 17:55 (116 wpm); all slides ≤ 2.07 w/s. |
| 2 "guidance does most of the work" | **FIXED** | p28, p33, p36 | p28 title "untuned Qwen closes 2/3 of the gap, FT L4-D 89 %" with a gen. L3 69 % row. Take-aways 2 and 4 are reworded as proposed; the closing line reads "Program-analysis guidance does most of the work". |
| 3 Near-cloud / gap before use; paid/free | **FIXED** (new slip, see issue 2) | p6 | Near-cloud and gap lines added; boxes now read "network round-trip · code leaves the machine" and "fast · private · weak". |
| 4 Slides 11/12 density (PARTIAL by design) | **FIXED within the accepted scope** | p14, p15 | Word counts fell 161 → 102 and 222 → 108. No body text is below 8.4 bbox (≈ 7 pt) apart from τ glyphs. Version tags are gone; detail moved to p55 and p58. |
| 5 Rules before example; forward references | **FIXED** | p16, p17 | Rules are now 13/30 and the example 14/30. The example has "(slide 16)" and "(slide 17, fold 0)", both correct. The third bullet and the Python sentence are off the rules slide (now on p55). |
| 6 Attribution moved to Results | **FIXED** | p29 | Now 25/30 "Where is the remaining gap? Fixing exec_all alone gives 0.957". The figure is drawn at ~0.94 scale and is readable; the duplicate bullet is gone. |
| 7 Qwen read-out defined early | **FIXED** | p12, notes §19 | 9/30 reads "Qwen read-out = untuned Qwen3.5-4B read this way (LoRA start)". The models slide now has 0:20. |
| 8 Undefined labels on 1, 2, 8 | **FIXED** | p3, p4, p11 | The bar is now "ours (fine-tuned 4B, local)" and the duplicate budget line is gone. The p4 caption defines macro-F1 (always-leak = 0.33). The Speed bullet is removed; slide 8 has 0:20. |
| 9 Fonts < 7 pt in figures / listings | **FIXED** | p5, p29, p17, p4 | hook_original at ~0.89 scale (≈ 8.5 pt); attribution at ~0.94; listing ≥ 8 pt; intro_quality ~0.95. The p_yes column is `\scriptsize` math (≈ 7–8 pt), which is acceptable. |
| 10 τ / macro-F1 mislabel | **FIXED** | p34 | Now reads "with the frozen dev τ = 0.18 it scores 0.373". |
| 11 Internal wording | **FIXED** | p19, p34, p30, p10, p15, p54 | "decided after the eval run" appears on p19 and p34. p30 uses "unit-label LoRA" and "All rows, incl. FT L4-D, from the live recording". p10 says "per dataset". p54 says "Rules written by us". |
| 12 Cue numbers repeated | **FIXED** | p8 | The table is gone, replaced by the bullet "The two one-line cues of slide 3 … are visible in every unit". |
| s2 "prompting strategies" | **FIXED** | p4 | Caption reads "Dots = prompting strategies, defined in Methods". |
| s10 s / f / a aloud | **FIXED** | notes §10 | — |
| s16 | **FIXED** | p19, notes §16 | The Debiased clause is dropped, and the notes now say "4 of 8 / 4 of 8". |
| s18 | **FIXED** | p20 | Reads "classifier head initialised from the Yes/No token embeddings". |
| s19 | **FIXED** | p22 | Reads "All model comparisons are on DeadFree". |
| s20 | **FIXED** (minor residue, see issue 8) | p23 | Retitled "Models: 2 cloud, 3 local baselines, ours". |
| s21 | **FIXED** | p24 | Title now says "writes them poorly"; the notes say "Orange means facts". |
| s23 Pareto label overlap (conditional) | **NOT FIXED** (allowed: "only if cheap") | p26 | "Jev L1, L3" and "DeepSeek L3, L4" still overlap their markers. Cosmetic; leave it. |
| s26 | **FIXED** | p30, notes §26 | The replay pre-launch tip is in IF ASKED. |
| s27 | **FIXED** | notes §27 | SAY is 57 words. |
| b: p54 / p40 / p39 / p63 / p60 | **FIXED, one residue** | p54, p40, p39, p65, p62 | All requested changes are in. Residue: p42 (paired tests) still says "LoRA L1 vs DeepSeek L1 / Jev L1" (issue 7). |

## 2. Prioritised issues (max 8)

### Must fix before the talk

**1. Real duration is likely 18:30–19:30, not 17:55 (notes.md, whole talk; worst at §26 p30 and §20 p24). Delivery.**
- **Problem:** `count_say.py` counts ".826" as one word, but spoken it is "point eight two six".
  - The SAY blocks contain about 70 numbers. That adds roughly 150–200 spoken words, so ≈ 2,230 effective words, or about 18.5 min at 120 wpm.
  - The demo (§26) has 183 SAY words for 1:30, while the presenter is also switching windows and waiting for API calls (≈ 0.9–1.2 s per cloud call).
  - The plan is 17:55, which leaves zero slack under the self-imposed 18:00 and little inside a 20-minute slot.
- **Why it matters:** a non-native speaker who runs late usually rushes the results section, which is the part that carries the answer.
- **Fix (tonight):** cut about 130 SAY words in three places:
  - **§26 demo, 183 → ≈ 115 words.** Delete "First the original bad unit … the benchmark looks easy." (about 45 words); just point at the first two columns: "bad and good twin: everyone is right." Also delete the last sentence, "One dead line is enough … match patterns." Keep the attack, the flips and the exec_all explanation.
  - **§20 (p24), 79 → ≈ 55 words.** Say only three numbers: "read-out .351 → .752; ours .826; Qwen writing facts .706, below its L3 .760." Drop the Intern pair and "Asking for facts works better than having them written".
  - **§18 (p22).** Drop "and a bag-of-words regression from 1.0 to .752" (it stays on the slide).
  - Then do one stopwatch run of the SAY blocks. If it exceeds 18:30, apply the existing cut list (8, 19, 11, 12, 25).

**2. The new definitions on slide 4 use names that are only defined five slides later (4/30, p6). Logic/readability.**
- **Problem:** the round-1 fix added "fixed before **L4-D** ran", "DeepSeek **L1** − 0.02" and "untuned Qwen **L1**". On slide 4 the audience knows neither L1 nor L4-D. The research question is framed on this slide, so it must be self-contained.
- **Fix:**
  - Slide text: "Near-cloud (fixed before our main runs): DeadFree macro-F1 ≥ DeepSeek's, direct prompt, − 0.02." and "Gap = untuned Qwen (0.533) → DeepSeek (0.863), both with the direct prompt."
  - SAY §4: "...at most 0.02 below DeepSeek with a direct prompt — we call that prompt L1 later."
  - Slide 24 already says "Near-cloud test (slide 4)", so nothing else changes.

**3. The notes state a false fact about the DeadFree example (notes §7, IF ASKED and SAY; slide p10). Logic.**
- **Problem:**
  - IF ASKED says "The example is the real strdup_char_01 good unit, which has no dead free of its own". The round-1 rejection of s7 rested on the same claim.
  - The slide's code is a schematic: `sym_7`, `malloc(100)`. strdup_char_01 uses `strdup`, `sym_61` (bad) and `sym_82` (good), as on p17 and p30.
  - The construction (lane report data_stage3, "Construction") works like this:
    - every real free sits under an always-true guard;
    - flaw sites become dead frees;
    - 0 or 1 *extra* dead free per group is placed in **both** bad and good;
    - free counts are matched within every pair.
- **Why it matters:** "Does the good unit get a dead free too?" is the most natural question from a program-analysis audience. The current note would produce a wrong answer. The decision not to change the slide can stay; this is a new argument about the notes only, not a re-raise of s7.
- **Fix:**
  - §7 IF ASKED: "The slide is a schematic pair. Every real free is under an always-true guard; each flaw site becomes a dead free; some groups get one extra dead free in both units; free counts are equal within every bad/good pair, so 'has a free' carries no information."
  - §7 SAY: replace "other good units get a dead free too" with "good units get dead frees too, so both labels contain the same number of frees."

### Nice to have

**4. Slide 13 SAY wording is hard to say and slightly wrong (notes §13, p16). Delivery.**
- **Problem:** "A leak is a heap block that may be allocated and executed, and is not must-freed." "allocated and executed" is redundant, and "must-freed" is awkward to pronounce.
- **Fix:** "A leak is a heap block whose allocation may run and that is not freed on every path."

**5. The awkward parenthetical on slide 3 (p5). Readability.**
- **Problem:** "Templates reveal the label. (static analyzers in blue; Clang SA⁴)" exists only to carry the citation and reads like a leftover.
- **Fix:** "Templates reveal the label: two one-line rules beat Clang SA⁴, CodeQL and Infer (blue)." The citation stays on first use.

**6. The `count_say.py` budget ignores spoken numbers (tools/count_say.py). Delivery tooling.**
- **Problem:** see issue 1; the 2 w/s check is optimistic for slides with many numbers (§2, §18, §20, §21 each have 6–8).
- **Fix:** count each numeric token as 3 words in the report. This changes the tool only, not the deck. Skip it if time is short; the stopwatch run in issue 1 matters more.

**7. Backup p42 naming residue. Readability.**
- **Problem:** the table still says "LoRA L1 vs DeepSeek L1" and "LoRA L1 vs Jev L1"; everywhere else this model is "FT L1 (unit labels)".
- **Fix:** rename both rows to "FT L1 (unit labels)".

**8. Slide 19's title count does not match its rows (19/30, p23). Readability.**
- **Problem:** "3 local baselines", but four local non-ours rows are listed (Qwen, Qwen read-out, Intern-Decision, VulnLLM-R).
- **Fix:** grey the Qwen read-out row and add "(same weights as Qwen)" in its Role cell. Alternatively, retitle "Models: 2 cloud, 3 local baselines (+ Qwen read-out), ours".

## 3. New problems checked and not found

- **Broken cross-references:** none. The slides have two refs (14/30 → 16 and 17, generated by `\ref`). The notes refer to slides 3, 4, 11, 12, 16, 17, 23, and to 8 / 19 / 25 in the cut list. All point to the right slide in v4.9.
- **Inconsistent numbers:** none found. I checked 1.9×, .826, .863, .533, 69 / 66 / 89 / 80 / 97 %, .957, .991, 472 / 895 ms, 13 → 6, 4 of 8, $0.070 / $0.065 and 0.373 at τ 0.18 across p3–p36 and SAY.
- **Text overflow:** none visible on the main slides.
- **Fonts below 7 pt:** none on the main slides apart from superscripts, footers and the `p_yes` math subscript.
- **Citations:** `check_citations.py` reports 28 sources, first-use footers only, and References complete.

## 4. Rejected points

I am not re-raising s22 (dotted-line values), the 11/12 merge, or s7 on the slide. The one exception is issue 3, which is a new argument about the notes only.
