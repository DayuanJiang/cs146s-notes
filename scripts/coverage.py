"""Slide coverage and length of one lecture. usage: coverage.py lectureNN

Prints slides not shown, shown twice or out of order, slides with more than four sentences under them,
the number of supplement boxes, and Chinese characters against the limit (230 per slide shown + 1000).
"""
import json, re, sys
from pathlib import Path

lec = Path(__file__).parent.parent / "lectures" / sys.argv[1]
src = Path(__file__).parent.parent / "src" / sys.argv[1]
total = len(re.findall(r"^===== page", (src / "slides.txt").read_text(), re.M))
meta = json.loads((lec / "lecture.json").read_text())
FIG = re.compile(r"\{\{figs? ([\d ]+)\|[^}]*\}\}")
cjk = lambda s: len(re.findall(r"[一-鿿]", re.sub(r"<[^>]+>", "", s)))
seen, bad, chars, supp, long_ = [], 0, 0, 0, []
for slug, _ in meta["nav"]:
    t = (lec / "content" / f"{slug}.html").read_text()
    chars += cjk(t) + cjk(meta["pages"][slug]["title"] + meta["pages"][slug]["lede"])
    supp += t.count('<aside class="supp">')
    if 'class="note' in t:
        bad += 1; print(slug, "has an old note box")
    parts = FIG.split(re.sub(r'<aside class="supp">.*?</aside>', "", t, flags=re.S))
    for nums, after in zip(parts[1::2], parts[2::2]):
        seen += [int(x) for x in nums.split()]
        n = len([s for s in re.split(r"[。！？]", re.sub(r"<[^>]+>", "", after.split("</section>")[0])) if cjk(s) > 3])
        if n > 4: long_.append(f"{nums.strip()}({n})")
        if n == 0: bad += 1; print(slug, "no text under slide", nums)
dup = sorted({n for n in seen if seen.count(n) > 1})
order = [b for a, b in zip(seen, seen[1:]) if b < a]
limit = 230 * len(seen) + 1000
print(f"slides {total}, shown {len(seen)}, not shown: {[n for n in range(1, total + 1) if n not in seen]}")
print("shown twice:", dup, "| out of order:", order, "| more than 4 sentences:", " ".join(long_) or "none")
print(f"supplement boxes {supp}, characters {chars}, limit {limit}")
sys.exit(1 if bad or dup or chars > limit else 0)
