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

- Fact sets (v4.8): the "Which facts?" slide (main 12) is the one place that explains how the L4 facts (bottom-up,
  pointer-analysis inputs, revised v1 → v3c on dev) and the L4-D facts (top-down from the prompts' leak definition,
  one fact per rule-body predicate) were chosen. Slide 10 only names the five L4-D predicates with one example
  question; slide 11 gives the L4 forms and rules. Keep them consistent when one changes.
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
