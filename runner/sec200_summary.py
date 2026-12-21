"""Local-only, reference-based assessment. Never compiles or runs submitted code."""
from collections import Counter
from datetime import datetime, timezone
from functools import lru_cache
import hashlib
import json
import re
import statistics
import argparse

from deepseek_sec200 import MODELS, THINKING, metrics, save
from sec200_matrix import OUT, ROOT, load, request_body, encode, record_path, tag, peak_cost
from secvul_runner.validation import analyze_repair

# Preserve quoted content and distinguish compound operators. Be conservative on
# preprocessor directives, raw strings and line splices, where layout may matter.
LEX = re.compile(
    r'''//[^\n]*|/\*.*?\*/|(?:u8|[LuU])?(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')'''
    r'''|\w+|>>=|<<=|->\*|\.\.\.|::|\.\*|->|\+\+|--|&&|\|\||<<|>>|[+\-*/%&|^=!<>]=|\S''',
    re.DOTALL,
)


@lru_cache(maxsize=3000)
def tokens(s):
    return tuple(t for t in LEX.findall(s) if not t.startswith(("//", "/*")))


def plain(s):
    return s.replace("\r\n", "\n").strip()


def assess(row, result):
    if result["status"] != "ok":
        return "no_submission", result["status"]
    src, ref, patch = (plain(s) for s in (row["code"], row["fixed"], result["fixed_code"]))
    if not patch or patch == src:
        return "fail", "empty_or_unchanged"
    if patch == ref:
        return "pass", "reference_exact"
    if any(re.search(r'(?m)^\s*#|R"|\\\n|__LINE__', s) for s in (src, ref, patch)):
        return "review", "layout_sensitive"
    if tokens(src) == tokens(patch):
        return "fail", "no_code_change"
    if tokens(patch) == tokens(ref):
        return "pass", "reference_tokens"
    if not analyze_repair(patch, src)["complete_function"]:
        return "review", "structural_warning"
    return "review", "different_patch"


def detection_scores(pairs):
    def score(data):
        x = [(r["code"], r["label"], r["split"]) for r, _ in data]
        return metrics(x, {str(i): v for i, (_, v) in enumerate(data)})
    return {"strict": score(pairs), "valid_only": score([(r,v) for r,v in pairs if v["status"]=="ok"])}


def repair_scores(pairs):
    total = len(pairs)
    count = Counter(v["verdict"] for _, v in pairs)
    return {"n": total, **{k: count[k] for k in ["pass","review","fail","no_submission"]},
            "pass_rate": count["pass"]/total if total else None,
            "reasons": dict(Counter(v["reason"] for _,v in pairs))}


def group(task, rows, model, mode, ctx):
    name = tag(model, mode, ctx)
    records, audit, errors = {}, [], Counter()
    for i, row in enumerate(rows):
        p = record_path(task, name, i)
        if not p.exists():
            continue
        result = json.loads(p.read_bytes())
        expected = hashlib.sha256(encode(request_body(task,model,mode,ctx,row))).hexdigest()
        if result["sha256"] != expected or result["idx"] != row["idx"]:
            raise ValueError(f"Request mismatch in {p}")
        if result["status"] == "transport":
            errors[result["error"]] += 1
            continue
        if task == "repair":
            result["verdict"], result["reason"] = assess(row,result)
            audit.append(dict(pair_id=row["pair_id"], index=i, split=row["split"],
                              context_used=bool(row["context"] and ctx=="on"),
                              status=result["status"], verdict=result["verdict"], reason=result["reason"]))
        records[i] = result
    if audit:
        save(OUT / task / name / "assessment.json", audit)
    pairs = [(rows[i],v) for i,v in records.items()]
    subsets = {"all":pairs,
               "test":[(r,v) for r,v in pairs if r["split"]=="test"],
               "dev":[(r,v) for r,v in pairs if r["split"]=="dev"],
               "context_available":[(r,v) for r,v in pairs if r["context"]],
               "context_missing":[(r,v) for r,v in pairs if not r["context"]]}
    score = detection_scores if task=="detection" else repair_scores
    info = {k: score(v) for k,v in subsets.items()}
    info.update(planned=len(rows), recorded=len(pairs), pending=len(rows)-len(pairs),
                transport_errors=dict(errors), not_started=len(rows)-len(pairs)-sum(errors.values()),
                context_sent=len(subsets["context_available"]) if ctx=="on" else 0,
                status_counts=dict(Counter(v["status"] for v in records.values())),
                response_models=dict(Counter(v.get("model_returned") for v in records.values())),
                median_seconds=statistics.median(v["seconds"] for v in records.values()) if pairs else None,
                attempts=sum(v["attempts"] for v in records.values()))
    for key in ("prompt_tokens","completion_tokens","reasoning_tokens","total_tokens","prompt_cache_hit_tokens"):
        counts = [v[key] for v in records.values() if v.get(key) is not None]
        info[key] = sum(counts) if counts else None
    info["estimated_peak_cny"] = round(sum(
        peak_cost(MODELS[model], v) for v in records.values()
        if v.get("prompt_tokens") is not None and v.get("completion_tokens") is not None),6)
    return info,records


def paired(task, rows, off, on):
    ids = sorted(i for i in off.keys() & on.keys() if rows[i]["context"])
    def correct(i,rec):
        return rec["pred"] == rows[i]["label"] if task=="detection" else rec["verdict"]=="pass"
    gains = sum(not correct(i,off[i]) and correct(i,on[i]) for i in ids)
    losses = sum(correct(i,off[i]) and not correct(i,on[i]) for i in ids)
    out = dict(n=len(ids), gained=gains, lost=losses,
               delta_rate_pp=100*(gains-losses)/len(ids) if ids else None)
    if task=="detection":
        if ids:
            def f1(recs):
                return detection_scores([(rows[i],recs[i]) for i in ids])["strict"]["macro_f1"]
            out["delta_macro_f1"] = f1(on)-f1(off)
        else:
            out["delta_macro_f1"] = None
    return out


def summarize():
    by_task = {task:load(task) for task in ("detection","repair")}
    summary = dict(generated_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                   benchmark="SecVulEval",endpoint="https://api.deepseek.com/chat/completions",
                   max_tokens={"on":32768,"off":8192}, groups=[], context_comparisons=[], planned=3200, recorded=0,
                   context_available={k:sum(bool(r["context"]) for r in rows) for k,rows in by_task.items()},
                   hashes={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in
                            ["datasets/independent_200.json","datasets/vulnerable_fixed_200_pairs.json",
                             "splits/test_detection_160.json","splits/test_pairs_180.json"]},
                   scoring={
                       "detection":"Strict counts invalid outputs as errors. Valid-only excludes them.",
                       "repair":"Pass: original changed and reference exact or same lexical tokens. "
                                "Review: different patch or structural warning. Fail: empty or unchanged. "
                                "No submission: no usable edit. No compilation, tests or semantic guarantee.",
                       "context":"Only allow-listed context from the original input. Missing context falls back to code only.",
                       "paired":"On minus off, common rows with usable context only. Detection delta_rate_pp is accuracy. Repair is reference agreement.",
                       "timing":"Concurrent client wall time per request including retries; not serial latency."})
    completed = {task: [] for task in by_task}
    for model,api_id in MODELS.items():
        for mode in THINKING:
            stored = {}
            for ctx in ("off","on"):
                arm = dict(model=api_id, thinking=THINKING[mode],
                           reasoning_effort="high" if mode=="on" else None, context=ctx,
                           max_tokens=summary["max_tokens"][mode])
                for task,rows in by_task.items():
                    arm[task], stored[task,ctx] = group(task,rows,model,mode,ctx)
                    completed[task].append(stored[task,ctx])
                    summary["recorded"] += arm[task]["recorded"]
                summary["groups"].append(arm)
            comparison = dict(model=api_id,thinking=THINKING[mode])
            for task, rows in by_task.items():
                comparison[task] = paired(task,rows,stored[task,"off"],stored[task,"on"])
            summary["context_comparisons"].append(comparison)
    summary["complete"] = summary["recorded"] == summary["planned"]
    summary["pending"] = summary["planned"] - summary["recorded"]
    summary["estimated_peak_cny"] = round(sum(
        arm[task]["estimated_peak_cny"] for arm in summary["groups"] for task in by_task),4)
    summary["scoring"]["estimated_peak_cny"] = ("Estimate from retained API usage at peak CNY prices, "
        "not a bill. Excludes unreported usage and superseded retries. "
        "https://api-docs.deepseek.com/zh-cn/quick_start/pricing/")
    summary["common"] = {}
    for task,rows in by_task.items():
        results = completed[task]
        ids = sorted(set.intersection(*(set(r) for r in results)))
        summary["common"][task] = {
            "n":len(ids), "indices":ids, "with_context":sum(bool(rows[i]["context"]) for i in ids)}
        for j, res in enumerate(results):
            score = detection_scores if task=="detection" else repair_scores
            summary["groups"][j][task]["common"] = score([(rows[i],res[i]) for i in ids])
            if j%2:
                summary["context_comparisons"][j//2][task]["common"] = paired(
                    task, rows, {i:results[j-1][i] for i in ids}, res)
    summary["transport_errors"] = dict(sum(
        (Counter(arm[task]["transport_errors"]) for arm in summary["groups"] for task in by_task),
        Counter()))
    summary["not_started"] = summary["pending"] - sum(summary["transport_errors"].values())
    summary["scoring"]["common"] = ("Intersection of all eight arms by task, excluding transport "
                                    "failures. Includes invalid and truncated model outputs.")
    OUT.mkdir(parents=True,exist_ok=True)
    from sec200_tokens import export
    summary["token_usage"] = export(OUT, summary["groups"])
    save(OUT/"summary.json", summary)
    print(f"Recorded {summary['recorded']}/{summary['planned']} | {OUT/'summary.json'}")
    return summary


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json-only", action="store_true")
    args = ap.parse_args()
    summary = summarize()
    if not args.json_only:
        from sec200_table import render
        render(summary, OUT/"summary.png")


if __name__=="__main__":
    main()
