#!/usr/bin/env python3
"""Spoken-word budget of notes.md (review round 1, item 1).

Every slide section of notes.md is a heading `## <n>. <title> (<m:ss>)` followed by a `**SAY:**` block (the words to
speak) and an `**IF ASKED:**` block (everything else).  This script prints the SAY words per slide, the words per
second of the slide's budget, the total and the implied speaking rate.  It warns (never fails) when a slide has no
SAY block, when a SAY block exceeds about 2 words per second of its budget, or when the total time exceeds 18:00.
Run by `make check`; the exit status is always 0.
"""
import re
import sys
from pathlib import Path

NOTES = Path(__file__).resolve().parents[1] / "notes.md"
HEADING = re.compile(r"^## (\d+)\. (.+?) \((\d+):(\d\d)\)\s*$")
MAX_WORDS_PER_S = 2.0
MAX_TOTAL_S = 18 * 60


def say_words(block: list[str]) -> int:
    """Words between the **SAY:** marker and the **IF ASKED:** marker (or the end of the section)."""
    words, inside = 0, False
    for line in block:
        if line.startswith("**SAY:**"):
            inside, line = True, line[len("**SAY:**"):]
        elif line.startswith("**IF ASKED:**"):
            break
        if inside:
            words += len(re.findall(r"[^\s\"“”'—–-]+", line.replace("**", "")))
    return words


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
    total_w = total_s = 0
    warnings = []
    print("SAY words per slide (notes.md):")
    for n, title, secs, block in sections:
        w = say_words(block)
        rate = w / secs if secs else 0.0
        flag = ""
        if not any(l.startswith("**SAY:**") for l in block):
            flag = "  <- no SAY block"
        elif rate > MAX_WORDS_PER_S * 1.05:
            flag = f"  <- over {MAX_WORDS_PER_S:.0f} words/s"
        if flag:
            warnings.append(f"slide {n}{flag.replace('  <-', ':')}")
        print(f"  {n:>2} {title[:46]:<46} {secs // 60}:{secs % 60:02d} {w:>4} w  {rate:4.2f} w/s{flag}")
        total_w += w
        total_s += secs
    wpm = total_w / (total_s / 60) if total_s else 0.0
    print(f"  total: {total_w} SAY words in {total_s // 60}:{total_s % 60:02d} -> {wpm:.0f} wpm")
    if total_s > MAX_TOTAL_S:
        warnings.append(f"total time {total_s // 60}:{total_s % 60:02d} exceeds 18:00")
    for w in warnings:
        print(f"warning (count_say): {w}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
