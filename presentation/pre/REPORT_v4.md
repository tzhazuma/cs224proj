# REPORT v4: slides "Near-Cloud Quality on a Local Device?"

## v4.4 update (2026-11-24 ~20:15 PST, parent 19:45 / 19:50 / 20:08)

Build: `make && make check && make pngs` clean ("clean: no errors, overfull boxes or missing fonts";
"citations: ok (30 pages with sources, 85 footer entries, every entry has a superscript)"). main.pdf **61 pages**
(24 numbered main frames unchanged; backup +3: two-track tables, all-labels Pareto, Jev L4-D).

Changed frames
- Main 5 "Original Juliet CWE-401: synthetic, templated, gameable": one frame, lighter. Full-width three-line
  listing (`lstdefinestyle{unitbig}`, \small) with aligned comments (leak / no heap / freed); three bullets (1,658
  cases; 42 families × 48 variants; 1 bad + 1 good = 3,316 units); table with the two one-line cues (.935, 1.000) and a
  grey Clang SA reference row (.822); one closing line. Dropped vs v4.3: the "why" column of the cue table and the
  goodB2G body lines. No split, timing unchanged (0:40).
- Main 18 is now a FIGURE `figures/df_tracks.pdf` ("Facts lift every local decision model; the 4B generator cannot
  write them"): two panels (generative L1–L4 | decision L1, L2, L3, L4-D), same y-range, one line per model, cloud
  dashed + hollow, local solid, ours = green star + thick line, missing L2 joined by a thin dotted segment, best
  point per model annotated, shared legend below. Two take-away lines + one caption line. The generated tables moved
  to backup "Backup: two tracks × four strategies, all numbers".
- Main 20 Pareto: title "Clang SA dominates every local LM; FT L4-D is the most accurate of them". Front now over
  model-based AND static methods (dynamic stays a reference line):
  **grep (.333, 1 µs) → Cppcheck (.492, 9 ms) → Clang SA (.855, 18 ms) → DeepSeek L3 (.875, 810 ms) → Jev L1 (.946,
  912 ms) → Jev L3 (.949, 923 ms)**; no local LM is on the front. Plot sized for slide scale ≈1 (fonts ≈9 pt), legend
  outside right, budget shading dropped (dotted lines + small labels), labels only for front, ours, static tools and
  each model's best strategy, hand-placed (`PARETO_LABEL_AT`) without overlaps; one-line caption, long text in
  notes §20. Backup "DeadFree Pareto, every point labelled" (`figures/df_pareto_full.pdf`).
- Main 21: bullet "Same facts, cloud decision model: Jev L4-D .907 (+0.081 vs FT L4-D); Jev L3 .949"; CI header
  cites the bootstrap.
- Backup "Jev L4-D, the cloud decision model on the same facts" (new): τ 0.5 pre-specified (.907 [.875, .935], P
  .847, R .995, gap 113 %) and **dev-chosen τ 0.27** (.944, backup only); paired vs DeepSeek L4 +.007 [−.028, +.039]
  n.s., vs Jev L3 −.042, vs FT L4-D +.081; exec_all accuracy .975 vs .831 (FT); realloc_safe FPs; latency 967 ms
  with concurrent questions. Hand-typed fact accuracies carry `% src: REPORT_jev_l4d.md`.
- Backup two-track caption no longer says "Jev L4-D = cloud ceiling" (it is not: Jev L3 is higher).
- Citations everywhere: `\sref{key}` superscript at the first mention, per-frame numbered footer (6.5 pt, at most two
  lines, `\smash`ed above the page number). `tools/check_citations.py` (run by `make check`) reads
  `build/main.sref` (B = superscript, F = footer entry, H = footer height, per page) and fails if the sets differ,
  a number maps to two keys, numbers are not 1..k in first-mention order, a footer is taller than two lines
  (19 pt), or a section still uses `\slidecite`. Removed citations: CS224 lectures (lecture names stay as plain
  text on the course-ideas slide), DeepSeek (deepseekdocs, deepseek2026v4), Jev (typesafe2026jev). Short forms in
  `sources.tex` shortened (the tool name is at the mention).
- Frame-level sources dropped because the name appears only inside a generated table/macro (no place for a
  superscript): Clang SA on main 22 (demo) and backup demo; Qwen/Intern/LoRA on backup "strategy × local model";
  Qwen/Intern/Clang SA on backup "by flow category"; Soufflé on backup "L4 v3 rules"; vLLM on backup method matrix and
  Debiased latency. Each is still cited on other frames. Main 20 Pareto has no citations (short caption).

Data (Jev L4-D landed, JEV_L4D_READY 20:01): jev_l4d .907 [.875, .935], latency .967 s (questions of a unit sent
concurrently; local L4-D is sequential); jev_l4d_devtau .944 (secondary). Nothing pending in main.pdf.

## v4.3 update (2026-11-24 ~19:30 PST, user review fixes 1–10)
- Build: `make && make check && make pngs` clean; main.pdf 58 pages (24 numbered main frames + backup); no undefined
  `\res`, no "??" citation key in the PDF text.
- Fixes 1–8 (frames by footer number): new slide 5 "Original Juliet CWE-401: synthetic, templated, gameable" (listing,
  cue table grep / static void, Clang SA reference; counts from `\res{x}{juliet_*}`); slide 8 split + plain macro-F1
  and family bootstrap CI (`\res{x}{boot_*}`), τ no longer defined there; slide 9 prompt input / output per model kind
  (τ: dev for our models, 0.5 for Jev and Intern-Decision); slide 10 "Datalog engine (Soufflé, leak.dl)" + site
  footnote; slide 13 kept/dropped table, "arrow = the rule reads this fact", demo counts 2 of 5 / 4 of 8
  (`\res{x}{demo_l4d_*}`); slide 14 retitled "Which wrong facts cost the most? Fix one fact type at a time"; slide 17
  defines Qwen read-out (table row + footnote).
- Fix 9, two tracks (DeadFree full eval only, all via macros): slide 18 "Two tracks × four strategies (DeadFree)",
  generated tables `figures/df_track_generative.tex` (Qwen3.5-4B, DeepSeek; L1–L4) and `figures/df_track_decision.tex`
  (Qwen read-out, Intern-Decision, ours (LoRA), Jev; L1, L2, L3, L4-D) from `methods.json deadfree.tracks`; bold = best
  cell per row (computed); read-out L1/L3 (.351/.334) moved into the main table; "–†" for no L2 (FT saw ≈1,800
  labelled units; L2 prompt 2.4× longer; src PLAN.md). Slide 19 "FT: unit labels stay below the baselines, fact labels
  beat them": same-weights bars read-out → LoRA per strategy with Intern (dashed) and Qwen gen. (dotted) reference
  lines, Debiased .984 → DeadFree .372, paired Δ FT L4-D − Intern L4-D +.027 [+.003, +.054]. The earlier title "only
  fact labels transfer" was dropped because FT L3 is +.304 over its read-out. Slide 20 Pareto: shape = track (circle
  generative, diamond decision), colour = cloud/local, star = ours, static grey, dynamic dashed reference; legend
  9.5 pt. Slides 17, 21, 23 made consistent (Jev role "L1–L3, L4-D"; "decision-track cloud ceiling: Jev L3, Jev L4-D";
  take-away 3 with Debiased → DeadFree FT L1).
- Jev L4-D: `deadfree.expected: ["jev_l4d"]`. Until `juliet_full/analysis/deadfree/JEV_L4D_READY` and the rows exist,
  the slide 18 cell and slide 21 value print grey "pending" and the Pareto shows "pending: Jev L4-D"; a plain `make`
  fills them (and the bold cell of the Jev row is recomputed). Wording is neutral ("cloud ceiling of the decision
  track"). `jev_l4d_devtau` is excluded from the Pareto (backup only). Paired deltas with jev_l4d appear as
  `\res{df-x}{pd_jev_l4d__<b>}` once the JSON has them; they are not yet referenced on a slide.
- Fix 10, per-slide sources: `\slidecite{...}` (main.tex) prints a 5.5 pt grey line in the frame footer, left of the
  page number; short forms in `sources.tex` keyed by `report/final_en/references.bib` keys. Keys used: sardjuliet13,
  black2018juliet13, mitrecwe401, germano2025biased, risse2024limits, risse2025topscore, clangsa, inferpulse,
  codeqldocs, cppcheck, serebryany2012asan, lsan, nethercote2007valgrind, jordan2016souffle, deepseekdocs,
  deepseek2026v4, typesafe2026jev, qwen35card, zhu2026interndecision, nie2025vulnllmr, fu2022linevul, hu2022lora,
  zhang2026anyjev, zhao2026cyberjev, kwon2023vllm, wang2026nesa, wang2024llmdfa, efron1979, mcnemar1947, holm1979.
  Without a bib entry: gcov (gcc.gnu.org/onlinedocs/gcc/Gcov.html), tree-sitter (tree-sitter.github.io). Lectures:
  CS224 Lecture 1 (Introduction), 3–4 (Data Flow Analysis), 10 (Pointer Analysis), 17 (Datalog-Based Program
  Analysis), 18 (Soundiness).
- notes.md: timing table rebuilt for 25 rows (still 17:00), new section 5, sections 8–10, 13, 14, 17–21 rewritten for
  the two tracks; Q&A unchanged.

## v4.2 final pass (2026-11-24 ~10:30 PST, latency csv final, commit aa001d0 of the latency lane)
- Rebuilt from the final `latency_deadfree.csv` (primary rows). `make && make check && make pngs`: clean, 57 pages; no
  undefined `\res`; no "pending" in any figure or slide text (only the provenance page explains the mechanism).
- Numbers per slide (DeadFree, concurrency-1 median): slide 1 DeepSeek L1 895 ms, Jev L1 912 ms, Qwen L1 347 ms,
  Intern L1 135 ms, FT L4-D (opt.) 472 ms; slide 17 latency panel Qwen 347/382/360 ms/1.18 s, Intern 135/267/167/658 ms,
  LoRA L1 120 ms, L3 143 ms, L4-D 472 ms; slide 19 adds DeepSeek 0.81–1.01 s, Jev 0.91–0.96 s, VulnLLM-R 8.05 s,
  Clang SA 18 ms, Cppcheck 9 ms, Infer 256 ms, CodeQL 7.41 s, grep 1 µs (drawn off-scale at the left edge, labelled so),
  ASan/LSan 135 ms and Dynamic-enhanced 1.17 s (markers on their reference lines); slide 20 FT L4-D 472 ms, Intern L4-D
  658 ms, DeepSeek L1 895 ms, 1.9× (DeadFree values); slide 23 Clang SA 0.855 at 18 ms.
- Claims checked against the points: FT L4-D (.826, 472 ms) dominates untuned Intern L4-D (.799, 658 ms) and is the
  most accurate local model; the model-based front is FT L1 → Intern L1 → FT L3 → Intern L3 → Qwen L3 → FT L4-D →
  DeepSeek L3 → Jev L1 → Jev L3. Clang SA (.855, 18 ms) is above and left of every local model (limitations slide).
- Qwen read-out L4-D has no latency row: new `methods.json` key `deadfree.latency_not_measured: ["readout_l4d"]`;
  it is excluded from the Pareto plot, the slide 17 panel shows "not measured", the backup table "n/m".
- Pareto labels: `label_points(..., obstacles)` now avoids unlabelled markers (cloud points, the star), which fixes the
  FT L4-D / Infer overlap.
- Slide 18: "Fact FT vs Intern L4-D" → "FT vs Intern L4-D" (line no longer wraps).
- The only remaining "×faster" outside slide 20 is the Debiased backup (LoRA L1 0.105 s vs DeepSeek 0.715 s, ≈7×),
  explicitly labelled Debiased.
- notes.md: all latency numbers updated to the final values (slides 1, 17, 19, 20, 23).
- Open: the demo slide still cites `demo/recordings/stage_final.json`; the parent rebuilds it after `stage_final_v2.json`.

## v4.1 update (2026-11-24 ~09:45 PST, English fixes only; the Chinese version was cancelled by the user)
- Intern-Decision L4-D is final (`intern_l4d`, τ 0.5): .799 [.770, .823], gap closed 81 % vs DeepSeek L1. Its dev-τ
  variant (`intern_l4d_devtau`, τ 0.18) .373, recall .037 appears in backup only. A new backup frame, "Intern-Decision
  L4-D and its threshold", discloses that τ 0.5 was chosen after seeing eval (it favours the baseline) and explains
  the dev-τ failure (from `deadfree_quality.json` notes).
- Paired deltas come from `deadfree_quality.json` `paired_deltas` via `\res{df-x}{pd_<a>__<b>}` (+`_ci`):
  FT L4-D − Intern L4-D +.027 [+.003, +.054]; Intern L4-D − Qwen read-out L4-D +.047 [+.029, +.064].
- Main message is now "the strategy does most of the work". Reworded claims:
  - slide 2 "best untuned local" → "best untuned local prompt (L1–L4): Qwen L3" (because untuned Intern L4-D .799 is higher);
  - slide 17 title "For local models, fact questions beat every prompt strategy" → "The strategy does most of the
    work: L4-D lifts an untuned decision model". The old title was false for untuned Qwen (read-out L4-D .752 < Qwen L3 .760);
  - slide 18: Intern L4-D bar added; "FT vs best untuned" on L4-D is +.027 (vs Intern L4-D), no longer +.074; paired CI on the slide;
  - slide 19 title "best local point" → "most accurate local model" (untuned Qwen L1–L3 are faster);
  - slide 20 title → "L4-D closes 81 % of the gap untuned, 89 % fine-tuned; not near-cloud" (both percentages via `\res`).
    Its table now has an Intern L4-D row, and the latency/speed-up lines are bullets;
  - take-aways title → "the strategy does most of the work", with new points "Facts + Datalog do most of the work" and
    "Fact labels add a little (+.027)";
  - limitations: the "Pending" item is replaced by the Intern L4-D τ disclosure;
  - standout: "Program-analysis facts do most of the work; fine-tune on facts, not on verdicts."
- Latency: `load_deadfree` now reads only `role == primary` rows of `latency_deadfree.csv` (the prediction configuration,
  i.e. the fallback kernel). The Debiased backup line adds L4-D (opt.) 0.214 s (`% src: juliet_full/l4d_ft/REPORT_stage1.md:137`).
- Pareto: one label per cloud service ("DeepSeek L1–L4", "Jev L1–L3"); "all questions" point for unpruned L4-D; the
  grey "latency pending" strip disappears automatically when nothing is pending.
- Backup by-flow table: Intern L4-D row added. Deck now 57 pages (title, 4 dividers, 23 numbered main frames, standout, 28 backup pages); the frame list below shows v4 titles, the reworded ones are listed above.
- notes.md is updated for all of the above (+ Q&A "Was the Intern L4-D threshold chosen fairly?" and "If the strategy does
  most of the work, why fine-tune at all?").
- Pending at 09:45: DeadFree latency for Intern L1–L3, Intern L4-D, Qwen read-out L4-D, CodeQL, Infer, grep, ASan/LSan,
  Dynamic-enhanced. `readout_l4d` has **no row at all** in `latency_deadfree.csv`, so it will stay pending unless the
  latency lane adds one.


Lane slides-v4, 2026-11-24 (build ~08:10 PST). Deck: `presentation/pre/main.pdf`, v4: 56 pages = title + 4 section
dividers + 23 numbered main frames + standout + 27 backup pages (incl. generated provenance pages); v4.1: 57. Beamer metropolis, 16:9,
English. Build: `make && make check && make pngs` → "clean: no errors, overfull boxes or missing fonts".

v3 sources (main.tex, sections/, make_figures.py, methods.json, latency_c1.csv, notes.md, main.pdf, REPORT_v3.md)
were copied to `presentation/pre/archive_v3/` before any edit. `presentation/pre_v1_backup_20261124/` and
`presentation/demo/` were not touched. No git, API or GPU calls.

## Narrative
Strategy × fine-tuning on DeadFree. Cloud = DeepSeek V4.1 Flash (generative API) and Jev (TypeSafe decision API);
local = one RTX 3090. Unit-label fine-tuning (L1/L3) learns "a free() means no leak" and is worse than untuned;
fact-label fine-tuning (L4-D) is the only fine-tuning that helps (.826), closes ≈89 % of the gap to DeepSeek L1,
but misses the pre-registered near-cloud criterion (−.037 vs ≥ −.02). From the dataset slide on, every model
comparison is DeadFree only.

## Frame list (main, numbered n/23)

| # | Section | Title | Content / source |
|---|---------|-------|------------------|
| – | – | Title | Near-Cloud Quality on a Local Device? / Program-Analysis-Guided Decision Models… |
| 1 | Intro | Leak checks must fit a developer's time budget | `df_intro_time.pdf` (DeadFree c1 latency, budget bands IDE/pre-commit/CI) |
| 2 | Intro | On DeadFree, cloud models are far ahead of local ones | `df_intro_quality.pdf` (DeepSeek, Jev, Qwen, Intern, VulnLLM-R; ranges over L1–L4) |
| 3 | Intro | Original Juliet can be gamed: a one-line rule beats Clang SA | `hook_original.pdf`; grep .935, static-void 1.000, Clang .822 |
| 4 | Intro | Question: near-cloud quality on a local device? | TikZ, 3 sub-questions |
| 5 | Methods | Debiased: good units now look like bad units | TikZ |
| 6 | Methods | DeadFree adds a free that never runs | code listing + Placebo control |
| 7 | Methods | We test on unseen flow variants | TikZ split (dev 9 variants, 3 folds 472/424/432 groups) |
| 8 | Methods | L1–L3: ask for the verdict, with more or less help | table; generative vs decision |
| 9 | Methods | L4 and L4-D: the model supplies facts, Datalog decides | TikZ pipeline + 5 question types |
| 10 | Methods | Three rules turn the answers into a verdict | Datalog listing (rules v1) |
| 11 | Methods | The design follows the course's program-analysis ideas | table with lecture citations (verified, see below) |
| 12 | Methods | Asking only what the rules read halves the questions | rule-dependency graph; 13 → 6 questions, 0 verdict differences; "Optimized inference, post-hoc (user-approved 2026-11-24)" |
| 13 | Methods | With correct facts the rules are near-perfect; exec_all is the bottleneck | `df_attribution.pdf`; oracle .991 (FP only), exec_all .826 → .957 |
| 14 | Methods | Fine-tuning: one recipe, different labels per strategy | LoRA r16 α32, 32.5 M (0.70 %), labels per strategy, ≈68 min/fold |
| 15 | Results | DeadFree removes the label shortcuts; one cue is left in G2B goods | probe table Orig/Debiased/DeadFree + Clang ref; G2B AUROC .986; "DeadFree only" |
| 16 | Results | Two cloud services, three local models, one fine-tuned model | model table |
| 17 | Results | For local models, fact questions beat every prompt strategy | `df_strategies.pdf` (quality + log latency) |
| 18 | Results | Fine-tuning on unit labels hurts; fine-tuning on facts helps | `df_before_after.pdf`; L1 .533/.584 → .372, L3 .760/.664 → .639, L4-D .752 → .826 |
| 19 | Results | FT L4-D is the best local point, still below the cloud | `df_pareto.pdf` (x c1 latency log, y DeadFree macro-F1, front, static grey, dynamic dashed) |
| 20 | Results | We close most of the gap, but not near-cloud by our own criterion | Δ/CI/gap vs DeepSeek L1 and L4; criterion not met; latency line |
| 21 | Results | Live: one dead free fools grep and the old LoRA, not L4-D | `strdup_char_01` DeadFree code, flipped/held lists, exec_all(free)=no |
| 22 | Discussion | Take-aways: what to fine-tune matters more than whether | 5 points |
| 23 | Discussion | Limitations | Clang SA as good and faster; synthetic; post-hoc pruning; τ/dev; one GPU; pending |
| – | – | Standout | "Close (89 % of the gap), not yet near-cloud" + Questions |

## Backup frames
Shortcut origin (code); task and data; Original vs Debiased all detectors (`original.tex`); Debiased near-cloud
(`nearllm.pdf`, LoRA L1 .984 vs DeepSeek .995, Δ −0.011 [−0.014, −0.008] typed with `% src:
near_llm_bootstrap.py`, Debiased latencies labelled "Debiased"); Placebo control table; paired tests Debiased
(McNemar/Holm, `% src: report/final_en/tables/res_mcnemar.tex`); fact attribution table; oracle; L4-D per fold;
DeadFree by flow category (`df_by_flow.tex`); strategy × local model table (`df_strategies.tex`); VulnLLM-R-7B;
prompts + 5 L4-D templates; L4-D rules v1 complete; v3 L4 `leak.dl`; method matrix; cost (+FT cost); Debiased
latency (v3, labelled); label re-check; dynamic reference; demo table (`demo.tex`); DeadFree result files;
provenance (generated, run file + sha256).

## Data sources
- DeadFree quality: `juliet_full/analysis/deadfree/deadfree_quality.json` (methods: tp/fp/tn/fn, P/R, macro-F1 +
  CI, Δ and gap closed vs DeepSeek L1/L4 + CIs, by_flow; `strategy_x_ft` table). → `\res{df-<key>}{…}`.
- DeadFree latency: `juliet_full/analysis/deadfree/latency_deadfree.csv` (median/p90, hardware). First row per
  `quality_key` is used; Intern "(fallback kernel)" rows are ignored. → `\res{df-<key>}{lat|p90}`, figure x-axes.
- Probes: `juliet_full/data/build/probes_layer3.json` (static_void, grep_v0, bow_lr macro-F1 and AUROC per subset).
- Pruning: `juliet_full/l4d_ft/results/scores/prune_test.json` (questions full vs pruned, verdict differences).
- Fact attribution / oracle: `juliet_full/analysis/l4d_peek/fact_error_attribution.out.txt`.
- L4-D per fold: `juliet_full/l4d_ft/results/scores/lora_l4d_opt_<layer>_eval_r1.json`.
- L4-D unit answers (demo row): `juliet_full/l4d_ft/results/lora_l4d_opt/<layer>/eval_r1_units.jsonl`.
- Debiased/Original/Placebo per-method scores: existing v3 machinery (`figures/methods.json` registry, scored with
  `juliet_full/analysis/score.py`), unchanged except the new `lora_l4d_opt` entry.
- Demo: `presentation/demo/recordings/stage_final_v2.json` if present, else `stage_final.json` (+ L4-D row from the
  frozen eval run, marked `*`), else `stage_dryrun.json`.
- Typed numbers with `% src:` comments: Debiased bootstrap (near_llm_bootstrap.py, seed 20261123), McNemar rows,
  fold sizes (`juliet_full/data/build/layer3.jsonl`), criterion (`PLAN.md:224-226`, not met `PLAN.md:34`), G2B cue
  (`juliet_full/lane_reports/2026-11-23_data_stage3.md:52`), FT cost (`juliet_full/l4d_ft/PROGRESS.md:8`), rules
  equivalence (`juliet_full/l4d/REPORT_stage1.md:99-100`), oracle FPs (`REPORT_stage1.md:91-97,102-110`), demo
  exec_all answer (`juliet_full/l4d_ft/results/lora_l4d/layer3/eval_r1.jsonl`, p_yes 1.8e-07).
- Lecture citations verified with pdftotext on `/home/barton/Documents/projects/cs224/slides/`: Lecture 10 Pointer
  Analysis (allocation-site abstraction; demand-driven), Lecture 3–4 Data Flow Analysis (may/must, reaching
  definitions vs available expressions), Lecture 17 Datalog-Based Program Analysis (EDB/IDB, negation), Lectures 1
  and 18 (sound/complete; soundiness). Magic sets are NOT covered by Lecture 17 and are not mentioned.

## Pending placeholders (fill in automatically on `make`)
As of 08:10 PST `latency_deadfree.csv` has only two measured rows: FT L4-D (opt.) 0.4447 s (p90 0.958 s) and
VulnLLM-R-7B 8.0465 s. Pending, drawn grey / printed *pending*:
- DeadFree latency of DeepSeek L1–L4, Jev L1–L3, Qwen L1–L4, Intern L1–L3, Intern L4-D, LoRA L1/L3, LoRA L4-D
  (unpruned), Clang SA, Cppcheck, Infer, grep, CodeQL, ASan/LSan, Dynamic-enhanced → slides 1, 17, 19 (figures),
  20 (speed-up vs DeepSeek L1, latency line), 23 (Clang SA latency), backup strategy table.
- Intern-Decision L4-D quality (`intern_l4d`, status pending) → slide 18 (bar + number line), slide 17, backup.
- Demo `stage_final_v2.json` (live L4-D row) → slide 21 footnote and backup demo table switch automatically.

## Open issues
- Near-cloud criterion is not met (−.037 vs DeepSeek L1); the deck says so on slides 20 and the standout.
- Intern-Decision quality on DeadFree is .584 in the data (task text said .583); the slides use the data.
- When latencies land, re-read slides 1, 17, 19, 20: sentences are generic, but the Pareto front and the "best
  local point" wording should be re-checked against the plotted positions.
- If Intern L4-D beats FT L4-D, the titles of slides 17–19 ("best local result") must be revised by hand.
- Pruning is post-hoc (user-approved 2026-11-24) and labelled as such; residual G2B cue (ALLOCA/new) stated.
- Main-frame count 23 (+ title, standout); within the ≤ ~25 budget; timing table in `notes.md` sums to 17:00.

## v4.5 update (2026-11-24, parent 21:20 + 21:30)

- Slide 18: back to grouped bars (figures/make_figures.py `plot_df_tracks`, `DF_STRATEGY_COLOR`): two panels with a shared
  0–1 y axis, groups = models, colour = strategy (L1→L3 light→dark blue, L4/L4-D orange), cloud hatched + "(cloud)",
  ours green/bold, missing L2 = "–†", 3-digit value on every bar (7.5 pt, rotated), one legend.
- Wording: "near-cloud" = only the pre-registered test (≥ DeepSeek L1 − 0.02); positive claim = "closes X of the gap"
  + speed-up. Slide 21 title "Not yet near-cloud: L4-D closes 66 % of the gap untuned, 89 % fine-tuned"; grey Clang SA
  row (−.008 [−.066, +.043], 97 %) + bullet "a static analyzer, not an LM, meets the near-cloud test". Standout:
  "Not yet: L4-D closes 89 % of the gap, 1.9× faster than the cloud." Backup title "on Debiased, the unit-label LoRA
  passed the near-cloud test". notes.md + README ("Wording and comparison rules (v4.5)") updated.
- Vertical vs horizontal comparison (user rule): slide 19 retitled "Same Qwen3.5-4B: unit-label FT < untuned
  generator < fact-label FT", Intern line removed, paired FT − read-out deltas per strategy from paired_deltas
  (L1 +.021 n.s., L3 +.304, L4-D +.074) and +.067 over gen. L3; slide 21 first row = Qwen read-out L4-D (66 %);
  take-aways 2/3/4 use read-out (+.401) and FT (+.074) only; model table role of Intern "side-by-side decision baseline".

## v4.6 update (2026-11-24, parent: cost slide)

- New main slide 21 (PDF p25), between Pareto (slide 20, p24) and gap (slide 22, p26): "Cost: rented GPU ≈
  DeepSeek L1; owned GPU pays only electricity". Table (DeadFree, per 1,000 units; macro-F1 / median latency / $):
  DeepSeek L1* .863 / 895 ms / $0.065; DeepSeek L4* .900 / 1.01 s / $0.110; Jev L3 (best cloud) .949 / 923 ms /
  $0.039; Jev L4-D (our strategy) .907 / 967 ms / $0.182; — FT L4-D (ours), rented 3090 .826 / 472 ms / $0.070;
  FT L4-D (ours), owned 3090† .826 / 472 ms / $0.006. *billed off-peak with prefix cache; at peak 2× (L1 $0.131).
  †electricity only (350 W): lower bound, excludes hardware. Bullets: one-off 2.3 GPU-h ≈ $1.16 + 0.14 CPU-h
  labelling; break-even (rented) ≈11k units vs Jev L4-D, ≈31k vs DeepSeek L4, never vs DeepSeek L1 / Jev L3;
  "Cost is not where local wins; latency (1.9×) and keeping code on-premise are." Plain grey source line in the
  body (7 pt, no \sref): RunPod, NVIDIA spec, GlobalPetrolPrices, ECB rate, accessed 2026-11-25.
- New backup frame "Backup: cost details (DeadFree, USD per 1,000 units)" (p54, after the old API-cost backup):
  all cloud rows (DeepSeek L1–L4 billed + peak, Jev L1–L3 + L4-D with calls per unit), FT L4-D rented batch / c1,
  Community $0.22/h, owned electricity, FT L1/L3 secondary; break-even table Secure / Community / electricity +
  DeepSeek-all-peak line; caveats (fold0 training incl. load + dev evals, all-data model ≈1.5× questions not
  measured, GPU time scaled full → pruned questions 0.506 s vs measured c1 0.508 s, exclusions). Old API-cost
  backup bullet "Local inference: no API cost" now points to it.
- Numbers: `figures/make_figures.py deadfree_cost_numbers(cost)` reads `juliet_full/analysis/deadfree/cost_deadfree.json`
  (`methods.json` deadfree.cost) → \res{df-<key>}{usd1k|usd1k_peak|usd1k_c1|usd1k_comm|usd1k_elec|gpus|gpus_c1|calls}
  and \res{df-x}{cost_*} (prices, one-off, cost_be_<scenario>_<key>, cost_bek_* in k, cost_peak_ratio). Added only;
  an assertion stops the build if a cost macro would overwrite an existing df- macro; all pre-existing lines of
  figures/numbers.tex are byte-identical (diff: 0 removed lines).
- Parent's "Team and division of labor" frame kept unchanged (slide 26). Main frames now 26 numbered + standout;
  deck 64 pages. Pareto and gap slide bodies pixel-identical to before (only page counter / progress bar differ).
- notes.md: §21 cost (0:40), Q&A "Is local cheaper?", §26 team (0:05); timing table renumbered 21→27 and kept at
  17:00 by trimming slide 6 (−5 s), 18 (−5), 19 (−5), 20 (−10), demo (−15), limitations (−5). Timing-table titles of
  slides 18 and 20 corrected to the current slide titles.
- Risks: break-even "never" is the JSON's literal value; the local $ is GPU time only on one unit per forward pass;
  rented price ≈ DeepSeek L1 holds only for the off-peak, cached DeepSeek bill.

## v4.7 update (2026-11-25, parent follow-up + user 06:50 citation rule)

Build: `make && make check && make pngs` clean ("clean: no errors, overfull boxes or missing fonts";
"citations: ok (28 sources numbered 1..28 in page order; footer entry only on the first-citation page (12 pages);
88 superscripts resolve; References lists all)"). main.pdf **69 pages**, 29 numbered main frames + standout.

New / changed frames
- p14, main slide 11 (new) "L4: the LLM writes facts, a points-to program decides": the ten fact forms of the
  frozen v3c schema (`juliet_full/llm/prompts/l4_system.txt`), the `leak.dl` rules in words (reach over the call
  graph, L9; Andersen-style inclusion points-to, L11 — both verified with pdftotext; freed; leak), "fixed on dev only,
  v1 → v3c, frozen by hash" (`juliet_full/STATUS.md:64`), weak point: DeepSeek L4 \res{df-deepseek_L4} .900 vs
  Qwen3.5-4B L4 .706, strict-parse share 67 % vs 100 % (`\res{x}{l4_parse_*}`, new macros from
  `llm/results/<model>/layer3/l3_eval_L4_r1.jsonl`; grounded facts 57.7 % / 99.8 % in notes only).
- p15, main slide 12 (new) "L4-D on one unit: sites → yes/no questions → facts → verdict": unit
  `CWE401_Memory_Leak__strdup_char_01` DeadFree bad (`juliet_full/data/build/layer3.jsonl`, fold 0, eval) with line
  numbers (generated `figures/l4d_example_code.tex`), sites alloc L13 / stmt L15 / release L20
  (`juliet_full/l4d/build/sites_layer3.jsonl`), kept questions with FT L4-D p_yes (generated
  `figures/l4d_example_questions.tex`, `juliet_full/l4d_ft/results/lora_l4d/layer3/eval_r1.jsonl`): heap(L13) >0.999 Yes,
  exec_any(L13) >0.999 Yes, exec_all(L20) <0.001 No, rel(L20,L13) >0.999 Yes; dropped (not needed) exec_all(L13),
  exec_any(L15), exec_all(L15), exec_any(L20); derivation ⇒ leak (correct); good twin guard `if(sym_82 == 5)`,
  exec_all(L20) >0.999 ⇒ no leak (correct); fold 0, τ = 0.818 (`juliet_full/l4d_ft/FROZEN` folds.0.tau); asked 4 of
  8 (bad), 4 of 8 (good). `write_l4d_example()` in `figures/make_figures.py` recomputes the verdicts with
  `juliet_full/l4d/derive.py` and asserts equality with `lora_l4d_opt/layer3/eval_r1_units.jsonl`.
- p53, backup (new) "Backup: how L4-D was designed (and frozen)": sites (parse_sites.py), questions = rule-body
  predicates, masking marker, rel pairs (questions.py:8), rules v1 by the parent before any L4-D data (README §3),
  gold-fact oracle dev \res{x}{l4d_oracle_dev} 1.000 / eval .991 (variant-12 goods only), dynamic training labels,
  frozen sha256 prefixes (`\res{x}{hash_l4d_*}` from FROZEN common).
- p69, backup (new, last frame) "References": every number with its short form, two columns.
- p13 main slide 13 (rules): "a Python twin agrees" → "We also re-implemented the rules in Python; it gives the same
  verdict as Soufflé on every unit." L4 tikz edge label "JSON" → "text" (the L4 prompt asks one fact per line;
  backup prompt slide likewise).
- p18 main slide 15 (pruning): demo line now "DeadFree bad 4 of 8, good 4 of 8; Debiased bad (no free) 2 of 5"
  (`\res{x}{ex_*}`).
- p23 slide 19 models table: tabcolsep 5pt, "runs code" (two-digit superscripts made it 1 pt too wide).

Discrepancies found (reported, not changed silently)
- "bad 2 of 5" in the demo recording is the *Debiased* bad unit (stage_final_v2.json "bad"); the DeadFree bad unit
  asks 4 of 8 (= "attacked"). The slide now names the layer.
- `28386a4f…` is the FT prompt template hash; the question templates hash is `316429b2…`. The backup lists both.
- Qwen L4 parse share: 70.3 % in STATUS.md is Debiased (layer1); on DeadFree it is 67 % (66.6 %).
- Fold-0 τ for FT L4-D is 0.818; folds 1 and 2 use 0.5.

Citation rule (user 2026-11-25 06:50): one global numbering in page order. A key gets its number at its first
citation; its footer line is printed only on that slide; later citations print only the superscript; slides without
new sources have no footer; backup follows the same rule; the last backup slide lists all numbers.
`main.tex` `\sref` keeps a global counter and a per-key number (`sref@num@<key>`); `tools/check_citations.py`
fails when a key has two numbers (or a number two keys), numbers are not 1..K in order of first citation, a key's
footer entry is missing / repeated / not on its first page, a footer entry has no superscript on its page, the
References frame does not list every number once, or a footer is taller than two lines. Negative tests (repeated
footer, missing footer, second number, empty References) each exit 1. Footer entries: 85 on 30 pages (v4.6) → 28 on
12 pages.

Slides that lost footer lines (page numbers of the v4.7 deck):
- p4 (slide 2) On DeadFree, cloud models are far ahead of local ones: lost 2 of 3 (qwen35card, zhu2026interndecision); keeps nie2025vulnllmr
- p8 (slide 5) Original Juliet CWE-401: synthetic, templated, gameable: lost 1 of 4 (clangsa); keeps sardjuliet13, black2018juliet13, mitrecwe401
- p9 (slide 6) Debiased: good units now look like bad units: lost 1 of 1 (germano2025biased); no footer now
- p12 (slide 9) L1–L3: ask for the verdict, with more or less help: lost 4 of 5 (clangsa, qwen35card, nie2025vulnllmr, zhu2026interndecision); keeps zhang2026anyjev
- p16 (slide 13) Three rules turn the answers into a verdict: lost 1 of 1 (jordan2016souffle); no footer now
- p20 (slide 17) Fine-tuning: one recipe, different labels per strategy: lost 1 of 4 (qwen35card); keeps hu2022lora, zhao2026cyberjev, url-gcov
- p22 (slide 18) DeadFree removes the label shortcuts; one cue is left in G2B goods: lost 1 of 1 (clangsa); no footer now
- p23 (slide 19) Two cloud services, three local models, one fine-tuned model: lost 5 of 9 (qwen35card, zhu2026interndecision, nie2025vulnllmr, hu2022lora, clangsa); keeps inferpulse, codeqldocs, serebryany2012asan, lsan
- p24 (slide 20) Facts lift every local decision model; the 4B generator cannot write them: lost 2 of 2 (qwen35card, hu2022lora); no footer now
- p25 (slide 21) Same Qwen3.5-4B: unit-label FT < untuned generator < fact-label FT: lost 3 of 3 (qwen35card, hu2022lora, efron1979); no footer now
- p28 (slide 24) Not yet near-cloud: L4-D closes 66 % of the gap untuned, 89 % fine-tuned: lost 2 of 2 (efron1979, clangsa); no footer now
- p32 (slide 27) Take-aways: the strategy does most of the work: lost 1 of 1 (sardjuliet13); no footer now
- p33 (slide 28) Limitations: lost 1 of 1 (clangsa); no footer now
- p37 (backup) Backup: task and data: lost 2 of 2 (sardjuliet13, mitrecwe401); no footer now
- p38 (backup) Backup: Original vs Debiased, all detectors: lost 4 of 6 (clangsa, inferpulse, codeqldocs, lsan); keeps cppcheck, fu2022linevul
- p39 (backup) Backup: on Debiased, the unit-label LoRA passed the near-cloud test: lost 3 of 3 (clangsa, zhu2026interndecision, qwen35card); no footer now
- p40 (backup) Backup: Placebo control: the guard alone does not hurt: lost 3 of 3 (qwen35card, zhu2026interndecision, clangsa); no footer now
- p41 (backup) Backup: paired tests on Debiased (2,656 units): lost 3 of 5 (zhu2026interndecision, qwen35card, codeqldocs); keeps mcnemar1947, holm1979
- p45 (backup) Backup: DeadFree by flow category: lost 1 of 1 (sardjuliet13); no footer now
- p49 (backup) Backup: Intern-Decision L4-D and its threshold: lost 1 of 1 (zhu2026interndecision); no footer now
- p51 (backup) Backup: VulnLLM-R-7B, a vulnerability-reasoning model: lost 1 of 1 (nie2025vulnllmr); no footer now
- p52 (backup) Backup: prompts and the five L4-D question templates: lost 2 of 2 (clangsa, jordan2016souffle); no footer now
- p54 (backup) Backup: L4-D rules v1 (Soufflé, complete): lost 1 of 1 (url-treesitter); no footer now
- p56 (backup) Backup: method matrix with versions: lost 6 of 7 (cppcheck, clangsa, codeqldocs, inferpulse, nie2025vulnllmr, lsan); keeps nethercote2007valgrind
- p60 (backup) Backup: are the labels still right? Compile and run every unit: lost 2 of 2 (serebryany2012asan, lsan); no footer now
- p61 (backup) Backup: dynamic analysis is a reference line, not a competitor: lost 3 of 3 (serebryany2012asan, lsan, url-gcov); no footer now

notes.md: header now 17:45 (≤ 18:00); §11/§12 new (0:35 each), §10 0:50→0:40, §13 rules 0:40→0:30, §15 pruning
0:40→0:35; sections ≥ 11 renumbered +2, slide references in the cut list fixed; Q&A "What facts does L4 extract?",
"How were the questions and rules chosen?", "What is τ?". README.md: citation rule and `make check` description.

## v4.8 update (2026-11-25, user: which facts and why)

Build: `make && make check && make pngs` clean ("clean: no errors, overfull boxes or missing fonts"; "citations: ok
(28 sources numbered 1..28 in page order; footer entry only on the first-citation page (12 pages); 88 superscripts
resolve; References lists all)"). main.pdf **70 pages**, 30 numbered main frames + standout (footer n/30).

- New main slide 12 (p15) "Which facts? L4 builds them bottom-up, L4-D top-down": 7 pt table, rows Facts / Chosen /
  Rules / Fixed / Why, columns L4 (generative LLM) | L4-D (decision model); bottom line "L4: many small facts, smart
  rules. L4-D: few semantic facts, simple rules." No new citation (Soufflé/tree-sitter already numbered), so no footer.
  Sources (`% src:` above the frame): `juliet_full/llm/l4/SCHEMA.md` (v1/v2 history: facts without lines,
  realloc_fail judged by the model; v2 failures = identical facts for leaking/fixed realloc and one hallucinated
  free), `juliet_full/llm/l4/FREEZE_PROPOSAL.md` + `juliet_full/STATUS.md:64` (v3c frozen by hash),
  `juliet_full/llm/prompts/task.txt` (leak definition phrases quoted on the slide: "heap memory", "on some paths",
  "released", "on every path", "a reallocation fails"), `juliet_full/l4d/README.md` §3 (rules v1 before data),
  `juliet_full/l4d/parse_sites.py` (ALLOCA in ALLOC_FUNCS), oracle \res{x}{l4d_oracle_dev} 1.000 /
  \res{df-x}{attr_layer3_all} .991. Lectures verified with pdftotext: L10 "Allocation-site", L11 New/Assign + "Andersen-style",
  L12 "Pointer Analysis with Method Calls" (arguments → parameters, m_ret → call result) ⇒ "(new, copy, parameter,
  return; L11–12)".
- Slide 10 (p13): the five-row question table was replaced by one line naming the five predicates plus one example
  question (exec_all, template wording from `juliet_full/l4d/templates.py`, marker `__TARGET__();`).
- Slide 11 (p14): "Fixed on dev only: schema and rules v1 → v3c, frozen by hash" removed (now on slide 12); weak-point
  line in plain words: "one wrong variable name, one missing pointer copy or one missed dead line flips the verdict.
  DeepSeek gets this right (.900 on DeadFree); Qwen3.5-4B does not (.706, and only 67 % of its outputs are valid
  facts)" (same macros).
- main.tex: `\usepackage{array}` (for `>{\raggedright\arraybackslash}` columns).
- notes.md: timing 17:45 → 17:50: new §12 (0:30); §10 0:40 → 0:25, §11 0:35 → 0:30, §14 rules 0:30 → 0:25;
  sections ≥ 12 renumbered +1; cut list and in-text slide references fixed; §10 and §11 text updated.

## v4.9 update (2026-11-25, review round 1: `review/round1_decisions.md`)

Build: `make && make check && make pngs` clean ("clean: no errors, overfull boxes or missing fonts"; "citations: ok
(28 sources numbered 1..28 in page order; footer entry only on the first-citation page (12 pages); 88 superscripts
resolve; References lists all)"). main.pdf **72 pages**, 30 numbered main frames + standout; Privacy and Team frames
kept. Notes: **2,082 SAY words in 17:55 → 116 wpm** (`tools/count_say.py`, no slide above ~2 words/s). Only
ACCEPT / PARTIAL rows were implemented; s7 and s22 (REJECT) were not.

Page map (main): 1/30 p3 · 2 p4 · 3 p5 · 4 p6 · 5 p8 · 6 p9 · 7 p10 · 8 p11 · 9 p12 · 10 p13 · 11 p14 · 12 p15 ·
13 rules p16 · 14 worked example p17 · 15 course ideas p18 · 16 pruning p19 · 17 fine-tuning p20 · 18 shortcuts p22 ·
19 models p23 · 20 facts lift p24 · 21 key slide p25 · 22 Pareto p26 · 23 cost p27 · 24 gap p28 · 25 remaining gap
p29 · 26 demo p30 · 27 privacy p32 · 28 take-aways p33 · 29 limitations p34 · 30 team p35 · standout p36. Backups
p37–71, References p72.

| Row | Decision | Done / how |
|-----|----------|------------|
| 1 | ACCEPT notes SAY / IF ASKED | notes.md rewritten: every section has **SAY:** (≤ ~2 words/s of its budget) and **IF ASKED:**; total 2,082 SAY words, timing 17:55 (≤ 18:00). New `tools/count_say.py` (per-slide words, w/s, total, implied wpm; warns above 2 w/s + 5 % or total > 18:00, exit 0); Makefile `check` runs it with `-` (warning only). The cap of 2 w/s × 1,075 s = 2,150 words bounds the total, so 2,082 is at the low end of the 2,100–2,300 target. |
| 2 | ACCEPT reword main line | Gap slide (24) title "Not yet near-cloud: untuned Qwen closes 2/3 of the gap, FT L4-D 89 %", new grey row "Qwen gen. L3 (untuned)" −0.103, 69 % via `\res{df-qwen_L3}{gap1}` / `\res{df-x}{pd_qwen_L3__deepseek_L1}` (no new results); take-aways retitled "program-analysis guidance does most of the work" (gen. L3 69 %, read-out L4-D 66 %, yes/no facts .351 → .752, FT on facts .826 / +.067 over gen. L3 / 89 % / 1.9×); closing "Program-analysis guidance does most of the work; fine-tune on facts, not on verdicts."; notes main line and Q&A reworded. "Not yet near-cloud" and "Clang SA dominates" kept. |
| 3 | ACCEPT slide 4 defs | Boxes "accurate · network round-trip / code leaves the machine" vs "fast · private · weak"; lines "Near-cloud (fixed before L4-D ran): DeadFree macro-F1 ≥ DeepSeek L1 − 0.02" and "Gap = untuned Qwen L1 (0.533) → DeepSeek L1 (0.863)" (`% src: PLAN.md:224-226`). |
| 4 | PARTIAL 11/12 halved | Both slides kept; about half the words; body ≥ 9 pt (measured with `pdftotext -bbox`); no version tags. Detail moved to backups: new "L4 fact forms and how the rule set was fixed" (p58, includes v1 → v3c) and new "why these five L4-D facts (top-down)" (p55); "how L4-D was designed" (p54). Weak-point line on 11 and orange bottom line on 12 kept. |
| 5 | ACCEPT rules before example | Rules slide is now 13 (p16), worked example 14 (p17); example footnotes "Answers from our fine-tuned 4B model (slide 17, fold 0)", "4 further questions skipped: no rule reads them (slide 16)" via `\ref`; Python re-implementation sentence and third bullet moved to backup "why these five L4-D facts" and notes IF ASKED. Rules listing enlarged to footnotesize. |
| 6 | ACCEPT attribution → results | Moved after the gap slide (25, p29), title "Where is the remaining gap? Fixing exec_all alone gives 0.957", figure 3.9 × 2.45 in with 10 pt ticks ("FT L4-D facts", "+ heap", …, "all true (oracle)"), duplicate bullet dropped. |
| 7 | ACCEPT read-out defined on 9/30 | 9/30 decision column: "Qwen read-out = untuned Qwen3.5-4B read this way (LoRA start)"; models slide (19) 0:20. |
| 8 | ACCEPT 1/2/8 labels | 1/30 bar label "ours (fine-tuned 4B, local)" (methods.json `deadfree.intro_time_labels`), budget tabular dropped; 2/30 caption "Macro-F1 = mean F1 of leak and no leak (always leak = 0.33). Dots = prompting strategies"; 8/30 Speed bullet dropped, 0:20. |
| 9 | ACCEPT fonts | 3/30 full-width figure (fonts 9.5–10) and bullets repeating the bars removed; attribution figure enlarged; worked-example listing 8.6 pt (quarter indentation in `write_l4d_example` so no line wraps); 2/30 figure enlarged (0.66 width). |
| 10 | ACCEPT 0.373 | Limitations: "(with the frozen dev τ = 0.18 it scores 0.373)" via `\res{df-intern_l4d_devtau}{macro}`. |
| 11 | ACCEPT internal wording | Main slides and notes: "decided after the eval run; same trained models, same τ, identical verdicts", "unit-label LoRA" / "FT L1 (unit labels)", "dataset", "we"; limitation "Post-hoc pruning: decided after the full run; verdicts identical". grep for user-approved / old LoRA / per layer / parent / contract / v3c on main slides: none. |
| 12 | ACCEPT drop cue table on 5/30 | Table dropped, bottom line kept; 5/30 0:30. |
| s2 | ACCEPT | 2/30 says "prompting strategies". |
| s7 | REJECT on slide | Slide unchanged; notes SAY "other good units get a dead free too". |
| s10 | ACCEPT (notes) | Slide 10 SAY explains a / f / r / s aloud. |
| s16 | ACCEPT | "Debiased bad 2 of 5" dropped; slide and notes both "DeadFree bad 4 of 8, good 4 of 8". |
| s18 | ACCEPT | "classifier head initialised from the Yes/No token embeddings" (slide 17 and notes). |
| s19 | ACCEPT | "All model comparisons are on DeadFree." |
| s20 | ACCEPT | Retitled "Models: 2 cloud, 3 local baselines, ours". |
| s21 | ACCEPT | Title "… the 4B generator writes them poorly"; notes SAY "Orange means facts". |
| s22 | REJECT | Not done; the notes SAY that the dotted line in the L4-D group is gen. L4. |
| s23 | ACCEPT if cheap | Done: Jev / DeepSeek label offsets in `plot_df_pareto` (below the 0.95 front line), checked at 200 dpi. |
| s26 | ACCEPT | Demo title "Live: one dead free fools grep and the unit-label LoRA, not L4-D"; rows "FT L1 (unit labels)", "FT L3 (unit labels)", "FT L4-D (opt.)"; notes IF ASKED: pre-launch `demo.py --replay recordings/stage_final_v2.json` paused in a second terminal, mp4 as last resort. |
| s27 | ACCEPT | Privacy SAY = header + orange line (plus one sentence on why code is sensitive). |
| b | ACCEPT backups | p54 design backup: "Rules written by us before any L4-D data existed" (no parent / contract); p40 Debiased LoRA backup: chart dropped, larger bullets; naming "FT L1" / "FT L4-D (opt.)" in methods.json labels (p39, p65); p65 "ms = this one unit, incl. process start"; p62 retitled "Archive (do not show): Debiased latency at concurrency 1 (v3 measurements)". |
| 7 (sync) | re-sync | Timing table, "if time runs short" list (cut 8 and 19 to one sentence, 11 weak-point line, 12 orange line, 15 two rows, 25 title, 23 one sentence, 27 orange line; never cut 14, 20, 21, 22, 24, 26) and all in-text slide numbers (slides use `\ref`; notes checked by grep). |

Also: 9/30 layout (columns `[t]`, shorter decision-column and τ footnote) so the two columns no longer touch the table
rule. Not done: nothing among ACCEPT/PARTIAL rows. Residual: SAY total 2,082 is just below the 2,100 floor because of
the per-slide 2 words/s cap; the speaker should do one timed read-through.

## v4.10 update (2026-11-25, review round 2: `review/round2_decisions.md`)

Last round before the talk. Rows 1–8 implemented as decided; s23 (Pareto label overlap) left as is. Build
`make && make check && make pngs` clean ("clean: no errors, overfull boxes or missing fonts"; "citations: ok (28
sources …)"); main.pdf still 72 pages, page map unchanged from v4.9.

SAY budget (`tools/count_say.py`, effective = every numeric token counts 3 words):

| | raw words | effective words | wpm (raw / effective) in 17:55 |
|---|---|---|---|
| v4.9 | 2,082 | 2,313 | 116 / 129 |
| v4.10 | 1,986 | 2,195 (≤ 2,250) | 111 / 123 |

| Row | Done / how |
|-----|------------|
| 6 | `tools/count_say.py`: per-slide raw words, raw w/s, effective words and effective w/s; totals raw and effective, plus effective wpm for the planned time. A token with a digit (.826, 0.957, 89 %, 1.9×, 472) counts `NUMBER_WORDS = 3`; a "%" or "×" right after a number belongs to it. Warns (exit 0) if a slide is above 2 raw words/s, if the effective total exceeds `MAX_EFFECTIVE_TOTAL = 2250`, or if the time exceeds 18:00. |
| 1 | notes SAY §26 183 → 117 words (original/good-twin walk-through replaced by "Bad and good twin: everyone is right."; last sentence dropped), §20 79 → 51 words (read-out .351 → .752, ours .826, Qwen writing facts .706 below its L3 .760; Intern pair and "Asking for facts …" dropped), §18 bag-of-words number dropped (still on the slide and in IF ASKED). Effective total 2,195 ≤ 2,250, so the cut-list slides (8, 19, 11, 12, 25) were not trimmed. Timing unchanged, 17:55. Top line of notes.md: "Before the talk: one stopwatch read-through of SAY blocks; if > 18:30 use the cut list." |
| 2 | Slide 4 (p6): "Near-cloud (fixed before our main runs): DeadFree macro-F1 ≥ DeepSeek's, direct prompt, − 0.02." and "Gap = untuned Qwen (0.533) → DeepSeek (0.863), both with the direct prompt." (block now footnotesize so each line fits). SAY §4: "… at most 0.02 below DeepSeek with a direct prompt — we call that prompt L1 later." |
| 3 | Notes §7 (erratum to round-1 s7): SAY "good units get dead frees too, so both labels contain the same number of frees" (the now redundant "Now both labels contain a free" was folded in); IF ASKED replaced by the schematic-pair explanation (always-true guards, flaw sites → dead frees, one extra dead free in both units, equal free counts per pair). Slide unchanged. |
| 4 | SAY §13: "A leak is a heap block whose allocation may run and that is not freed on every path." |
| 5 | Slide 3 (p5): "Templates reveal the label: two one-line rules beat Clang SA⁴, CodeQL and Infer (blue)." on one line; first-use citation kept; `% src:` 0.935 / 1.000 vs 0.822 / 0.785 / 0.770. |
| 7 | Backup p42: both rows "FT L1 (unit labels) vs DeepSeek L1 / Jev L1". |
| 8 | Slide 19 (p23): Qwen read-out row grey (NeutDraw), Kind "decision, untuned", Role "LoRA start (same weights as Qwen)"; tabcolsep 3 pt so the table fits; title unchanged. |

Changed pages: p5 (3/30), p6 (4/30), p23 (19/30), p42 (backup), plus notes.md and tools/count_say.py.
Highest effective w/s after v4.10: 24 gap 2.43, 4 question 2.37, 21 key slide 2.33, 2 cloud vs local 2.31, 10 L4/L4-D
2.28 (all ≤ 2.07 raw w/s). Residual: CodeQL and Infer are now named on slide 3 without a superscript; their first
citation stays on slide 19 (citation check passes). The stopwatch run is the presenter's.
