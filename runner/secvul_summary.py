#!/usr/bin/env python3
"""Summarize the unified SecVulEval matrix (strict metrics + usage)."""
from __future__ import annotations

import argparse
import glob
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from sec200_matrix import load  # noqa: E402
from sec200_summary import assess  # noqa: E402

ROOT = HERE.parent


def detection_metrics(rows, records):
    pairs = [(rows[i], rec) for i, rec in sorted(records.items())]
    if not pairs:
        return None
    n = len(pairs)
    valid = sum(1 for _, r in pairs if r.get("status") == "ok")
    tp = sum(1 for row, r in pairs if row["label"] is True and r.get("status") == "ok" and r.get("pred") is True)
    tn = sum(1 for row, r in pairs if row["label"] is False and r.get("status") == "ok" and r.get("pred") is False)
    fn = sum(1 for row, _ in pairs if row["label"] is True) - tp
    fp = n - tp - tn - fn

    def f1(den_tp):
        denom = 2 * den_tp + fp + fn
        return 2 * den_tp / denom if denom else 0.0

    return {
        "n": n,
        "valid": valid,
        "coverage": round(valid / n, 4),
        "tp": tp, "tn": tn, "fp": fp, "fn": fn,
        "accuracy": round((tp + tn) / n, 4),
        "precision": round(tp / (tp + fp), 4) if tp + fp else None,
        "recall": round(tp / (tp + fn), 4) if tp + fn else None,
        "macro_f1": round((f1(tp) + f1(tn)) / 2, 4),
        "statuses": dict(Counter(r.get("status") for _, r in pairs)),
    }


def repair_metrics(rows, records):
    pairs = [(rows[i], rec) for i, rec in sorted(records.items())]
    if not pairs:
        return None
    counts = Counter()
    for row, rec in pairs:
        verdict, reason = assess(row, rec)
        rec["_strict_verdict"] = verdict
        counts[verdict] += 1
    n = len(pairs)
    return {
        "n": n,
        **{k: counts.get(k, 0) for k in ("pass", "review", "fail", "no_submission")},
        "pass_rate": round(counts.get("pass", 0) / n, 4),
        "statuses": dict(Counter(r.get("status") for _, r in pairs)),
    }


def summarize_arm(rows_by_task, out_root: Path, task: str, arm_dir: Path):
    rows = rows_by_task[task]
    records = {}
    for path in sorted(arm_dir.glob("*.json")):
        rec = json.loads(path.read_bytes())
        records[int(path.stem)] = rec
    arm = {"arm": arm_dir.name, "planned": len(rows), "recorded": len(records)}
    if task == "detection":
        arm["all"] = detection_metrics(rows, records)
        test_rows = {i: r for i, r in records.items() if rows[i].get("split") == "test"}
        arm["test"] = detection_metrics(rows, test_rows)
    else:
        arm["all"] = repair_metrics(rows, records)
        test_rows = {i: r for i, r in records.items() if rows[i].get("split") == "test"}
        arm["test"] = repair_metrics(rows, test_rows)
    usage_fields = ("prompt_tokens", "completion_tokens", "reasoning_tokens", "total_tokens")
    for f in usage_fields:
        vals = [r[f] for r in records.values() if r.get(f) is not None]
        arm[f] = sum(vals) if vals else None
    for f in ("opencode_allowance", "opencode_list_cost"):
        vals = [r[f] for r in records.values() if r.get(f) is not None]
        arm[f] = round(sum(vals), 6) if vals else None
    secs = [r["seconds"] for r in records.values() if isinstance(r.get("seconds"), (int, float))]
    arm["median_seconds"] = round(statistics.median(secs), 2) if secs else None
    return arm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(ROOT / "runner/runs/secvul_eval_all"))
    ap.add_argument("--judge-dir", default=str(ROOT / "runner/runs/secvul_judge"))
    ap.add_argument("--out-dir", default=None)
    args = ap.parse_args()
    out_root = Path(args.dir)
    result = {"arms": []}
    for task in ("detection", "repair"):
        rows = load(task)
        task_dir = out_root / task
        if not task_dir.exists():
            continue
        for arm_dir in sorted(p for p in task_dir.iterdir() if p.is_dir()):
            result["arms"].append({"task": task, **summarize_arm({task: rows}, out_root, task, arm_dir)})
    judge_path = Path(args.judge_dir) / "judge_summary.json"
    if judge_path.exists():
        result["judge"] = json.loads(judge_path.read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir) if args.out_dir else out_root
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# SecVulEval unified matrix summary", ""]
    lines.append("## Detection (strict: invalid/truncated counted as error)")
    lines.append("| arm | n | valid | accuracy | precision | recall | macro_F1 |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for arm in result["arms"]:
        if arm["task"] != "detection" or not arm.get("test"):
            continue
        m = arm["test"]
        lines.append(f"| {arm['arm']} | {m['n']} | {m['valid']} | {m['accuracy']} | {m['precision']} | {m['recall']} | {m['macro_f1']} |")
    lines.append("")
    lines.append("## Repair strict reference match (all 200; test in parentheses)")
    lines.append("| arm | n | pass | review | fail | no_sub | pass_rate | semantic_pass_rate |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    judge_arms = (result.get("judge") or {}).get("arms", {})
    for arm in result["arms"]:
        if arm["task"] != "repair" or not arm.get("all"):
            continue
        m = arm["all"]
        j = judge_arms.get(arm["arm"], {})
        lines.append(f"| {arm['arm']} | {m['n']} | {m['pass']} | {m['review']} | {m['fail']} | {m['no_submission']} | {m['pass_rate']} | {j.get('semantic_pass_rate', '')} |")
    lines.append("")
    lines.append("## Token / allowance usage")
    lines.append("| task | arm | recorded | prompt_tok | completion_tok | reasoning_tok | allowance | median_s |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|")
    for arm in result["arms"]:
        lines.append(f"| {arm['task']} | {arm['arm']} | {arm['recorded']} | {arm.get('prompt_tokens')} | {arm.get('completion_tokens')} | {arm.get('reasoning_tokens')} | {arm.get('opencode_allowance')} | {arm.get('median_seconds')} |")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {out_dir/'summary.json'} and summary.md ({len(result['arms'])} task-arms)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
