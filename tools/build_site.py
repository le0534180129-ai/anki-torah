"""Build the online viewer for the question bank, straight from the original bank files.

    python tools/build_site.py --out _site                     # full site (used by GitHub Actions)
    python tools/build_site.py --out _site --bank <folder>     # use an already unpacked bank
    python tools/build_site.py --out _site --data-only         # only <out>/data and <out>/bank

Unpacks addons/99900מאגרשאלות/מאגר השאלות.7z into <out>/bank (byte for byte, nothing is
converted), then writes data/index.json: the folder tree with display names, question counts
and the path of every bank file. The viewer fetches the bank's .txt files themselves on demand.
"""
import argparse
import json
import os
import re
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import banktxt  # noqa: E402

ROOT = banktxt.ROOT
SITE = os.path.join(ROOT, "site")

GEMATRIA = dict(zip("אבגדהוזחטיכלמנסעפצקרשת",
                    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400]))


def _num(part: str):
    """Hebrew numeral ("קס", "טו", "יא") -> int, else None. Gershayim/quotes are ignored."""
    p = part.replace('"', "").replace("'", "").replace("״", "").replace("׳", "")
    if 0 < len(p) <= 4 and all(c in GEMATRIA for c in p):
        return sum(GEMATRIA[c] for c in p)
    if p.isdigit():
        return int(p)
    return None


def sort_key(raw: str):
    """By value, so ט (9) < י (10) < טו (15); plain alphabetical order would put טו before י.
    Folder sort prefixes ("01ברכות") sort numerically too."""
    name = re.sub(r"\.txt$", "", raw)
    m = re.match(r"^(\d+)(.*)$", name)
    if m:
        return (0, int(m.group(1)), m.group(2))
    parts = name.split("_")
    key = []
    for part in parts:
        n = _num(part) if len(parts) > 1 else None
        key.append((1, n, "") if n is not None else (0, 0, part))
    return (1, 0, "", key)


# top-level subjects in study order (as in the add-on's menu), others after them
TOP_ORDER = ["שס", "משניות", "תלמוד ירושלמי", "שו''ע", "משנה ברורה", "עניינים", "על התורה"]


def build_tree(base: str, counts: dict, rel: str = ""):
    nodes = []
    total = 0
    here = os.path.join(base, rel)
    entries = sorted(os.listdir(here), key=sort_key)
    if not rel:
        entries.sort(key=lambda e: TOP_ORDER.index(e) if e in TOP_ORDER else len(TOP_ORDER))
    for e in entries:
        p = os.path.join(here, e)
        r = f"{rel}/{e}" if rel else e
        if os.path.isdir(p):
            if not rel and e == "media":
                continue
            kids, c = build_tree(base, counts, r)
            if kids:
                nodes.append({"n": banktxt.display_name(e), "c": c, "k": kids})
                total += c
        elif banktxt.is_bank_file(e):
            c = len(banktxt.read(p)[1])
            counts[r] = c
            nodes.append({"n": banktxt.display_name(e), "c": c, "p": r})
            total += c
    return nodes, total


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--bank", help="an unpacked bank folder (default: unpack the add-on's archive)")
    ap.add_argument("--data-only", action="store_true", help="do not copy site/ into <out>")
    ap.add_argument("--no-search", action="store_true", help="skip the full-text search index")
    a = ap.parse_args()
    t = time.time()
    out = os.path.abspath(a.out)
    if not a.data_only:
        if os.path.exists(out):
            shutil.rmtree(out)
        shutil.copytree(SITE, out)
    os.makedirs(out, exist_ok=True)
    bank = os.path.join(out, "bank")
    if a.bank:
        if not a.data_only:
            shutil.copytree(a.bank, bank)
        else:
            bank = os.path.abspath(a.bank)
    elif not os.path.isdir(bank):
        tmp = os.path.join(out, "_unpacked")
        os.replace(banktxt.extract(tmp), bank)
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"bank: {bank} ({time.time() - t:.0f}s)", flush=True)

    counts = {}
    tree, total = build_tree(bank, counts)
    os.makedirs(os.path.join(out, "data"), exist_ok=True)
    index = {"generated": time.strftime("%Y-%m-%d"), "notes": len(counts), "questions": total, "tree": tree}
    if not a.no_search:
        from build_search import build as build_search

        def walk(nodes):
            for n in nodes:
                if "k" in n:
                    yield from walk(n["k"])
                else:
                    yield n["p"]
        stats = build_search(bank, list(walk(tree)), os.path.join(out, "data", "search"))
        index["search"] = {"common": stats.pop("common")}
        print("search:", stats, "common words:", len(index["search"]["common"]), flush=True)
    with open(os.path.join(out, "data", "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, separators=(",", ":"))
    size = os.path.getsize(os.path.join(out, "data", "index.json"))
    print(f"files={len(counts)} questions={total} index={size / 1e6:.2f}MB secs={time.time() - t:.0f}")


if __name__ == "__main__":
    main()
