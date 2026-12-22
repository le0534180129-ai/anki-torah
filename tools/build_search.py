"""Full-text search index for the online viewer.

Every question gets a global number: its position when the tree in index.json is walked in
order (the viewer walks it the same way). Words are normalized (no niqqud, cantillation,
quote marks or final-letter forms) and also indexed without one or two leading Hebrew
prefix letters (ו ה ב ל מ ש כ), so "והשמש" is found by "שמש".

Output: data/search/<shard>.json, one shard per first two letters of a word (hex code
points in the file name), each {word: "delta-encoded question numbers in base 36"}.
The browser loads only the shards of the words being searched.
"""
import html
import json
import os
import re
from collections import defaultdict

FINALS = str.maketrans("ךםןףץ", "כמנפצ")
PREFIXES = "והבלמשכ"
_TAGS = re.compile(r"<[^>]+>")
_CLOZE = re.compile(r"\{\{c\d+::(.*?)(?:::.*?)?\}\}", re.S)
_MARKS = re.compile(r"[\u0591-\u05C7\"'׳״`]")
_WORD = re.compile(r"[\u05D0-\u05EAa-z0-9]+")
MAX_DF = 12000          # words in more questions than this are too common to help (של, את, האם…)


def normalize_text(s: str) -> str:
    s = _CLOZE.sub(r"\1", s)
    s = _TAGS.sub(" ", s)
    s = html.unescape(s)
    s = _MARKS.sub("", s).lower().translate(FINALS)
    return s


def words_of(s: str) -> set:
    out = set()
    for w in _WORD.findall(normalize_text(s)):
        if len(w) < 2:
            continue
        out.add(w)
        # strip up to two leading prefix letters, keeping at least 3 letters
        for k in (1, 2):
            if len(w) - k >= 3 and all(c in PREFIXES for c in w[:k]):
                out.add(w[k:])
    return out


def shard_name(word: str) -> str:
    return "".join(f"{ord(c):04x}" for c in word[:2])


def _b36(n: int) -> str:
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    s = ""
    while True:
        n, r = divmod(n, 36)
        s = digits[r] + s
        if n == 0:
            return s


def build(bank: str, files_in_order: list, out_dir: str) -> dict:
    """files_in_order: bank-relative .txt paths in tree order. Returns stats."""
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import banktxt

    postings = defaultdict(list)
    qn = 0
    for i, rel in enumerate(files_in_order):
        headers, rows = banktxt.read(os.path.join(bank, rel))
        tix = banktxt.tags_index(headers)
        for r in rows:
            text = " ".join(v for j, v in enumerate(r) if j >= 1 and j != tix and v)
            for w in words_of(text):
                postings[w].append(qn)
            qn += 1
        if (i + 1) % 2000 == 0:
            print(f"  search: {i + 1} files", flush=True)

    shards = defaultdict(dict)
    dropped = []
    for w, ids in postings.items():
        if len(ids) > MAX_DF:
            dropped.append(w)
            continue
        prev, deltas = 0, []
        for n in ids:
            deltas.append(_b36(n - prev))
            prev = n
        shards[shard_name(w)][w] = ",".join(deltas)

    os.makedirs(out_dir, exist_ok=True)
    total = 0
    for name, d in shards.items():
        p = os.path.join(out_dir, name + ".json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
        total += os.path.getsize(p)
    return {"questions": qn, "words": len(postings), "common": sorted(dropped),
            "shards": len(shards), "bytes": total}
