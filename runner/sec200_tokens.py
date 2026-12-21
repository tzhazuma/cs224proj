"""Per-response accounting independent of replaceable benchmark checkpoints."""
import csv
import json
import sqlite3
from contextlib import closing

FIELDS = ("prompt_tokens", "prompt_cache_hit_tokens", "prompt_cache_miss_tokens",
          "completion_tokens", "reasoning_tokens", "non_reasoning_tokens", "total_tokens")


def breakdown(result, mode):
    counts = {k: result.get(k) for k in FIELDS}
    inp, out = counts["prompt_tokens"], counts["completion_tokens"]
    hit, miss = counts["prompt_cache_hit_tokens"], counts["prompt_cache_miss_tokens"]
    if inp is not None:
        if hit is not None and miss is None:
            counts["prompt_cache_miss_tokens"] = inp - hit
        if miss is not None and hit is None:
            counts["prompt_cache_hit_tokens"] = inp - miss
    if out is not None:
        if mode == "disabled" and counts["reasoning_tokens"] is None:
            counts["reasoning_tokens"] = 0
        if counts["reasoning_tokens"] is not None:
            counts["non_reasoning_tokens"] = out - counts["reasoning_tokens"]
        if inp is not None and counts["total_tokens"] is None:
            counts["total_tokens"] = inp + out
    return counts


def record(folder, task, idx, payload, result):
    body = json.loads(payload)
    mode = body["thinking"]["type"]
    counts = breakdown(result, mode)
    with closing(sqlite3.connect(folder/"tokens.sqlite", timeout=30)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS responses (
            utc TEXT DEFAULT CURRENT_TIMESTAMP, model TEXT, thinking TEXT, context TEXT,
            task TEXT, idx INTEGER, status TEXT, counts TEXT)""")
        db.execute("""INSERT INTO responses(model,thinking,context,task,idx,status,counts)
                      VALUES (?,?,?,?,?,?,?)""",
                   (body["model"], mode, result["context_mode"], task, idx,
                    result["status"], json.dumps(counts)))


def export(folder, groups):
    rows = {}
    for arm in groups:
        for task in ("detection", "repair"):
            row = {k:arm[k] for k in ("model","thinking","context")}
            row["task"] = task
            key = tuple(row.values())
            row.update(reasoning_effort=arm["reasoning_effort"], max_tokens=arm["max_tokens"],
                       responses=0, non_ok=0, **dict.fromkeys(FIELDS,0),
                       **{"missing_"+f:0 for f in FIELDS})
            rows[key] = row
    path = folder/"tokens.sqlite"
    if path.exists():
        with closing(sqlite3.connect(path)) as db:
            for *key,status,raw in db.execute(
                    "SELECT model,thinking,context,task,status,counts FROM responses"):
                row = rows[tuple(key)]
                row["responses"] += 1
                row["non_ok"] += status != "ok"
                for field,value in json.loads(raw).items():
                    if value is None:
                        row["missing_"+field] += 1
                    else:
                        row[field] += value
    total = {k:sum(r[k] for r in rows.values()) for k in list(next(iter(rows.values())))[6:]}
    tmp = folder/"token_usage.csv.tmp"
    with tmp.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f,fieldnames=next(iter(rows.values())).keys())
        writer.writeheader()
        writer.writerows(rows.values())
        writer.writerow(dict(model="TOTAL", **total))
    tmp.replace(folder/"token_usage.csv")
    return {"by_task":list(rows.values()), "total":total,
            "scope":"All returned responses including retries. Missing fields excluded from sums."}
