#!/usr/bin/env python3
"""Check the globally numbered citations of main.pdf (see \\sref in main.tex).

Reads build/main.sref, written at shipout: "B <page> <n> <key>" for every superscript, "F <page> <n> <key>" for every
footer entry, "R <page> <n> <key>" for every line of the References frame and "H <page> <pt>" for footer heights.
Fails (exit 1) when
  - a key has two numbers or a number two keys,
  - numbers are not 1..K in order of first citation (page order),
  - a key's footer entry is missing, appears more than once, or is not on the page of its first superscript,
  - a superscript number has no footer entry anywhere (does not resolve),
  - a footer entry has no superscript on its page,
  - the References frame does not list every number exactly once with the same key,
  - a footer box is taller than two lines,
and when a section still uses the old \\slidecite macro.
"""
import collections, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
sref = root / "build" / "main.sref"
if not sref.exists():
    sys.exit("check_citations: build/main.sref missing (run make first)")
MAX_FOOTER_PT = 19.0  # two 7.4 pt lines measure about 15.4 pt (height + depth), three about 23 pt
rows = {"B": [], "F": [], "R": []}
errors = []
for line in sref.read_text().splitlines():
    if line.startswith("H "):
        _, page, height = line.split()
        if float(height) > MAX_FOOTER_PT:
            errors.append(f"p{page}: footer needs more than two lines ({height} pt); shorten entries or cite less")
        continue
    kind, page, n, key = line.split()
    rows[kind].append((int(page), int(n), key))

nums_of_key, keys_of_num = collections.defaultdict(set), collections.defaultdict(set)
for kind in rows:
    for _, n, k in rows[kind]:
        nums_of_key[k].add(n)
        keys_of_num[n].add(k)
errors += [f"key {k} has numbers {sorted(ns)}" for k, ns in nums_of_key.items() if len(ns) > 1]
errors += [f"number {n} used for {sorted(ks)}" for n, ks in keys_of_num.items() if len(ks) > 1]

first_page = {}
for page, n, k in sorted(rows["B"], key=lambda r: r[0]):
    first_page.setdefault(k, page)
order = list(dict.fromkeys(n for _, n, _ in sorted(rows["B"], key=lambda r: r[0])))
if order != list(range(1, len(order) + 1)):
    errors.append(f"superscripts not numbered 1..K in order of first citation: {order}")

footers = collections.defaultdict(list)
for page, n, k in rows["F"]:
    footers[k].append(page)
body_on_page = {(page, k) for page, _, k in rows["B"]}
for k, page in first_page.items():
    pages = footers.get(k, [])
    if not pages:
        errors.append(f"{k} (number {min(nums_of_key[k])}): superscript does not resolve, no footer entry")
    elif len(pages) > 1:
        errors.append(f"{k}: footer entry repeated on pages {pages} (only on its first page {page})")
    elif pages[0] != page:
        errors.append(f"{k}: footer entry on p{pages[0]}, but first cited on p{page}")
for page, n, k in rows["F"]:
    if (page, k) not in body_on_page:
        errors.append(f"p{page}: footer entry {n} ({k}) has no superscript on that page")

listed = collections.Counter((n, k) for _, n, k in rows["R"])
expected = {(min(nums_of_key[k]), k) for k in first_page}
if set(listed) != expected or any(c > 1 for c in listed.values()):
    errors.append(f"References frame lists {sorted(listed)} but the deck cites {sorted(expected)}")

for tex in sorted((root / "sections").glob("*.tex")):
    for i, line in enumerate(tex.read_text().splitlines(), 1):
        if re.search(r"\\slidecite\b", line.split("%")[0]):
            errors.append(f"{tex.relative_to(root)}:{i}: old \\slidecite (use \\sref at the mention)")
if errors:
    print("citations: MISMATCH")
    print("\n".join(errors))
    sys.exit(1)
pages_with_footer = len({p for p, _, _ in rows["F"]})
print(f"citations: ok ({len(first_page)} sources numbered 1..{len(first_page)} in page order; footer entry only on the "
      f"first-citation page ({pages_with_footer} pages); {len(rows['B'])} superscripts resolve; References lists all)")
