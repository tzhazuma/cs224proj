# Speaker notes (v4.9): "Near-Cloud Quality on a Local Device?"

Subtitle: Program-Analysis-Guided Decision Models for C/C++ Memory-Leak Detection.
Talk: 17:55 for slides and live demo (must stay ≤ 18:00), then Q&A (course slot 15–20 min). Structure: Introduction →
Methods → Results (ends with the live demo) → Discussion. Section divider pages take no time.

**How to use these notes (v4.9, review round 1).** Every slide has two parts. **SAY:** is what you speak, at most
about 2 words per second of the slide's time budget (≈ 120 wpm for the whole talk). **IF ASKED:** is everything
else (CIs, sources, side results); do not read it aloud unless someone asks. `make check` runs
`tools/count_say.py`, which prints the SAY words per slide, the total and the implied wpm, and warns when a slide is
over budget. Do one timed read-through of the SAY blocks before the talk.

All numbers on the slides come from `figures/numbers.tex`, written by `make figures` from the result files
(DeadFree quality: `juliet_full/analysis/deadfree/deadfree_quality.json`; DeadFree latency:
`juliet_full/analysis/deadfree/latency_deadfree.csv`, primary rows). **Read numbers off the slide, not off these
notes**; the values below are the build of 2026-11-25. Sources are numbered superscripts at their first mention, one
numbering for the whole deck; the last backup slide "References" lists all; course lectures, DeepSeek and Jev are
named without a citation. From the dataset slides on, every model comparison is on **DeadFree** (eval set, 2,656
units, 39 flow variants never used for prompts, τ or checkpoints).

Main line in one sentence: **program-analysis guidance does most of the work — untuned Qwen3.5-4B already closes
about two thirds of the local–cloud gap on DeadFree, with Clang SA hints (gen. L3, 69 %) or with fact questions and
Datalog (read-out L4-D, 66 %); for a yes/no model the facts are what make it work (read-out L1 .351 → L4-D .752).
Fine-tuning on those facts is the only form that beats every untuned one (.826, +.067 over gen. L3, 89 % of the gap,
1.9× faster than DeepSeek L1); fine-tuning on unit labels does not help — and it is not yet near-cloud by our own
pre-registered test. Clang SA dominates every local LM.**

Wording rule: "near-cloud" names only the pre-registered yes/no test (macro-F1 ≥ DeepSeek L1 − 0.02 on DeadFree,
defined on slide 4). The positive claim is always quantitative: "closes X of the local–cloud gap" (gap = untuned Qwen
L1 → DeepSeek L1) plus the speed-up vs DeepSeek L1. Never say "close" as an adjective. Say "unit-label LoRA" / "FT
L1", never "old LoRA".

| # | Section | Slide (assertion title) | Time | Running |
|---|---------|-------------------------|------|---------|
| 0 | — | Title | 0:15 | 0:15 |
| 1 | Intro | Leak checks must fit a developer's time budget | 0:45 | 1:00 |
| 2 | Intro | On DeadFree, cloud models are far ahead of local ones | 0:45 | 1:45 |
| 3 | Intro | Original Juliet can be gamed: a one-line rule beats Clang SA | 0:35 | 2:20 |
| 4 | Intro | Question: near-cloud quality on a local device? | 0:30 | 2:50 |
| 5 | Methods | Original Juliet CWE-401: synthetic, templated, gameable | 0:30 | 3:20 |
| 6 | Methods | Debiased: good units now look like bad units | 0:30 | 3:50 |
| 7 | Methods | DeadFree adds a free that never runs | 0:45 | 4:35 |
| 8 | Methods | We test on unseen flow variants | 0:20 | 4:55 |
| 9 | Methods | L1–L3: ask for the verdict, with more or less help | 0:30 | 5:25 |
| 10 | Methods | L4 and L4-D: the model supplies facts, Datalog decides | 0:25 | 5:50 |
| 11 | Methods | L4: the LLM writes facts, a points-to program decides | 0:30 | 6:20 |
| 12 | Methods | Which facts? L4 builds them bottom-up, L4-D top-down | 0:30 | 6:50 |
| 13 | Methods | Three rules turn the answers into a verdict | 0:25 | 7:15 |
| 14 | Methods | L4-D on one unit: sites → yes/no questions → facts → verdict | 0:35 | 7:50 |
| 15 | Methods | The design follows the course's program-analysis ideas | 0:45 | 8:35 |
| 16 | Methods | Asking only what the rules read halves the questions | 0:35 | 9:10 |
| 17 | Methods | Fine-tuning: one recipe, different labels per strategy | 0:40 | 9:50 |
| 18 | Results | DeadFree removes the label shortcuts; one cue is left in G2B goods | 0:35 | 10:25 |
| 19 | Results | Models: 2 cloud, 3 local baselines, ours | 0:20 | 10:45 |
| 20 | Results | Facts lift every local decision model; the 4B generator writes them poorly | 0:40 | 11:25 |
| 21 | Results | **Same Qwen3.5-4B: unit-label FT < untuned generator < fact-label FT** (key slide) | 0:55 | 12:20 |
| 22 | Results | Clang SA dominates every local LM; FT L4-D is the most accurate of them (Pareto) | 0:40 | 13:00 |
| 23 | Results | Cost: rented GPU ≈ DeepSeek L1; owned GPU pays only electricity | 0:40 | 13:40 |
| 24 | Results | Not yet near-cloud: untuned Qwen closes 2/3 of the gap, FT L4-D 89 % | 0:30 | 14:10 |
| 25 | Results | Where is the remaining gap? Fixing exec_all alone gives 0.957 | 0:40 | 14:50 |
| 26 | Results | Live: one dead free fools grep and the unit-label LoRA, not L4-D | 1:30 | 16:20 |
| 27 | Discussion | Privacy: a local model sends no code; a cloud model sends every unit | 0:30 | 16:50 |
| 28 | Discussion | Take-aways: program-analysis guidance does most of the work | 0:30 | 17:20 |
| 29 | Discussion | Limitations | 0:20 | 17:40 |
| 30 | Discussion | Team and division of labor | 0:05 | 17:45 |
| 31 | Discussion | Near-cloud quality on a local device? (+ Questions) | 0:10 | 17:55 |

If time runs short: cut slides 8 and 19 to one sentence each, slide 11 (L4 facts) to its weak-point line, slide 12
(which facts) to its orange bottom line, slide 15 to its first two rows, and slide 25 (where is the gap) to its title.
Slide 23 (cost) can shrink to "cost is not where local wins"; slide 27 (privacy) to its orange line. Never cut slides
14, 20, 21, 22, 24 or the demo (26). If the demo fails, show the backup slide "demo, all detectors on the stage unit".

## 0. Title (0:15)
**SAY:** "We ask whether a model on one consumer GPU can reach cloud quality for C and C++ memory-leak detection.
Cloud means DeepSeek and Jev; local means one RTX 3090."

**IF ASKED:**
- DeepSeek V4.1 Flash is a generative LLM API; Jev (TypeSafe) is a decision-model API. Local = anything not in the
  cloud; here one RTX 3090 with 24 GB (CPU-only tools run on the dell CPU).

## 1. Leak checks must fit a developer's time budget (0:45)
**SAY:** "A leak check has to fit the developer's time budget: under a tenth of a second in the editor, under one
second at pre-commit, under ten seconds in CI. The bars show the median latency per unit, one request at a time. The
cloud models need about 900 milliseconds, mostly the network round-trip. The local models skip that: Intern needs 135
milliseconds, our fine-tuned 4B model 472. Every local row fits the pre-commit budget, the cloud rows only just. So
local is fast."

**IF ASKED:**
- Bars: median latency per DeadFree unit at concurrency 1, same client: DeepSeek L1 895 ms, Jev L1 912 ms, Qwen L1
  347 ms, Intern L1 135 ms, ours (FT L4-D, opt.) 472 ms. No model-based method fits the IDE budget.
- "Ours" is the fine-tuned L4-D model introduced on slides 10–17; the strategy names come in Methods.

## 2. On DeadFree, cloud models are far ahead of local ones (0:45)
**SAY:** "But local is weak. This is our hard test set, DeadFree, which I explain in two minutes. Each dot is one
prompting strategy, and the x-axis is macro-F1, the mean F1 of the two classes. The cloud models score between .86 and
.95. The best untuned local model, Qwen3.5-4B, reaches .76 at best, Intern-Decision .66, and VulnLLM-R, a published
seven-billion vulnerability model, only .47. Always answering leak gives .33. So locally we are fast, but clearly much
worse."

**IF ASKED:**
- Cloud: DeepSeek .863–.900, Jev .942–.949. Local untuned: Qwen3.5-4B .533–.760 (L1–L4), Intern-Decision-4B
  .500–.664 (L1–L3), VulnLLM-R-7B .471 (its authors' prompt).
- Macro-F1 = mean of the F1 for "leak" and for "no leak"; it does not have a positive class.

## 3. Original Juliet can be gamed: a one-line rule beats Clang SA (0:35)
**SAY:** "Why a new test set? On the original Juliet leak units, two one-line rules win. The rule 'no free means leak'
scores .935, and the rule 'has static void means good' scores a perfect 1.0. Clang SA, a real path-sensitive analyzer,
gets only .822. The template gives the label away, so a learned model can simply learn the template instead of the leak itself."

**IF ASKED:**
- In Juliet the good functions are `static void` helpers; the label is in the template. Infer .770 and CodeQL .785
  are the other blue bars. Template and dataset shortcuts were reported before (Germano et al.; Risse & Böhme).

## 4. Question: near-cloud quality on a local device? (0:30)
**SAY:** "So our questions are: which strategy helps a local model most, does fine-tuning help, and how close do we
get, at what speed? We fixed the test before we ran L4-D: near-cloud means at most 0.02 below DeepSeek L1. And the gap
we measure runs from untuned Qwen L1, .533, to DeepSeek L1, .863."

**IF ASKED:**
- The test was pre-registered on 2026-11-23 before L4-D ran; it is on the point estimate. Reference = DeepSeek L1.
- Boxes: cloud = accurate, but a network round-trip and the code leaves the machine; local = fast and private, but
  weak. Cost is not in the boxes on purpose: slide 23 shows local is not cheaper per unit at rental prices.

## 5. Original Juliet CWE-401: synthetic, templated, gameable (0:30)
**SAY:** "Juliet 1.3 has 1,658 leak cases; each one gives one bad and one good unit. The bad unit leaks. The good
units are static helper functions that either use stack memory or free the heap block. Those are exactly the two cues
from slide 3. Debiased removes the structure cue, and DeadFree removes the free cue."

**IF ASKED:**
- NIST SARD Juliet C/C++ 1.3: 42 families (allocation call × data type) × 48 flow variants, 3,316 units.
- goodG2B uses the stack (ALLOCA, no heap); goodB2G frees. The cue numbers are on slide 3; do not repeat them.

## 6. Debiased: good units now look like bad units (0:30)
**SAY:** "Debiased puts each unit into one entry function and removes the wrappers and the static keyword. A good unit
is now either good-to-bad, with no heap at all, or bad-to-good, with malloc and a free. Bad units do not change. So
shape and length no longer reveal the label, and the static-void rule stops working."

**IF ASKED:**
- G2B and B2G goods are about 50/50 per flow category (backup "task and data").

## 7. DeadFree adds a free that never runs (0:45)
**SAY:** "DeadFree adds a free that never runs, under a constant guard that is always false, to bad and good units.
The slide shows the bad one; other good units get a dead free too. The good unit's real free moves under an
always-true guard. The labels do not change. Now both labels contain a free, and only path feasibility decides: does
the free actually run? Placebo is our control: the same guard, with a print instead of a free, so only the branch
changes."

**IF ASKED:**
- The example is the real strdup_char_01 good unit, which has no dead free of its own; G2B goods get one.
- If a model drops on DeadFree but not on Placebo, the dead free, not the extra branch, fooled it (backup "Placebo").
- All 3,316 units per dataset compile with gcc and clang; labels were re-checked by running them (backup).

## 8. We test on unseen flow variants (0:20)
**SAY:** "We split by flow variant, not by unit: nine dev variants fix prompts, thresholds and checkpoints, and
thirty-nine unseen eval variants form three folds. Fine-tuned models train on two folds and predict the held-out
third."

**IF ASKED:**
- Macro-F1 = mean of the F1 for "leak" and for "no leak" (always "leak" scores .33). 95 % CIs: bootstrap over the
  42 families, 2,000 resamples; units of one family are near-copies, so resampling units would be too narrow.

## 9. L1–L3: ask for the verdict, with more or less help (0:30)
**SAY:** "L1 asks directly, L2 adds worked examples, and L3 adds Clang SA's warnings as evidence. A generative model
writes its answer as text. A decision model only answers yes or no: leak if P of yes is above a threshold tau. Qwen
read-out is untuned Qwen read this way; it is where our LoRA starts."

**IF ASKED:**
- Generative output e.g. `{"label": "vulnerable", "confidence": 0.99}`, parsed. Decision model: one forward pass, P(Yes)
  vs P(No) at the answer position. τ chosen on dev for our models; 0.5 for Jev and Intern-Decision.
- Same prompt text for every model (VulnLLM-R: its authors' prompt); temperature 0, thinking off; prompts frozen on dev.

## 10. L4 and L4-D: the model supplies facts, Datalog decides (0:25)
**SAY:** "In L4 and L4-D the model supplies facts and Datalog decides. L4's LLM writes facts as text. In L4-D a parser
finds sites: a for allocation, f for free, r for realloc, s for any statement; the model answers five kinds of yes/no
question about them."

**IF ASKED:**
- Example question: exec_all(s) hides line s behind `__TARGET__();` and asks whether it executes on every run.
- Engine: Soufflé. Related LLM + analysis work: NESA, LLMDFA (footnote).

## 11. L4: the LLM writes facts, a points-to program decides (0:30)
**SAY:** "In L4 the LLM writes ten kinds of small facts for the whole unit: allocations, frees, pointer copies, calls
and dead lines. Soufflé then runs a points-to analysis over them and decides. The weak point: one wrong variable name,
one missing pointer copy or one missed dead line flips the verdict. DeepSeek manages this, .900; Qwen does not, .706."

**IF ASKED:**
- The ten forms: alloc, realloc, free, assign, pass, retval, ret, call, global, dead, each with function and line
  (backup "L4 fact forms and how the rule set was fixed"). Rules: call graph from main skipping dead lines (L9),
  Andersen-style points-to (L11); a leak is a block never freed by a live free, or a realloc losing the old block.
- Qwen3.5-4B: only 67 % of its outputs are valid facts, and 57.7 % of its facts point to a line that really holds them.
  That is why L4-D asks yes/no questions instead.
- The rule set was fixed on dev only: a fact must cite its line (this removed an invented free), and realloc became its
  own fact; then frozen by hash before eval (backup).

## 12. Which facts? L4 builds them bottom-up, L4-D top-down (0:30)
**SAY:** "Which facts? L4 is bottom-up: it asks for the inputs a pointer analysis needs. L4-D is top-down: we split
the leak definition itself into parts. Heap memory becomes heap, allocated on some path exec_any, released rel, on
every path exec_all. In short, L4: many small facts, smart rules. L4-D: few semantic facts, simple rules."

**IF ASKED:**
- "A reallocation fails" → realloc_safe. The parser only lists where to ask (allocation sites, L10). One L4-D fact
  replaces several L4 facts: rel ≈ assign + pass + ret + points-to; exec_* ≈ call + dead + branches.
- A yes/no model cannot write names or lines, so it gets few, high-level questions.
- With true facts the rules score 1.000 on dev and .991 on eval, so the five facts are enough; we did not tune them
  (backup "how L4-D was designed", "why these five L4-D facts").

## 13. Three rules turn the answers into a verdict (0:25)
**SAY:** "Three rules turn the answers into a verdict. A block is freed only if a matching release runs on every path.
A leak is a heap block that may be allocated and executed, and is not must-freed. The realloc rule is the same idea for a failing
realloc."

**IF ASKED:**
- `freed(a) :- rel(f,a), exec_all(f).`  `leak(a) :- heap(a), exec_any(a), !freed(a).`
  `leak(a) :- realloc(a), exec_any(a), !realloc_safe(a).` A dead free fails exec_all, so the leak survives.
- The rules were written by us before any L4-D data existed. They run in Soufflé; we also re-implemented them in
  Python, which gives the same verdict as Soufflé on every unit (backup "why these five L4-D facts").
- The model answers small local questions, not the whole verdict.

## 14. L4-D on one unit: sites → yes/no questions → facts → verdict (0:35)
**SAY:** "Here is the demo unit. strdup at line 13; the free at line 20 is guarded by sym 61 greater than 4, but sym
61 equals 4, so the free never runs. Our fine-tuned model answers four questions: heap, yes; can run, yes; frees this
block, yes; runs on every path, no. So freed is not derived, and the rules report a leak. That is correct."

**IF ASKED:**
- Parser sites: alloc L13, stmt L15, release L20 → 8 questions; the rules read only 4 of them (slide 16).
- Answers from our fine-tuned model (slide 17), fold 0, τ = 0.818 chosen on dev; the yes answers have p > 0.999 and
  exec_all(L20) has p < 0.001.
- Good twin (guard `sym_82 == 5`, really true): exec_all(L20) p > 0.999 → freed → no leak. Both correct.
- The numbers are recomputed from the stored answers and checked against the stored verdicts.

## 15. The design follows the course's program-analysis ideas (0:45)
**SAY:** "The design follows the course. One fact set per allocation site is the allocation-site abstraction from
pointer analysis, lecture 10. exec_any is a may analysis and exec_all a must analysis, just like reaching definitions
versus available expressions. So a leak is may-allocated and not must-freed. Facts plus rules with negation is
Datalog-based program analysis, lecture 17. Asking only what the query needs is demand-driven analysis. And because
the facts come from a model, there is no soundness guarantee at all."

**IF ASKED:**
- Data-flow analysis: Lectures 3–4. Demand-driven analysis: Lecture 10. Real analyzers are mostly "soundy" too
  (Lectures 1 and 18).

## 16. Asking only what the rules read halves the questions (0:35)
**SAY:** "We only ask what the rules read. Walk the rule graph backwards from the leak query; a fact that no rule
reads is never asked, for example exec_any on a free. The median number of questions per unit drops from 13 to 6, with
identical verdicts on all four datasets. We decided this after the eval run; same models, same tau, so it changes only
the latency."

**IF ASKED:**
- Kept: heap on allocation sites; exec_any on allocation/realloc; exec_all on release/realloc; rel on (release,
  allocation) pairs; realloc_safe on realloc. Dropped: the rest (e.g. exec_* on plain statements).
- Datasets: Original, Debiased, DeadFree and Placebo; 0 verdict differences. Demo unit strdup_char_01 on DeadFree:
  4 of 8 questions asked for the bad version and 4 of 8 for the good one.
- "L4-D (opt.)" on the following slides = the pruned version; it changes only latency.

## 17. Fine-tuning: one recipe, different labels per strategy (0:40)
**SAY:** "Fine-tuning uses one recipe for every strategy: Qwen3.5-4B with LoRA and a classifier head initialised from
the yes and no token embeddings. Only the label changes. L1 and L3 train on the unit label, leak or no leak. L4-D
trains on fact labels from dynamic analysis: coverage, allocation traces and realloc failure injection. The Datalog
rules stay frozen. We use three folds by flow variant, about an hour per fold on two 3090s."

**IF ASKED:**
- LoRA r16 α32 on all language-model linear layers (32.5 M parameters, 0.70 %); score = logit_Yes − logit_No.
- L1/L3: balanced CE + bad > good ranking loss. L4-D: class-balanced CE per (question type, label).
- Dev picks checkpoint and τ; ≈68 min per fold on two RTX 3090s (DDP). L2 is not trained.

## 18. DeadFree removes the label shortcuts; one cue is left in G2B goods (0:35)
**SAY:** "Did the fix work? grep falls from .935 to .333, the static-void rule from 1.0 to .333, and a bag-of-words
regression from 1.0 to .752. One honest residual: good-to-bad goods still use ALLOCA or new instead of malloc, so a
lexical model can still separate them. Clang SA is the reference row, at .855. From here on, all model comparisons are on
DeadFree."

**IF ASKED:**
- Bag-of-words logistic regression: 1.000 → .979 → .752; AUROC for G2B goods .986, for B2G goods .609.

## 19. Models: 2 cloud, 3 local baselines, ours (0:20)
**SAY:** "Two cloud references, DeepSeek and Jev. Three local baselines: Qwen as a generator, Intern-Decision, and
VulnLLM-R. And ours, Qwen with LoRA. Qwen read-out is the same untuned Qwen weights, used as a decision model."

**IF ASKED:**
- Static and dynamic tools are references, not competitors. Sources are in the slide footnotes.

## 20. Facts lift every local decision model; the 4B generator writes them poorly (0:40)
**SAY:** "Left panel: models that write text. Right panel: models that answer yes or no. Orange means facts. L4-D is
the best strategy for every local decision model: read-out from .351 to .752, Intern from .664 to .799, and ours to
.826. On the left, DeepSeek gains from writing facts, up to .900; the 4B generator writes them poorly and drops from
.760 with Clang SA hints to .706. Asking for facts works better than having them written."

**IF ASKED:**
- Colour = strategy (light → dark blue L1 → L3, orange L4 / L4-D), hatched = cloud, green bold = ours, "–†" =
  strategy not run (no L2 for read-out and FT: FT already saw ≈1,800 labelled units, and the L2 prompt is 2.4× longer).
- DeepSeek L4 .900 is its best; Qwen gen. L4 .706 < L3 .760. Same Qwen weights: asking the facts (read-out L4-D .752)
  beats writing them (gen. L4 .706).
- Jev is already strong at L1–L3 (L3 .949); with the same facts Jev L4-D (τ 0.5, pre-specified) is .907: ≈ DeepSeek L4
  (+.007 [−.028, +.039], n.s.) but below Jev L3 (−.042 [−.071, −.013]). Jev answers the path question well (exec_all
  fact accuracy .975 vs .831 for our LoRA); most of its 238 false leaks contain a wrong realloc_safe answer
  (`realloc(NULL)` + exit, a gold-convention case). All numbers: backup "two tracks, all numbers".

## 21. Same Qwen3.5-4B: unit-label FT < untuned generator < fact-label FT (0:55)
**SAY:** "This is the key slide: the same Qwen weights before and after LoRA. The dotted line is the same weights
untuned as a generator; in the L4-D group it is generative L4. What fine-tuning learns depends on the label. Trained
on unit labels it learns: a free means no leak. L1 scored .984 on Debiased but .372 on DeadFree, and L3 .639; both stay
below the untuned generator. Trained on facts from dynamic analysis, it transfers: .752 to .826, .067 above the best
untuned form. Program-analysis guidance does most of the work; fine-tuning on facts beats every untuned form;
fine-tuning on verdicts hurts."

**IF ASKED:**
- Vertical comparison only (same weights). Intern-Decision is another model and is not used to explain our gains.
- Paired Δ FT − read-out: L1 +.021 [−.007, +.054] (n.s.), L3 +.304 [+.280, +.331], L4-D +.074 [+.053, +.097].
- FT L1 leak recall on DeadFree .041. Untuned generator: gen. L1 .533, L3 .760; FT L4-D − gen. L3 = +.067
  [+.039, +.099].

## 22. Clang SA dominates every local LM; FT L4-D is the most accurate of them (0:40)
**SAY:** "Latency on the x-axis, log scale, and quality on the y-axis. The front runs from grep through Cppcheck and
Clang SA to DeepSeek L3 and Jev. Clang SA, at .855 and 18 milliseconds, is above every local LM and much faster, so no
local LM is on the front. Among the local LMs, our fine-tuned L4-D is the most accurate, .826 at 472 milliseconds,
about twice as fast as the cloud models."

**IF ASKED:**
- Axes: median latency per DeadFree unit at concurrency 1 (log); DeadFree macro-F1. Shape = track (circle generative,
  diamond decision), orange = cloud, blue = local, green star = ours.
- Front: grep (.333, 1 µs) → Cppcheck (.492, 9 ms) → Clang SA (.855, 18 ms) → DeepSeek L3 (.875, 810 ms) → Jev L1
  (.946, 912 ms) → Jev L3 (.949, 923 ms). FT L4-D also dominates untuned Intern L4-D (.799 at 658 ms).
- Other grey squares: Infer .815 at 256 ms, CodeQL .766 at 7.4 s. Dynamic (dashed, reference only, needs a build, a
  run and the right inputs): ASan/LSan .948 at 135 ms, Dynamic-enhanced 1.0 at 1.17 s.
- Jev L4-D (.907 at 967 ms) sends a unit's questions concurrently; our FT L4-D batches them in one forward pass;
  Intern-Decision L4-D asks them one by one. Small markers: other strategies, all labelled in backup.

## 23. Cost: rented GPU ≈ DeepSeek L1; owned GPU pays only electricity (0:40)
**SAY:** "What does it cost? Per thousand units, ours on a rented 3090 costs seven cents, about the same as DeepSeek
L1. On a GPU you already own, only electricity counts, under one cent, and training is a one-off of about one dollar.
So cost is not where local wins. Local wins on latency, 1.9 times faster than DeepSeek L1, and on keeping the code on
the machine, which is the next point after the demo."

**IF ASKED:**
- Cloud rows are what we were billed (DeepSeek off-peak with prefix cache; at peak 2×, DeepSeek L1 $0.131). Ours on
  RunPod Secure ($0.50/h): $0.070 per 1,000 units vs DeepSeek L1 $0.065, Jev L3 $0.039, DeepSeek L4 $0.110, Jev L4-D
  $0.182 (≈5.9 calls per unit).
- Electricity: 350 W × China business tariff = $0.006 per 1,000 units (lower bound: no hardware, host or idle time).
- One-off: training 2.3 GPU-h ≈ $1.16 rented + 0.14 CPU-h of dynamic labelling. Break-even at the rental price
  ≈11k units vs Jev L4-D, ≈31k vs DeepSeek L4; never vs DeepSeek L1 or Jev L3. Details: backup "cost details".

## 24. Not yet near-cloud: untuned Qwen closes 2/3 of the gap, FT L4-D 89 % (0:30)
**SAY:** "Back to the test from slide 4. Untuned Qwen already closes about two thirds of the gap, with Clang SA hints
or with fact questions. FT L4-D closes 89 %, but it is .037 below DeepSeek L1, so it is not yet near-cloud. It is 1.9
times faster. And Clang SA, which is not a language model, passes the test."

**IF ASKED:**
- Gen. L3 (untuned) −.103 [−.131, −.072], 69 %; read-out L4-D −.111 [−.127, −.095], 66 %; FT L4-D −.037 [−.055,
  −.017], 89 %; vs DeepSeek L4 −.074 [−.092, −.055], 80 %. Clang SA −.008 [−.066, +.043], 97 %: a static analyzer,
  not an LM, passes (its CI is wide; the test is on the point estimate). No local LM passes.
- Latency FT L4-D 472 ms vs DeepSeek L1 895 ms. The ≈7× of the Debiased backup was the single-prompt FT L1 on
  Debiased and does not apply here.
- Same facts, cloud decision model: Jev L4-D .907, +.081 [+.047, +.111] over FT L4-D; Jev L3 .949 stays the
  decision-track ceiling. The fact interface is not the bottleneck; our 4B model's fact answers are (next slide).

## 25. Where is the remaining gap? Fixing exec_all alone gives 0.957 (0:40)
**SAY:** "Where is the remaining gap? We start from our model's own answers, .826. Then we replace one fact type at a
time by its true value from dynamic analysis, with the rules frozen. heap and exec_any change almost nothing; rel
helps. Fixing exec_all alone gives .957, above DeepSeek. With all facts true, the rules reach .991. So the bottleneck
is path feasibility: does the free run on every path? That is where a better local model should be trained next."

**IF ASKED:**
- Bars: + heap .826, + exec_any .828, + realloc_safe .834, + rel .898, + exec_all .957, all true .991; rules frozen.
- With all facts true: FN 0, FP 24, all on flow-variant-12 goods with frees in complementary random branches; the
  rules cannot express "some free on every path".

## 26. Live: one dead free fools grep and the unit-label LoRA, not L4-D (1:30)
**SAY:** "Now live, on the same unit as the worked example. Each row is one detector, each column one version of the
unit. First the original bad unit: every detector says leak. Then the good twin: every detector says no leak. So far,
everything agrees, and the benchmark looks easy. Now the attack: we add the dead free, the free under sym 61 greater
than 4 that never runs. The label is still leak. Watch the table. grep flips to no leak, because it only looks for a
free. The two unit-label LoRAs, L1 and L3, flip too: they learned that a free means no leak. Clang SA, our fact model
L4-D, DeepSeek and Jev stay correct: still a leak. And L4-D can say why: the free does not run on every path, so the
block is not freed. That is exactly the question our fact model was trained to answer, and the final verdict comes
from the three rules, not from the model. One dead line is enough to separate the detectors that check paths from
those that match patterns."

**IF ASKED:**
- Before the talk: start the replay in a second terminal (`demo.py --replay recordings/stage_final_v2.json`) and
  leave it paused, so a network failure costs one keystroke. Last resort: the mp4 in `demo/recordings/`.
- All rows on the slide, including FT L4-D, come from the live recording stage_final_v2.json. The "ms" in the backup
  demo table is this one unit including process start, not the DeadFree median.

## 27. Privacy: a local model sends no code; a cloud model sends every unit (0:30)
**SAY:** "A local model sends no code; a cloud model sends every unit it checks. For leak detection that code is
possibly vulnerable and not yet patched, so sending it out discloses the bug before the fix. Privacy is the strongest
reason to stay local: FT L4-D reaches .826 with zero bytes of code leaving the device."

**IF ASKED:**
- Structural, not measured. For leak detection the code is by definition possibly vulnerable and unpatched; sending it
  out discloses it before the fix. Retention and use are set by the provider's terms; offline use is impossible; the
  model behind an alias can change (we asked for jev-latest and got 1.14.0).
- Our ledger (all dev + eval + demo calls): 91,503 requests, ≈84 M input tokens to DeepSeek (27,747) and Jev (63,756).
  Do not claim any provider misuses data.

## 28. Take-aways: program-analysis guidance does most of the work (0:30)
**SAY:** "First, check the benchmark before trusting a score. Program-analysis guidance does most of the work: untuned
Qwen closes two thirds of the gap. Unit labels teach shortcuts. Fine-tuning on facts beats every untuned form: 89 % of
the gap, 1.9 times faster. Ask only what the rules read. And the remaining gap is path feasibility."

**IF ASKED:**
- Item 2 numbers: gen. L3 69 %, read-out L4-D 66 %; for a yes/no model facts are what make it work, L1 .351 →
  L4-D .752. Item 4: .826, +.067 over gen. L3.

## 29. Limitations (0:20)
**SAY:** "Clang SA is as good and much faster, without a GPU, so path-sensitive analysis still matters. The data is synthetic, on one device. And Intern's L4-D threshold was set after seeing eval, in Intern's favour."

**IF ASKED:**
- Clang SA .855 at 18 ms vs FT L4-D .826 at 472 ms. Pruning was decided after the full run; verdicts identical.
  τ and checkpoints were chosen on a near-saturated dev set. One local device (RTX 3090).
- Intern L4-D: τ = 0.5 (as for Intern L1–L3) was set as primary after seeing eval; with the frozen dev τ = 0.18 it
  scores .373.

## 30. Team and division of labor (0:05)
**SAY:** "Who did what is on the slide."

**IF ASKED:**
- Names and responsibilities exactly as in the table.

## 31. Near-cloud quality on a local device? (0:10)
**SAY:** "Not yet near-cloud: 89 % of the gap, 1.9 times faster. Fine-tune on facts, not verdicts. Questions?"

**IF ASKED:**
- Slide text: "Program-analysis guidance does most of the work; fine-tune on facts, not on verdicts."

## Q&A prep

**Is the privacy claim measured?**
No — it holds by construction: a cloud request has to contain the code, a local forward pass does not send anything.
What we measured is how much we sent (91,503 requests, ≈84 M input tokens). We make no claim about how a provider
stores or uses data; the point is that it is their policy, not ours.

**Is local cheaper?**
Not per unit at rental prices. On DeadFree, FT L4-D on a rented RTX 3090 costs $0.070 per 1,000 units, about
DeepSeek L1 ($0.065, billed off-peak with caching) and more than Jev L3 ($0.039); it is cheaper than DeepSeek L4
($0.110) and Jev L4-D ($0.182), so it breaks even after ≈31k and ≈11k units given the $1.23 one-off (training +
labelling). On a GPU you already own, electricity is $0.006 per 1,000 units, but that excludes the hardware. The
real reasons to run locally are latency (472 ms vs 895 ms, 1.9×) and that the code never leaves the machine.

**Why not just use Clang SA?**
On DeadFree Clang SA scores .855, slightly above FT L4-D (.826), and it runs on a CPU in milliseconds. We say this on
the limitations slide. Our question is different: how far can a *local learned* model get, and what to train it on.
Clang's recall is limited (.771 on DeadFree) and it needs a buildable unit; L4-D needs only source text. The fact
attribution says the same thing from the other side: the missing piece is path feasibility, which is exactly what
a path-sensitive analyzer does. A natural next step is to feed Clang's path facts into L4-D (L3-style evidence for
`exec_all`).

**Is L4-D really near-cloud?**
Not yet, and we say so. Δ vs DeepSeek L1 is −.037 [−.055, −.017]; the pre-registered threshold was −.02 on the
point estimate. The only local method that passes is Clang SA (−.008), which is not an LM. FT L4-D closes 89 % of the gap to DeepSeek L1 and ≈80 % to DeepSeek L4. Jev is far ahead (.949); even with
our exact fact questions and rules Jev L4-D reaches .907 (+.081 over FT L4-D), so the remaining gap is the quality
of the 4B model's fact answers (mainly exec_all), not the L4-D interface. Most of the 89 % comes from
program-analysis guidance: untuned Qwen already closes 69 % with Clang SA hints (gen. L3) and 66 % with fact
questions (read-out L4-D). Fact fine-tuning adds +.074 [+.053, +.097] on the same weights.

**Jev L4-D is below Jev L3 — does that sink L4-D?**
For a strong cloud decision model the whole-unit question is already good (L3 .949); L4-D at the pre-specified
τ 0.5 gives .907 (−.042 [−.071, −.013]), ≈ DeepSeek L4. Its errors are false leaks (238 FP, 7 FN), mostly from
wrong realloc_safe answers in vacuous `realloc(NULL)` + exit cases (a gold convention our LoRA learned). With the
dev-chosen τ 0.27 it reaches .944 (backup only; τ 0.5 was fixed before any call). L4-D's value is for the local
models: it is the best strategy for every one of them.

**Was the Intern L4-D threshold chosen fairly?**
No — and in the baseline's favour. The frozen dev τ (0.18, tuned on Debiased) makes Intern answer Yes to every
exec/release question, so dead frees count as "runs on every path" and leak recall is .037 (macro-F1 .373). The
primary was switched to τ = 0.5 after seeing eval, to match Intern L1–L3 (calibrated default). Our fine-tuned model
keeps its dev-chosen τ. Backup slide "Intern-Decision L4-D and its threshold".

**If program-analysis guidance does most of the work, why fine-tune at all?**
On the same weights, +.074 [+.053, +.097] (read-out L4-D .752 → .826), the step from 66 % to 89 % of the gap, and
it is the only fine-tuning that beats every untuned Qwen form (+.067 over gen. L3). Unit-label FT does not
(L1 +.021 n.s.; FT L1/L3 stay below the untuned generator). But the honest headline is the guidance: untuned
Qwen closes about two thirds of the gap with Clang SA hints or fact questions.

**Is DeadFree fair?**
Labels do not change and are re-checked by compiling and running every unit. Dead frees appear in both labels, so
"has a free" carries no information. The Placebo control (same guard, no free) shows the extra branch alone does
not hurt (e.g. FT L1 .984 → .976 Placebo, but .372 DeadFree). Residual: G2B goods are still separable by
ALLOCA/new (BoW AUROC .986); B2G goods are not (.609). Constant guards are one kind of edit; real code has more.
It is adversarial to the "free ⇒ safe" shortcut on purpose — that is the shortcut we found.

**Why is fine-tuned L1 worse than untuned?**
On Debiased, "contains a free ⇒ no leak" is almost always right, so the unit-label loss rewards it (.984 Debiased).
DeadFree breaks exactly that cue; recall falls to .041.

**Is the post-hoc pruning cheating?**
It changes no model and no threshold; it skips questions whose answers no rule reads. Verdicts are identical on all
four datasets (Original, Debiased, DeadFree, Placebo; 0 differences, checked on stored answers). It only changes
latency. We decided it after the eval run and say so on the slide and in the limitations.

**Do the fact labels leak test information?**
Fact labels come from dynamic analysis on the training folds only; eval-fold gold facts are used only for the
oracle and the attribution analysis, never for training or τ.

**Why is Jev so much better?**
Jev is a production decision-model API; we do not know its size or training data. It shows that a decision
model can be strong on DeadFree; our 4B model is not there yet.

**Contamination?**
Juliet is public, so cloud models may have seen it. DeadFree edits are new, which is one reason to judge on it.

**How long does training take / what does it cost?**
≈68 min per fold on two RTX 3090s (≈2.3 GPU-h); inference is free locally. API totals are on the cost backup.

**Does this generalize beyond CWE-401?**
Not tested. The fact questions are leak-specific; the recipe (typed facts + frozen rules + fact labels from
dynamic analysis) is general.

**What facts does L4 extract?**
Ten forms per unit: alloc, realloc, free, assign, pass, retval, ret, call, global, dead — each with function and
line (slide 11, grouped on slide 12; fact forms, prompt and rule set in backup). Soufflé runs call-graph reachability and Andersen-style points-to
over them. DeepSeek writes them reliably; Qwen3.5-4B parses in only 67 % of DeadFree units.

**How were the questions and rules chosen?**
Before any L4-D data (backup "how L4-D was designed"): the questions are exactly the model-supplied predicates in the
rule bodies (heap, exec_any, exec_all, rel, realloc_safe), with fixed templates and the target statement masked;
the rules follow the leak definition the prompts use (may be allocated, not must-freed, plus realloc failure). With
gold facts they score 1.000 on dev, so nothing was changed; eval .991, errors only on variant-12 goods. Templates,
prompt, rules and the derivation script are frozen by sha256. The rules run in Soufflé; a Python re-implementation
gives the same verdict on every unit (backup "why these five L4-D facts").

**What is τ?**
The decision threshold on a decision model's P(Yes): a fact is Yes if P(Yes) ≥ τ (for unit verdicts: leak if
P(Yes) ≥ τ). For our models τ is chosen on the dev variants per fold (fold 0: 0.818 for FT L4-D); Jev and
Intern-Decision use 0.5 for every strategy.

**Soundness?**
None: facts come from a model. Real analyzers are mostly "soundy" too (Lecture 18), but ours can also be wrong on
the facts it is asked; the oracle shows the rules themselves are near-perfect on this data.
