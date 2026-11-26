# Pre slides: CS224 course project (Beamer, metropolis, 16:9)

"Near-Cloud Quality on a Local Device? Program-Analysis-Guided Decision Models for C/C++ Memory-Leak Detection" (v4; v3 sources are in `archive_v3/`, v2 in `archive_v2/`). The talk is on Nov 26, 2026, and runs 17 min plus Q&A. The speaker script is in `notes.md`; build report in `REPORT_v4.md`.

## Build

```bash
cd presentation/pre
make            # = make figures + make pdf  -> main.pdf
make figures    # re-score every result file and re-render figures/*.pdf and the generated figures/*.tex
make pdf        # latexmk -xelatex into build/, copies build/main.pdf to main.pdf
make check      # errors / overfull boxes / missing fonts in build/main.log
                # + tools/check_citations.py: one global number per source in page order, its footer line only on
                #   the page of its first citation (never repeated), every superscript resolves, References frame
                #   lists all, footer at most two lines
                # + tools/count_say.py (warning only, never fails): SAY words per slide of notes.md, total and
                #   implied wpm, raw and effective (a spoken number counts 3 words); flags a slide above
                #   ~2 words/s of its time budget, an effective total above 2,250 words or a total above 18:00
make pngs       # page previews in build/pages/ (pdftoppm -r 50)
make clean
```

`tools/contact_sheet.py <first> <count> <out.png>` tiles the previews from `build/pages/`, two per row,
for layout review.

You need TeX Live 2026 in `~/.local/share/texlive/2026`, with `xelatex` and `latexmk` in `~/.local/bin`; the
Makefile puts that directory on `PATH`. The figures need Python 3 with matplotlib (tested with 3.12 /
matplotlib 3.6.3) and nothing else.

### Packages installed with `tlmgr install` (user tree only, nothing system-wide)
- `beamertheme-metropolis`
- `pgfopts` (dependency of metropolis)
- `fira` (Fira Sans / Fira Mono OTF)
- `pgfplots`
- `appendixnumberbeamer`

### Fonts
fontconfig does not see the TeX Live font tree, so metropolis would fall back from Fira Sans. To fix that,
`fontconfig/fonts.conf` adds `~/.local/share/texlive/2026/texmf-dist/fonts/opentype/public/fira` to the
system configuration, and the Makefile exports `FONTCONFIG_FILE`. This only affects the processes that
`make` starts. Fira Mono is loaded by file name in `main.tex`, because the family name resolves to the
oblique face. matplotlib registers the same Fira Sans files directly.

## Files

| Path | What |
|------|------|
| `main.tex` | preamble (theme, palette, listings/TikZ styles, `\res`, `\cmark`/`\xmark`) and the section list |
| `sections/1_intro.tex` | time budgets (DeadFree latency), cloud vs local quality on DeadFree, Original-Juliet hook, question |
| `sections/2_methods.tex` | Debiased, DeadFree + Placebo, split, L1–L3, L4/L4-D pipeline, L4 facts + leak.dl, which facts (L4 bottom-up vs L4-D top-down, v4.8), L4-D worked example, rules v1, course ideas (lecture-cited), pruning, oracle/attribution, fine-tuning |
| `sections/3_results.tex` | shortcut table, models, strategy × local model, before/after FT, Pareto, gap + criterion, live demo |
| `sections/4_discussion.tex` | take-aways, limitations, take-home |
| `sections/9_backup.tex` | backup frames (Debiased, Placebo, paired tests, attribution, oracle, folds, flow category, VulnLLM-R, prompts, rules, cost, labels, dynamic, demo, files) |
| `figures/make_figures.py` | figure + number pipeline (read-only on `juliet_full/` and `presentation/demo/`) |
| `figures/methods.json` | method registry: label, family, ranked, per-layer result-file globs, subset, repeats |
| `figures/latency_c1.csv` | concurrency-1 latency per method with its source (the Pareto x axis) |
| `figures/df_*.pdf`, `figures/df_*.tex` | generated v4 DeadFree figures/tables: `df_intro_time`, `df_intro_quality`, `df_strategies`, `df_before_after`, `df_pareto`, `df_attribution`, `df_strategies.tex`, `df_by_flow.tex` |
| `figures/*.pdf` | generated (v3, partly used in backup): `probes`, `prf1` (main, no L2/Valgrind), `prf1_full`, `pareto`, `robustness` (main), `robustness_full`, `lora`, `heatmap`, `mechanism` |
| `figures/numbers.tex` | generated `\res{<key>-<layer>}{p\|r\|f1\|macro\|spec\|ci\|n\|tp\|fp\|tn\|fn\|base\|d\|lost\|gained\|flips\|r_<mech>}` and `\res{x}{…}` extras; "pending" when no run |
| `figures/{original,demo,repeat,cost,latency}.tex` | generated tables (hook, demo dry run, repeat agreement, API ledger, latency) |
| `figures/provenance.tex` | generated backup frames: run file + sha256 prefix for every scored method × layer, then the pending list |
| `figures/results_summary.json` | generated, machine-readable scores (incl. paired deltas) |
| `fontconfig/fonts.conf` | local fontconfig (see Fonts) |
| `tools/contact_sheet.py` | page-preview tiler |
| `notes.md` | speaker script (17:50, must stay ≤ 18:00) and Q&A prep |
| `notes_zh.md` | Chinese version of `notes.md` (讲： = SAY, 被问到时： = IF ASKED; same sections, slide numbers and numbers; `tools/count_say.py --zh` in `make check` warns above 4.2 CJK chars/s per slide, a number counting 3 chars, and for any numeric token that differs from `notes.md`) |
| `.gitignore` | ignores `build/` |

The deck has 57 pages: title, 4 section dividers, 23 numbered frames, the standout and 28 backup pages (incl. the generated result-file list). See `REPORT_v4.md` for the frame list.

## Citations

Cite a source at its mention with `\sref{key}` or `\sref{key1,key2}` (keys = `report/final_en/references.bib` keys
or `url-*`; short forms in `sources.tex`). **One numbering for the whole deck (user, 2026-11-25 06:50):** a source
gets its number at its first citation (page order, backup included); its footer line is printed only on that slide.
A reference that already appeared on an earlier slide is never shown again in a later footer — later citations print
only the same superscript number, and a slide without new sources has no footer. The last backup slide "References"
lists every number (`\srefreferences`, two columns); keep it the last frame. Tables: superscript on the row/column name; figures: in the caption line. Use `†`/`*` only for
non-citation notes. Course lectures, DeepSeek and Jev are not cited (user, 2026-11-24). An unknown key stops the build.

## Wording and comparison rules (v4.5)

- "near-cloud" names only the pre-registered yes/no test: DeadFree macro-F1 ≥ DeepSeek L1 − 0.02 (point estimate).
  FT L4-D is "not yet near-cloud"; Clang SA (a static analyzer, not an LM) passes it.
- The positive claim is always quantitative: "closes X of the local–cloud gap" (gap = untuned Qwen L1 → DeepSeek
  L1) plus the speed-up vs DeepSeek L1. Do not use "close" alone as an adjective.
- Our fine-tuned model is compared vertically with the same Qwen3.5-4B weights (read-out = decision format, Qwen
  gen. = generative format) to show strategy and fine-tuning gains. Intern-Decision is a horizontal baseline only
  (model table, slide 18 decision panel, Pareto, backup), never used to explain our gains.

- Fact sets (v4.9): the "Which facts?" slide (main 12) says in one table how the L4 facts (bottom-up, pointer-analysis
  inputs) and the L4-D facts (top-down from the leak definition) were chosen; slide 10 names the five L4-D predicates
  with one example question; slide 11 gives the L4 forms in three groups plus the weak point. The detail (version
  history v1 → v3c, "Fixed on dev" lessons, Python re-implementation, oracle check) lives only in the backups
  "L4 fact forms and how the rule set was fixed", "how L4-D was designed" and "why these five L4-D facts". No version
  tags on main slides. Keep them consistent when one changes.
- Wording (v4.9, review round 1): main line = "program-analysis guidance (Clang SA hints or fact questions) does most
  of the work; fine-tuning on facts beats every untuned form". Never write "user-approved", "old LoRA", "per layer",
  "parent", "contract" on slides; say "decided after the eval run", "unit-label LoRA" / "FT L1", "dataset", "we".
- Notes: every slide section in notes.md has **SAY:** (spoken, ≤ about 2 words per second of its budget) and
  **IF ASKED:**; `tools/count_say.py` parses headers `## <n>. <title> (<m:ss>)`.
- A frame body must not start with a brace group: beamer reads `{...}` right after the frame title as the subtitle,
  which metropolis does not print (the content silently disappears). Start with `\vspace*{0pt}` or a command.

## How the numbers are made

- **v4 DeadFree numbers** (main slides): quality from `juliet_full/analysis/deadfree/deadfree_quality.json`
  (macro-F1, CI, P/R, Δ and gap closed vs DeepSeek L1/L4), latency from
  `juliet_full/analysis/deadfree/latency_deadfree.csv` (first row per `quality_key`; "pending" rows stay grey).
  Both paths are in `figures/methods.json` → `deadfree`; macros `\res{df-<key>}{macro|ci|p|r|d1|gap1|lat|…}` and
  `\res{df-x}{…}` (pruning counts, attribution, folds, probes). Missing values print *pending* and fill in on `make`.
- `make_figures.py` reads `figures/methods.json`. Each method has `runs: {layer: [globs]}` relative to
  `juliet_full/`; layers are `layer1`, `layer3` (dynamic: dir `stress`), `placebo`, `original`.
  Files whose names start with `dev_`, `rep_`, `det50_`, `lat300`, `latency`, `unmerged_`, … are excluded
  (`exclude_prefixes`). A file qualifies if it covers ≥ 99.5 % of the eval set (a run still being written stays pending) (or of the method's `subset`);
  the earliest glob wins, then the newest file.
- Picks follow `juliet_full/static/results/scores/SUMMARY.md`: Clang SA `full_v2`, CodeQL `full_batch50_merged`,
  Infer `full_per_file_merged`. LoRA = `decision_ft/results/decision_ft/<layer>/L{1,3}_cv_v1.jsonl` (merged
  adapters, three held-out folds combined). Read-out ablation = `decision_ft/results/qwen_readout_zeroshot/`
  (`pred_at_dev_threshold`).
- Scoring imports `juliet_full/analysis/score.py` (`--set eval` semantics): eval set 2,656 units, missing or
  invalid predictions count as wrong, family-bootstrap 95 % CI with 2,000 resamples.
- DeepSeek layer ③ / placebo / original use the nested25 subset (`data/build/subsets.json`, 664 eval units);
  every layer-③ and placebo delta is PAIRED: layer 1 is re-scored on exactly the units of the other layer.
- Latency (Pareto x) comes only from `figures/latency_c1.csv` (concurrency-1 numbers from the lane reports and
  STATUS), never from `latency_s` in bulk files.
- A method × layer without a qualifying file is drawn grey "pending" and prints "pending" in the text; it never
  gets a number. Figures carry no PRELIMINARY stamp any more.

### Refreshing when the late results land (parent)

```bash
cd presentation/pre && make && make check && make pngs
```

- `make` re-scores everything (≈ 10 s), so new Qwen3.5-4B / Intern-Decision files in
  `llm/results/qwen3_5_4b/<layer>/` and `gpu/results/intern_decision/<layer>/` (names `l3_*`, `pl_*`, `orig_*`,
  any name not starting with an excluded prefix) are picked up without edits.
- Then read slides 11–15: numbers update through `\res`, but sentences such as "False alarms: Qwen, Intern-D"
  name methods, so check that the wording still matches the figure.
- If a lane writes to a new path, edit only that method's `runs` globs in `figures/methods.json`.

## Pending

See `REPORT_v4.md` → "Pending placeholders".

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

## v4.11 update (2026-11-25, user request)

- Slide 4 (p6): the "Near-cloud …" and "Gap = …" lines were removed (user). The slide keeps the boxes, the three
  questions and the task line.
- Both definitions now live only on the gap slide (24/30, p28): its header line already defines the gap; the first
  bullet now states the test ("Near-cloud test (fixed before our main runs): Δ ≥ −0.02 vs DeepSeek L1 …").
- Notes (`notes.md`, `notes_zh.md`): §4 SAY no longer defines the test/gap (0:30 → 0:20); §24 SAY now states the test
  and the gap (0:30 → 0:40); total stays 17:55; "defined on slide 4" → "slide 24".
