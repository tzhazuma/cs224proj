# Round 2: optimizer decisions (parent), 2026-11-25

- **Input:** `round2_evaluator.md`, the review of v4.9 (tag `slides-v4.9`, archived at `versions/v4.9/`). Scores were 8 / 8 / 7, up from 6 / 7 / 5.
- **Output:** v4.10. This is the last round before the talk.
- **Rule for every decision:** same as round 1. A point is accepted when it is correct and can be fixed tonight without new experiments.

| # | Point | Decision | Reason |
|---|---|---|---|
| 1 | The real duration is about 18:30–19:30, because spoken numbers are longer than one word | **ACCEPT** | The demo SAY section (183 words in 1:30 while switching windows) is the main risk. Cut §26 to about 115 words, §20 to about 55 words with three numbers, and the bag-of-words number from §18, as proposed. After the cuts, the corrected count (see #6) must be ≤ 2,250 effective words. The presenter does the stopwatch run; the notes header says so. |
| 2 | Slide 4 uses L1 and L4-D before they are defined | **ACCEPT** | Correct. Use the evaluator's wording: "fixed before our main runs", "DeepSeek, direct prompt", "both with the direct prompt". The SAY text names L1 as "the direct prompt, called L1 later". |
| 3 | The §7 notes state a false fact: the example is a schematic, not strdup_char_01 | **ACCEPT. Erratum to round-1 s7.** | Checked against `sections/2_methods.tex:59-71` (sym_7, malloc(100)) and `juliet_full/lane_reports/2026-11-23_data_stage3.md:14-24`. The construction rules are: real frees sit under an always-true guard; each flaw site becomes a dead free; 0 or 1 extra dead free goes in both units; free counts are equal within every pair. G2B goods get 1–2 dead frees. The round-1 reason for rejecting s7 was therefore wrong. The slide itself stays as it is: the good example correctly shows a real free under an always-true guard, and the "Both labels now contain a free" bullet is true. Only the notes are fixed, using the evaluator's wording. |
| 4 | §13 SAY: "allocated and executed … must-freed" | ACCEPT | Use "A leak is a heap block whose allocation may run and that is not freed on every path." |
| 5 | Slide 3: awkward parenthetical | ACCEPT | Use "Templates reveal the label: two one-line rules beat Clang SA, CodeQL and Infer (blue)." Keep the first-use citation. |
| 6 | `count_say.py` ignores spoken numbers | ACCEPT | Cheap, and it makes #1 checkable. Count each numeric token as 3 words in an extra "effective words" column and total; keep the raw count too. |
| 7 | Backup p42: "LoRA L1" | ACCEPT | Rename to "FT L1 (unit labels)". |
| 8 | 19/30: title says "3 local baselines" but 4 non-ours local rows are listed | ACCEPT | Grey the Qwen read-out row and add "(same weights as Qwen)" to its Role cell. The title stays, because the read-out is Qwen itself, not a separate baseline. |
| s23 | Pareto label overlap | Leave as is | Cosmetic; the evaluator agrees. |
