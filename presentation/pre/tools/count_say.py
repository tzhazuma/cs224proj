#!/usr/bin/env python3
"""Spoken-word budget of notes.md (review round 1, item 1; effective words: review round 2, item 6).

Every slide section of notes.md is a heading `## <n>. <title> (<m:ss>)` followed by a `**SAY:**` block (the words to
speak) and an `**IF ASKED:**` block (everything else).  This script prints the SAY words per slide, the words per
second of the slide's budget, the total and the implied speaking rate, both raw and as "effective words": a
numeric token (any token with a digit, e.g. .826, 0.957, 89 %, 1.9×, 472) is spoken as several words ("point eight
two six") and counts as NUMBER_WORDS words; a "%" or "×" right after a number belongs to it.  It warns (never fails)
when a slide has no SAY block, when a SAY block exceeds about 2 raw words per second of its budget (the round-1 check),
when the effective total exceeds MAX_EFFECTIVE_TOTAL words, or when the total time exceeds 18:00.
Run by `make check`; the exit status is always 0.
"""
import re
import sys
from pathlib import Path

NOTES = Path(__file__).resolve().parents[1] / "notes.md"
HEADING = re.compile(r"^## (\d+)\. (.+?) \((\d+):(\d\d)\)\s*$")
MAX_WORDS_PER_S = 2.0
MAX_TOTAL_S = 18 * 60
NUMBER_WORDS = 3
MAX_EFFECTIVE_TOTAL = 2250
TOKEN = re.compile(r"[^\s\"“”'—–-]+")


def say_words(block: list[str]) -> tuple[int, int]:
    """(raw, effective) words between the **SAY:** marker and the **IF ASKED:** marker (or the end of the section)."""
    raw = effective = 0
    inside, previous_numeric = False, False
    for line in block:
        if line.startswith("**SAY:**"):
            inside, line = True, line[len("**SAY:**"):]
        elif line.startswith("**IF ASKED:**"):
            break
        if not inside:
            continue
        for token in TOKEN.findall(line.replace("**", "")):
            raw += 1
            if previous_numeric and token.strip(".,;:)") in ("%", "×"):
                continue  # "89 %" and "1.9 ×" are one spoken number
            numeric = bool(re.search(r"\d", token))
            effective += NUMBER_WORDS if numeric else 1
            previous_numeric = numeric
    return raw, effective


def main() -> int:
    lines = NOTES.read_text().splitlines()
    sections, current = [], None
    for line in lines:
        m = HEADING.match(line)
        if m:
            current = [int(m.group(1)), m.group(2), 60 * int(m.group(3)) + int(m.group(4)), []]
            sections.append(current)
        elif line.startswith("## "):
            current = None  # Q&A and other non-slide sections
        elif current is not None:
            current[3].append(line)
    total_w = total_e = total_s = 0
    warnings = []
    print(f"SAY words per slide (notes.md; eff = numbers count {NUMBER_WORDS} words):")
    for n, title, secs, block in sections:
        w, e = say_words(block)
        rate = w / secs if secs else 0.0
        eff_rate = e / secs if secs else 0.0
        flag = ""
        if not any(l.startswith("**SAY:**") for l in block):
            flag = "  <- no SAY block"
        elif rate > MAX_WORDS_PER_S * 1.05:
            flag = f"  <- over {MAX_WORDS_PER_S:.0f} words/s"
        if flag:
            warnings.append(f"slide {n}{flag.replace('  <-', ':')}")
        print(f"  {n:>2} {title[:46]:<46} {secs // 60}:{secs % 60:02d} {w:>4} w {rate:4.2f} w/s  {e:>4} eff {eff_rate:4.2f} eff w/s{flag}")
        total_w += w
        total_e += e
        total_s += secs
    minutes = total_s / 60 if total_s else 1.0
    print(f"  total: {total_w} SAY words in {total_s // 60}:{total_s % 60:02d} -> {total_w / minutes:.0f} wpm")
    print(f"  effective: {total_e} words -> {total_e / minutes:.0f} effective wpm for the planned time")
    if total_s > MAX_TOTAL_S:
        warnings.append(f"total time {total_s // 60}:{total_s % 60:02d} exceeds 18:00")
    if total_e > MAX_EFFECTIVE_TOTAL:
        warnings.append(f"effective total {total_e} exceeds {MAX_EFFECTIVE_TOTAL} words")
    for w in warnings:
        print(f"warning (count_say): {w}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
