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

`--zh [file]` (default notes_zh.md, the Chinese version of notes.md) counts the 讲： block (Chinese for SAY; it
ends at 被问到时：, Chinese for IF ASKED) instead: raw = CJK characters, effective = raw + ZH_NUMBER_CHARS per numeric
token, against the same time budgets; it warns when a slide exceeds MAX_ZH_CHARS_PER_S effective characters per
second or the total time exceeds 18:00.  Latin words (DeadFree, Clang SA, ...) are listed but not counted.  It also
checks that every part of the Chinese file (front matter, each slide section, each Q&A item) contains exactly the
same numeric tokens as the same part of notes.md, and warns for each difference.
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
NOTES_ZH = NOTES.with_name("notes_zh.md")
ZH_SAY, ZH_ASKED = "**讲：**", "**被问到时：**"
MAX_ZH_CHARS_PER_S = 4.2
ZH_NUMBER_CHARS = 3
CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
LATIN_WORD = re.compile(r"[A-Za-z][A-Za-z_\-]*")
NUMBER = re.compile(r"[−+]?(?:\d+(?:,\d{3})*(?:\.\d+)*|\.\d+)")
QA_ITEM = re.compile(r"^\*\*[^*]+\*\*\s*$")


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


def parse_sections(lines: list[str]) -> list[list]:
    """[n, title, seconds, body lines] for every slide heading `## <n>. <title> (<m:ss>)`."""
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
    return sections


def zh_say_chars(block: list[str]) -> tuple[int, int, int]:
    """(CJK characters, numeric tokens, Latin words) between 讲： and 被问到时： (or the end of the section)."""
    text, inside = [], False
    for line in block:
        if line.startswith(ZH_SAY):
            inside, line = True, line[len(ZH_SAY):]
        elif line.startswith(ZH_ASKED):
            break
        if inside:
            text.append(line)
    joined = "\n".join(text)
    numbers = NUMBER.findall(joined)
    without_numbers = NUMBER.sub(" ", joined)
    return len(CJK.findall(joined)), len(numbers), len(LATIN_WORD.findall(without_numbers))


def number_parts(lines: list[str]) -> dict[str, list[str]]:
    """Numeric tokens per part: front matter, each `## ` section, each bold Q&A item."""
    parts, key, qa = {"front matter": []}, "front matter", 0
    in_qa, zh_only = False, False
    for line in lines:
        # notes_zh.md may hold Chinese-only background blocks (not spoken, no English counterpart):
        # lines between <!-- zh-only --> and <!-- /zh-only --> are left out of the number comparison.
        if line.strip() == "<!-- zh-only -->":
            zh_only = True
            continue
        if line.strip() == "<!-- /zh-only -->":
            zh_only = False
            continue
        if zh_only:
            continue
        m = HEADING.match(line)
        if m:
            key, in_qa = f"slide {m.group(1)}", False
            parts[key] = []
            continue
        if line.startswith("## "):
            key, in_qa = f"section {line[3:].split('（')[0].strip()}", True
            parts.setdefault(key, [])
            continue
        if in_qa and QA_ITEM.match(line):
            qa += 1
            key = f"Q&A item {qa}"
            parts[key] = []
            line = line.split("（")[0]  # the Chinese gloss after the English question has no numbers
        parts[key].extend(NUMBER.findall(line.replace("**", "")))
    return parts


def compare_numbers(en_lines: list[str], zh_lines: list[str]) -> list[str]:
    en, zh = number_parts(en_lines), number_parts(zh_lines)
    problems = []
    for key in list(dict.fromkeys(list(en) + list(zh))):
        a, b = sorted(en.get(key, [])), sorted(zh.get(key, []))
        if key not in zh or key not in en:
            problems.append(f"{key}: only in {'notes.md' if key in en else 'the Chinese notes'}")
        elif a != b:
            missing = [x for x in set(a) if a.count(x) > b.count(x)]
            extra = [x for x in set(b) if b.count(x) > a.count(x)]
            problems.append(f"{key}: missing {sorted(missing)}, extra {sorted(extra)}")
    return problems


def main_zh(path: Path) -> int:
    zh_lines = path.read_text().splitlines()
    sections = parse_sections(zh_lines)
    total_c = total_e = total_s = 0
    warnings = []
    print(f"讲： characters per slide ({path.name}; eff = CJK chars + {ZH_NUMBER_CHARS} per number; lat = Latin words, not counted):")
    for n, title, secs, block in sections:
        c, nums, lat = zh_say_chars(block)
        e = c + ZH_NUMBER_CHARS * nums
        rate = e / secs if secs else 0.0
        flag = ""
        if not any(l.startswith(ZH_SAY) for l in block):
            flag = "  <- no 讲： block"
        elif rate > MAX_ZH_CHARS_PER_S:
            flag = f"  <- over {MAX_ZH_CHARS_PER_S} chars/s"
        if flag:
            warnings.append(f"slide {n}{flag.replace('  <-', ':')}")
        print(f"  {n:>2} {title.split('（')[0][:46]:<46} {secs // 60}:{secs % 60:02d} {c:>4} chars {nums:>2} num {e:>4} eff {rate:4.2f} eff c/s {lat:>3} lat{flag}")
        total_c += c
        total_e += e
        total_s += secs
    seconds = total_s or 1
    print(f"  total: {total_c} CJK chars, {total_e} effective in {total_s // 60}:{total_s % 60:02d}"
          f" -> {total_c / seconds:.2f} raw, {total_e / seconds:.2f} effective chars/s")
    if total_s > MAX_TOTAL_S:
        warnings.append(f"total time {total_s // 60}:{total_s % 60:02d} exceeds 18:00")
    problems = compare_numbers(NOTES.read_text().splitlines(), zh_lines)
    print(f"  numbers vs notes.md: {'identical in every part' if not problems else f'{len(problems)} part(s) differ'}")
    warnings += [f"numbers differ from notes.md, {p}" for p in problems]
    for w in warnings:
        print(f"warning (count_say --zh): {w}", file=sys.stderr)
    return 0


def main() -> int:
    if "--zh" in sys.argv[1:]:
        rest = [a for a in sys.argv[1:] if a != "--zh"]
        return main_zh(Path(rest[0]) if rest else NOTES_ZH)
    sections = parse_sections(NOTES.read_text().splitlines())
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
