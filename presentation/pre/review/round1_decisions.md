# Round 1: optimizer decisions (parent), 2026-11-25

- **Input:** `round1_evaluator.md`, a review of v4.8 (tag `slides-v4.8`, archived at `versions/v4.8/`).
- **Output:** v4.9.
- **Rule for every decision:** accept a point when it is correct and fixable without new experiments. Reject it, or accept it only partly, when it conflicts with an explicit user request or with the facts, or when it is purely cosmetic at high cost.

| # | Point | Decision | Reason |
|---|---|---|---|
| 1 | Notes about 3,465 words, roughly 25–29 min at a non-native reading pace | **ACCEPT** | 17:50 at 120–130 wpm allows about 2,150–2,300 spoken words. Split each slide into **SAY** (≤ about 2 words per second of its budget) and **IF ASKED**, aiming for about 2,200 SAY words. |
| 2 | "Strategy does most of the work / 66 %" uses a weak baseline; untuned gen. L3 already closes 69 % | **ACCEPT** | Checked: gen. L3 .760 gives (.760−.533)/(.863−.533) = 0.69 ≥ read-out L4-D 0.66. "Facts + Datalog do most of the work" holds only for yes/no models. Reword to "program-analysis guidance (Clang SA hints or fact questions) does most of the work; fine-tuning on facts is what beats every untuned form". All numbers stay. This fits the title ("Program-Analysis-Guided"). |
| 3 | "Near-cloud" and "gap" defined only on 25/30; "paid / free" contradicts the cost slide | **ACCEPT** | Definitions must come before use, and the cost slide says cost is not where local wins. |
| 4 | Merge 11/30 and 12/30 into one ≥ 9 pt slide | **PARTIAL** | Both slides were added at the user's explicit request (2026-11-25: explain which facts L4 and L4-D use and how they were chosen), so they stay as two slides. The density problem is real, so cut each to about half the words and raise all text to ≥ 8.5 pt. Move the detail ("Fixed" cells, version history, full lessons) to the existing backup "how L4-D was designed" and the L4 rule-set backup. Drop version tags on main slides. |
| 5 | Worked example comes before the rules; "FT L4-D" used before fine-tuning is introduced | **ACCEPT** | Swap the two slides (rules, then example) and rewrite the forward references. Move the Python re-implementation sentence and the repeated third bullet off the rules slide; the Python sentence goes to the design backup and the IF ASKED notes. |
| 6 | Fact-attribution slide is a result sitting in Methods | **ACCEPT** | It starts from FT L4-D's .826. Move it after the gap slide with the title "Where is the remaining gap? Fixing exec_all alone gives 0.957", enlarge the figure and drop the duplicate bullet. |
| 7 | "Qwen read-out" is defined only on a 10 s slide | **ACCEPT** | It is the "before" bar of the key slide. Define it on 9/30 and give 20/30 20 s. |
| 8 | Undefined labels on slides 1, 2 and 8 | **ACCEPT** | 1/30: label "ours (fine-tuned 4B, local)" and drop the duplicate budget line. 2/30: correct the caption ("leak = positive class" is wrong for macro-F1). 8/30: drop the Speed bullet and give it 20 s. |
| 9 | Figure and listing text < 7 pt (3/30, 17/30, 13/30, 2/30) | **ACCEPT** | 3/30: full-width figure, bullets that repeat the bars removed. Attribution figure enlarged. Worked-example listing cut to its key lines so the code is ≥ 8 pt. 2/30: enlarge if layout allows. |
| 10 | Limitations: 0.373 shown as if it were a τ | **ACCEPT** | Real error. 0.373 is Intern L4-D's macro-F1 at dev τ 0.182. |
| 11 | Internal-process wording ("user-approved 2026-11-24", "old LoRA", "per layer", "parent / contract", "v1 → v3c") | **ACCEPT** | The audience does not know our internal names. Use "decided after the eval run; same models and τ, identical verdicts", "unit-label LoRA", "dataset", "we". |
| 12 | The three shortcut numbers appear three times (3, 5, 19) | **ACCEPT** | Drop the cue table on 5/30 and keep its bottom line. |
| s2 | 2/30: say "prompting strategies" instead of "L1–L4" | ACCEPT | Correct: the decision models show only L1–L3. |
| s7 | 7/30: add a grey dead-free line to the good example | **REJECT on the slide** | The example is the real strdup_char_01 good unit, which has no dead free; adding one would misstate that unit. Instead the notes say aloud that other good units also get dead frees. |
| s10 | 10/30: explain s / f / a aloud | ACCEPT (notes) | — |
| s16 | 16/30: drop "Debiased bad 2 of 5"; fix the notes' "2 of 5 / 4 of 8" mismatch | ACCEPT | — |
| s18 | 18/30: "head from tied Yes/No rows" is jargon | ACCEPT | Replace with "classifier head initialised from the Yes/No token embeddings". |
| s19 | 19/30: "From here on DeadFree only" | ACCEPT | Replace with "All model comparisons are on DeadFree." |
| s20 | 20/30: title says "three local models" but more rows are listed | ACCEPT | Retitle to match the rows. |
| s21 | 21/30: "the 4B generator cannot write them" overclaims (Qwen L4 .706 > L1 .533) | ACCEPT | Replace with "writes them poorly". The notes say "orange = facts" aloud. |
| s22 | 22/30: label the dotted lines with their values | REJECT | Cosmetic, and it means regenerating a figure the night before. Said aloud instead. |
| s23 | 23/30: Pareto labels overlap near 1 s | ACCEPT if the fix is a label offset in make_figures.py; otherwise leave it | Cosmetic; take it only if cheap. |
| s26 | 26/30: "old LoRA", "L4-D row: yes"; pre-launch the replay | ACCEPT | Wording on the slide; replay tip in the notes. |
| s27 | 27/30: notes should SAY only the header and the orange line | ACCEPT | Covered by #1. |
| b | Backups: p54 "parent / contract"; p40 chart unreadable → drop chart and enlarge bullets; p39/p63 naming → FT L1 / FT L4-D (opt.); p63 ms note; p60 marked as archive | ACCEPT | — |

Kept as they are, per "what works well": assertion titles, the plain "Not yet near-cloud" verdict, 22/30, the course-ideas slide, the worked example tied to the demo, Placebo, the honest cost slide, all numbers generated from numbers.tex, the citation scheme and the cut list.
