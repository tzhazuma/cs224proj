# Round 1 evaluator review: deck v4.8 (`main.pdf`, 70 pages)

Method: I rendered every page at 100 dpi (`/tmp/eval_r1/p-NN.png`) and looked at all 30 main slides plus the closing slide. I skimmed the backup pages 37–70 at 60 dpi on contact sheets. I read `notes.md` in full and counted the words per slide section. I estimated font sizes from `pdftotext -bbox` word heights, using Fira height ≈ 1.2 × pt. For figures I used the `make_figures.py` font size × the scale at which the figure is included on the slide.
Page map: 1/30–4/30 = p3–6; 5/30–18/30 = p8–21; 19/30–26/30 = p23–30; 27/30–30/30 = p32–35; closing = p36; backup = p37–70.

## 1. Overall assessment

The deck is careful and honest. Titles state the message, every number comes from one source (`numbers.tex`), the pre-registered "not yet near-cloud" verdict is given plainly, and "Clang SA dominates every local LM" is in a title rather than hidden.
The main risk is not the slides but the volume. The notes contain about 3,465 words for 17:50. Read aloud by a non-native speaker at about 120 wpm, that is roughly 25–29 minutes, which is over the 20-minute slot.
The Methods block has seven slides on L4/L4-D (10/30–16/30). Two of them (11/30, 12/30) are dense tables in about 7 pt type, and the order puts the worked example (13/30) before the rules it uses (14/30).
The two quantities that decide the research question, "gap" and the "near-cloud" test, are only defined on 25/30, in small bullets under a table.
One headline overstates the evidence. "Facts + Datalog do most of the work … 66 % of the gap" is measured from a near-trivial baseline (read-out L1 .351 ≈ always-leak .33). The same untuned Qwen with plain L3 prompting already closes 69 % (gen. L3 .760 ≥ read-out L4-D .752). This can be fixed by rewording; no new runs are needed.
Fixing the top five issues below would make the talk fit the slot and be safe under questioning.

**Scores:** Readability 6/10 · Logic 7/10 · Delivery 5/10

## 2. Top issues (ordered by impact)

### 1. The notes are about 1.5× too long to read in 17:50 (whole deck): HIGH, delivery
- **What is wrong:** `notes.md` has about 3,465 words for slides 0–31. At a realistic 110–130 wpm for a non-native speaker reading aloud, that is 25–29 minutes. Several sections need well over 300 wpm to fit their budget:

  | Slide | Words / budget | Required pace |
  |---|---|---|
  | 12/30 | 193 w / 30 s | 386 wpm |
  | 25/30 | 188 w / 30 s | 376 wpm |
  | 21/30 | 247 w / 40 s | 370 wpm |
  | 20/30 | 61 w / 10 s | 366 wpm |
  | 23/30 | 239 w / 40 s | 358 wpm |
  | 27/30 | 161 w / 30 s | 322 wpm |
  | 11/30 | 154 w / 30 s | 308 wpm |
  | 24/30 | 177 w / 40 s | 266 wpm |
  | 16/30 | 143 w / 35 s | 245 wpm |
  | 8/30 | 60 w / 15 s | 240 wpm |
  | 13/30 | 135 w / 35 s | 231 wpm |

  A presenter who "reads from notes.md" will overrun or will skip randomly.
- **Fix:** Give each slide section in notes.md two parts:
  - a **SAY:** block of at most 2 words per second of its budget (e.g. 40 s → ≤ 80 words, 30 s → ≤ 60 words, 10 s → ≤ 20 words);
  - an **IF ASKED:** block holding everything else: CIs, Jev L4-D details, break-even figures, the 57.7 % figure, ledger counts, latency sources.
  
  Target about 2,100 spoken words in total. Concretely:
  - 21/30: SAY only "L4-D is the best strategy for every local decision model: read-out .351 → .752, Intern .664 → .799, ours → .826. DeepSeek gains from writing facts; the 4B generator writes them poorly." Move the Jev / realloc_safe / "–†" material to IF ASKED.
  - 23/30: SAY the front in one sentence and the Clang SA sentence. Move Infer, CodeQL, the dynamic lines and the Jev concurrency remark to IF ASKED.
  - 25/30: SAY the test, the 89 %, 1.9×, and Clang SA passes. Move the DeepSeek L4 row and the Jev comparison to IF ASKED.
  - Do a timed read-through tonight. If it is over 18:00, apply the existing cut list. It is already well written; add the cuts from issues 4–6.

### 2. "The strategy does most of the work / 66 % of the gap" uses a weak baseline and hides that untuned L3 already closes 69 % (25/30 p29, 28/30 p33, closing p36): HIGH, logic
- **What is wrong:**
  - Take-away 2 says "Same untuned Qwen: L1 0.351 → L4-D 0.752 (+0.401), 66 % of the gap." The +.401 starts from read-out L1 (.351), which is barely above always-leak (.33). The 66 % uses a different baseline (gen. L1 .533). The audience cannot reconcile these: .351 → .752 against .863 would be 78 %.
  - More importantly, the same untuned Qwen in its generative L3 form scores .760 and closes **69 %** (`\res{df-qwen_L3}{gap1}` already exists in numbers.tex). That is at least as much as untuned L4-D (66 %).
  - So "facts + Datalog do most of the work" is only true for the yes/no read-out form. What uniquely beats every untuned form is **fine-tuning on facts** (+.067 over gen. L3, already on 22/30). An instructor who knows the L3 number from 21/30 will notice this.
- **Fix:** reword only; the numbers are unchanged.
  - 28/30, title: "Take-aways: program-analysis guidance does most of the work".
  - 28/30, item 2: "**Program-analysis guidance does most of the work.** Untuned Qwen closes ⅔ of the gap with Clang SA hints (L3 0.760, 69 %) or with fact questions (L4-D 0.752, 66 %). For a yes/no model, facts are what make it work: L1 0.351 → L4-D 0.752."
  - 28/30, item 4: "**Fine-tuning on facts is what beats every untuned form.** 0.826 (+0.067 over gen. L3), 89 % of the gap, 1.9× faster than DeepSeek L1."
  - 25/30: add one grey row "Qwen gen. L3 (untuned) | DeepSeek L1 | −0.103 [−0.131, −0.072] | 69 %" above the read-out row. Alternatively, add "(untuned gen. L3: 69 %)" to the gap bullet.
  - Closing slide: "Program-analysis guidance does most of the work; fine-tune on facts, not on verdicts."
  - Main line in notes.md: same change.
  
  This keeps every fixed fact: .826, 89 %, 1.9×, not near-cloud, and Clang SA dominates.

### 3. "Gap" and the "near-cloud" test are defined only on 25/30, after they are used; the question slide frames cloud vs local as "paid vs free" (4/30 p6, 25/30 p29): HIGH, logic/readability
- **What is wrong:**
  - The research question is "near-cloud quality?", but 4/30 never says what "near-cloud" means. The pre-registered criterion first appears in the first bullet *under* the table on 25/30.
  - The gap definition is the second bullet, after the table that reports "gap closed".
  - 4/30 labels the cloud "accurate, slow, **paid**" and local "fast, **free**, weak". But 24/30 concludes "Cost is not where local wins" (rented $0.070 ≈ DeepSeek L1 $0.065), so the framing contradicts the result.
- **Fix:**
  - 4/30: add one line under the three sub-questions: "Near-cloud (fixed before L4-D ran): DeadFree macro-F1 ≥ DeepSeek L1 − 0.02. Gap = untuned Qwen L1 (0.533) → DeepSeek L1 (0.863)." Speak it in the existing 30 s.
  - 4/30: change the box texts (`sections/1_intro.tex:55–56`) to "accurate · network round-trip · code leaves the machine" and "fast · private · weak".
  - 25/30: move the "Gap = …" bullet above the table as a one-line lead-in. Keep the near-cloud bullet but shorten it to "Near-cloud test (slide 4): FT L4-D −0.037 → **not yet**; no local LM passes; Clang SA −0.008 passes."

### 4. Slides 11/30 and 12/30 are too dense for 60 s (≈ 7 pt tables, 187 words on 12/30) and come in the middle of a seven-slide L4/L4-D block (11/30 p14, 12/30 p15): HIGH, readability/delivery
- **What is wrong:**
  - The fact table on 11/30 is set at about 6.7 pt (bbox 8.0).
  - 12/30 is a five-row text table of about 190 words at 7 pt, with internal jargon: "v1 → v3c", "rules v1", "frozen by hash", "exec_* ≈ call+dead+branches". It has a 30 s budget.
  - Together with 10/30, 13/30, 14/30, 15/30 and 16/30, the audience gets about 3:40 of mechanism before any result.
  - L4 is only the contrast for L4-D, yet it gets a full slide of signatures.
- **Fix:** merge 11/30 and 12/30 into one slide titled "L4 vs L4-D: many small facts + smart rules, or few semantic facts + simple rules", using a three-row, two-column table at ≥ 9 pt:
  - *Facts:* "10 syntax facts (alloc, free, assign, pass, ret, call, dead, …)" | "5 yes/no facts at parser sites: heap, exec_any, exec_all, rel, realloc_safe".
  - *Rules:* "recursive: call-graph reachability + Andersen points-to (L9, L11)" | "3 non-recursive rules; with true facts 0.991 on eval".
  - *Weak point:* "one wrong name flips the verdict: DeepSeek 0.900, Qwen-4B 0.706 (67 % parseable)" | "a yes/no model cannot write names → ask few high-level questions".
  
  Move the full fact table (11/30 left) and the "Chosen" / "Fixed" rows (12/30) to the backups "L4 v3 rule set" and "how L4-D was designed". Budget 40 s. This saves 20 s and removes the two smallest-font main slides.

### 5. The worked example (13/30) applies the rules before they are shown (14/30), and uses "FT L4-D" before fine-tuning is introduced (18/30) (13/30 p16, 14/30 p17): MED, logic
- **What is wrong:**
  - 13/30 derives "freed(L13) not derived … heap ∧ exec_any ∧ ¬freed ⇒ leak". The rule text appears only on the next slide.
  - 13/30 also lists "Not needed (no rule reads them)", which is pruning, explained on 16/30.
  - It is labelled "FT L4-D, fold 0, τ = 0.818" five slides before the fine-tuning slide.
- **Fix:**
  - Swap 13/30 and 14/30, so the order is rules then example.
  - On the example slide, change the footnote to "Answers from our fine-tuned 4B model (slide 18), τ = 0.818 chosen on dev."
  - Replace "Not needed (no rule reads them): …" with "4 further questions skipped: no rule reads them (slide 16)."
  - Also: once the example follows, 14/30's third bullet ("The model answers small local questions, not the whole verdict") repeats 10/30. Cut it, and cut the "We also re-implemented the rules in Python…" sentence (backup material). The rules slide then fits in 20 s.

### 6. The fact-attribution slide is a result placed in Methods, before fine-tuning and before any result (17/30 p20): MED, logic
- **What is wrong:** 17/30 starts from "FT L4-D's own answers, 0.826" and shows exec_all → 0.957. The audience has not yet seen fine-tuning (18/30) or the .826 result (21/30–25/30). The slide's natural role is to answer "why not near-cloud?", which is the question 25/30 raises.
- **Fix:**
  - Move 17/30 to directly after 25/30 (the gap slide). Retitle it "Where is the remaining gap? Fixing exec_all alone gives 0.957".
  - The oracle result (rules 0.991 with true facts) is already stated in the method slide (12/30 → merged slide), so Methods loses nothing.
  - Drop the duplicate last bullet "All facts true: 0.991 …"; the grey bar and footnote already show it.
  - This also sets up take-away 6 ("Remaining gap = path feasibility").

### 7. "Qwen read-out", the baseline of the key slide, is defined on a 10-second table slide (20/30 p24; used on 21/30, 22/30, 25/30, 28/30): MED-HIGH, readability/delivery
- **What is wrong:**
  - 20/30 is a nine-row table plus a two-line definition, with a 10 s budget (366 wpm in the notes).
  - "Read-out" is the "before" bar on the key slide 22/30 and the source of the 66 % in the title of 25/30.
  - If the audience misses this one sentence, 22/30 is unreadable.
- **Fix:**
  - Introduce the term where decision models are introduced. On 9/30, decision column, change the last line to "Jev, Intern-Decision-4B, ours; **Qwen read-out** = untuned Qwen3.5-4B read this way (our LoRA's starting point)".
  - On 20/30, keep the definition line but raise the budget to 20 s, using the 20 s saved in issue 4.
  - On 22/30 the legend already says "before: Qwen read-out (untuned, same weights)", which is good; keep it.

### 8. Symbols used before they are defined on the first content slides (1/30 p3, 2/30 p4, 3/30 p5, 8/30 p11): MED, readability
- **What is wrong:**
  - 1/30 shows a bar "FT L4-D (opt.) (local)" on the first content slide.
  - 2/30 uses "L1–L4", "macro-F1" and "eval, 2,656 units". Its caption reads "Macro-F1, leak = positive class", which is misleading, because macro-F1 averages both classes.
  - macro-F1 is defined only on 8/30, where it shares a 15 s budget with the split, the bootstrap and speed.
- **Fix:**
  - 1/30: relabel the bar "ours: fine-tuned 4B (local)". This is a label change in `make_figures.py`, no new data. Delete the duplicate budget line under the figure (`sections/1_intro.tex:10`); the figure already shows IDE / pre-commit / CI.
  - 2/30: replace the caption at `sections/1_intro.tex:27` with "Macro-F1 = mean F1 of 'leak' and 'no leak' (always 'leak' = 0.33). Dots = prompting strategies, defined in Methods."
  - 8/30: reduce to three bullets (split / CI / fine-tuning folds) and delete the "Speed" bullet, which was said on 1/30. Raise the budget to 20 s.

### 9. Figure and table text below 7 pt on slides that must be read live (3/30 p5, 17/30 p20, 11/30 p14, 13/30 p16, 2/30 p4): MED, readability
- **What is wrong:** figure fonts are scaled down on the slide.

  | Slide | Element | Scale on slide | Size on slide |
  |---|---|---|---|
  | 3/30 | `hook_original.pdf` (8.5–10 pt in matplotlib) | ~0.70 | ≈ 6–7 pt (legend and x-label ≈ 6 pt) |
  | 17/30 | `df_attribution.pdf` (8.5 pt) | ~0.68 | ≈ 5.8 pt (bar labels unreadable at the back) |
  | 2/30 | `df_intro_quality.pdf` | ~0.84 | ≈ 6.7–7.5 pt |
  | 11/30 | code table | — | ≈ 6.7 pt |
  | 13/30 | code listing | — | ≈ 6.7 pt; p_yes column ≈ 6 pt |

- **Fix:**
  - 3/30: give the figure column 0.62 → full width. Delete the right-hand bullets, which repeat the bars verbatim (.935 / 1.000 / .822), and keep only "Templates reveal the label." under the chart.
  - 17/30 (after the move in issue 6): figure at `width=0.62\textwidth`, with tick labels shortened to "+ exec_all", "+ rel", etc.
  - 13/30: cut the listing to lines 4, 13, 19–20 plus "…", which allows `\small` code.
  - 11/30: resolved by issue 4.

### 10. The limitations slide mislabels a macro-F1 as a threshold (29/30 p34): MED, logic
- **What is wrong:** "it favours the baseline (dev τ: 0.373)". The value 0.373 is Intern L4-D's *macro-F1* at the frozen dev τ = 0.18, not a τ. A reader will take it as τ = 0.373.
- **Fix:** `sections/4_discussion.tex:55` → "it favours the baseline (with the frozen dev τ = 0.18 it scores 0.373)."

### 11. Internal-process wording on slides the audience will read (16/30 p19, 29/30 p34, 26/30 p30, 7/30 p10, 12/30 p15; backup p54): MED, readability

| Slide | Current wording | Proposed wording |
|---|---|---|
| 16/30 | "post-hoc (user-approved 2026-11-24)" | "decided after the eval run; same trained models, same τ, identical verdicts" |
| 29/30 | "verdicts identical, approved 2026-11-24" | "decided after the full run; verdicts identical" |
| 26/30 | "L4-D row: yes." | "All rows, incl. FT L4-D, from the live recording." |
| 26/30 title | "the old LoRA" | "the unit-label LoRA" (also in 26/30 body and backup p63) |
| 7/30 and 16/30 | "per layer", "on all 4 layers" | "per dataset", "on Original, Debiased, DeadFree and Placebo" |
| 12/30 | "v1 → v3c", "rules v1" | Drop the version tags on main slides (resolved by issue 4) |
| Backup p54 | "Rules v1 written by the parent … (contract)" | "Rules written by us before any L4-D data existed" |

### 12. The same three shortcut numbers appear three times (3/30 p5, 5/30 p8, 19/30 p23): LOW-MED, logic (redundancy)
- **What is wrong:** .935 / 1.000 / .822 appear as a chart and as bullets on 3/30, as a table on 5/30, and as table row 1 on 19/30. The notes for 5/30 already say "do not repeat it here", but the slide does.
- **Fix:** on 5/30, delete the "One-line cue / macro-F1" table and widen the listing and the dataset bullets. Keep the bottom line "⇒ Debiased removes the structure cue, DeadFree the free-token cue." Budget 40 s → 30 s.

## 3. Per-slide notes (main slides)

- **1/30 (p3):** Good hook. Relabel "FT L4-D (opt.)" to "ours" and delete the duplicate budget line (issue 8).
- **2/30 (p4):**
  - Fix the macro-F1 caption (issue 8).
  - Minor: the caption says "L1–L4", but the decision models show only L1–L3. Say "prompting strategies".
- **3/30 (p5):** The chart font is too small and the bullets duplicate the bars (issue 9). The title is excellent.
- **4/30 (p6):** Add the near-cloud and gap definitions. Replace "paid/free" (issue 3).
- **5/30 (p8):** Drop the repeated cue table (issue 12). The listing is clear.
- **6/30 (p9):** Ok. "the bias of Germano et al." could read "the template bias reported by Germano et al."
- **7/30 (p10):**
  - Clear; Placebo is well explained.
  - The good example shows only the always-true guard, while the footnote says goods also get a dead free. Add one grey line `if (sym_7 != 5) { free(data); }  // dead, never runs` under "good", or say it aloud.
- **8/30 (p11):** Too much for 15 s (issue 8). Delete the "Speed" bullet.
- **9/30 (p12):**
  - Ok. Add the Qwen read-out definition (issue 7).
  - "τ … 0.5 for Jev and Intern-Decision" is true for L1–L3; for Intern L4-D it was set after eval (disclosed on 29/30). Fine as is.
- **10/30 (p13):** Good overview diagram. "s", "f", "r" in the fact list are not explained; say "s = statement, f = release, a = allocation" aloud.
- **11/30 (p14):** ≈ 6.7 pt table. Merge with 12/30 (issue 4). The weak-point line is the best part; keep it.
- **12/30 (p15):** The densest slide in the deck. Merge with 11/30 and move the detail to backup (issue 4). Keep the orange bottom line verbatim.
- **13/30 (p16):**
  - Strong worked example. Put it after the rules and fix the forward references (issue 5).
  - notes.md is consistent ("4 of 8").
- **14/30 (p17):** Show it before 13/30. Cut the third bullet and the Python sentence (issue 5).
- **15/30 (p18):** Excellent for this audience (may/must, allocation sites, Datalog, soundy). Keep. 45 s is right.
- **16/30 (p19):**
  - Good graph. Reword "user-approved" (issue 11).
  - Drop the clause "Debiased bad (no free) 2 of 5"; it introduces a third variant for no gain.
  - **notes.md is inconsistent with the slide.** Notes §16 says "2 of 5 questions asked for the bad version, 4 of 8 for the good one". The slide says DeadFree bad 4 of 8, good 4 of 8, Debiased bad 2 of 5. Fix the notes.
- **17/30 (p20):** Move to Results after 25/30. Enlarge the figure (issues 6 and 9).
- **18/30 (p21):**
  - Ok. "head from tied Yes/No rows" is jargon. On the slide, say "classifier head initialised from the Yes/No token embeddings", or drop it from the spoken text.
- **19/30 (p23):**
  - Good table; the residual G2B cue is disclosed honestly.
  - "From here on … DeadFree only" is redundant because 1/30, 2/30 and 17/30 were already on DeadFree. Change to "All model comparisons are on DeadFree."
- **20/30 (p24):** Budget too short for the read-out definition (issue 7). The title says "three local models", but five local rows are listed. Retitle "Models: 2 cloud, 3 local baselines, ours".
- **21/30 (p25):**
  - The title overclaims: "the 4B generator *cannot* write them". Qwen L4 is .706, above its L1 and L2. Change to "…; the 4B generator writes them poorly".
  - Rotated value labels are ≈ 7 pt, borderline.
  - Orange means L4/L4-D here, but DeepSeek on 1/30–2/30 and "cloud" on 23/30. Mention it aloud ("orange = facts").
- **22/30 (p26):**
  - Key slide; clear design. Keep.
  - Optional: label the dotted lines with their values (.533 / .760 / .706). Say aloud that in the L4-D group the dotted line is gen. **L4**.
- **23/30 (p27):**
  - Good title and honest. The labels "Jev L1, L3" and "DeepSeek L3, L4" overlap markers near 1 s (cosmetic).
  - Cut the notes to the front and the Clang SA sentence (issue 1).
- **24/30 (p28):** Honest and readable. The orange bottom line is the message; keep it. 40 s is fine if the break-even figures are moved to IF ASKED.
- **25/30 (p29):** Put the gap definition first and add the gen. L3 69 % reference (issues 2 and 3). Its title needs the same nuance as take-away 2.
- **26/30 (p30):**
  - The demo is well chosen: the same unit as 13/30. Reword "old LoRA" and "L4-D row: yes" (issue 11).
  - 1:30 is realistic only if the demo is pre-launched. Have the replay command already typed in a second terminal.
- **27/30 (p32):**
  - Ok; well argued and does not overclaim.
  - In the notes, SAY only the table header line and the orange line. The ledger numbers are already on the slide.
- **28/30 (p33):** Reword items 2 and 4 (issue 2). Otherwise this is a good summary.
- **29/30 (p34):** Fix the τ / macro-F1 mislabel and the "approved" wording (issues 10 and 11). The honest content is good.
- **30/30 (p35):** Ok.
- **Closing (p36):** Good one-line answer. Change the second line per issue 2.

## 4. Backup slides: real problems only

- **p54 "how L4-D was designed":** "written by the parent … (contract)" (issue 11).
- **p40 "on Debiased, the unit-label LoRA passed the near-cloud test":**
  - The chart is shrunk to about 4–5 pt and unreadable on a projector.
  - If this slide is shown in Q&A, delete the chart and enlarge the three bullets. They already carry .984 vs .995, 105 ms vs 715 ms and .372.
- **p60 "Debiased latency (v3 measurements)":** The table is about 4 pt and unreadable. It is an archive slide. Never show it; answer latency questions from p49 instead.
- **p39 and p63 naming:**
  - p39 uses "LoRA decision model L1" and "L4-D decision model (opt.)"; the main deck uses "FT L1" and "FT L4-D (opt.)". Rename for consistency.
  - p63's "ms" column (FT L4-D 223 ms, Clang SA 191 ms) differs from the DeadFree medians on the main slides (472 ms, 18 ms). Add "ms = this one unit, incl. process start".
- **p65–p69 (result files):** Unreadable, but fine as provenance. Do not navigate into them during Q&A.

## 5. What works well and must be kept

- Assertion-style titles throughout, especially 21/30, 22/30, 23/30 and 25/30. Do not turn them into topic titles.
- The plain "Not yet near-cloud" verdict, with the pre-registered test and the CI (25/30, closing). Also the explicit "Clang SA dominates every local LM" title (23/30) and the first limitation.
- 22/30: the same weights before and after LoRA, with the untuned-generator dotted line. It is the clearest evidence in the deck that the training label decides what is learned.
- 15/30 (course ideas mapping): ideal for this audience.
- 13/30, the worked example with real p-values, tied to the live demo unit (26/30). The repeated unit makes the demo instantly understandable.
- The Placebo control (7/30) and the honest residual G2B cue (19/30).
- 24/30: the cost slide that admits cost is not where local wins.
- Numbers are consistent across slides; I checked .826, .863, .533, .752, 89 %, 66 %, 472/895 ms, 1.9× and .855 / 18 ms on 1, 21, 22, 23, 24, 25, 28, 29 and the closing slide. Keep generating them from `numbers.tex`.
- The citation scheme (first-use footer, then only the number, and a References slide) is consistent.
- The cut list in notes.md and the demo fallback.

## 6. Suggestions considered and rejected

- **Move the live demo before the results (after 18/30) as a hook.** Rejected: it works as the climax and relies on 13/30. Moving it would also put "not yet near-cloud" after the demo's "L4-D stays correct", which reads as overclaiming.
- **Cut L4 entirely and present only L4-D.** Rejected: DeepSeek L4 (.900) is DeepSeek's best strategy and the contrast "write facts vs answer facts" is part of the argument. Issue 4 shrinks L4 instead.
- **Redefine the gap from the best untuned form (gen. L3), so FT L4-D closes about 64 %.** Rejected: "89 % from untuned Qwen L1" is a fixed fact. Issue 2 only adds the 69 % reference point next to it.
- **Fix the ≈ 6.5 pt citation footers.** Rejected: they are references, not content; enlarging them costs slide space. The citation rule is fixed.
- **Unify the colour semantics (orange = DeepSeek / L4 / cloud / alert).** Considered real but cosmetic, and it requires regenerating several figures the night before. A spoken cue on 21/30 is enough.
- **Add CIs or significance markers to the Pareto plot or to the 21/30 bars.** Rejected: it adds clutter. The CIs that matter are on 22/30 and 25/30.
- **Swap 19/30 (shortcut table) into Methods next to DeadFree.** Rejected: it is a measurement that validates the benchmark, and opening Results with "the benchmark works" is a good transition.
- **Merge 27/30 (privacy) into 24/30 (cost).** Rejected: privacy is the strongest argument for staying local and deserves its own 30 s.
