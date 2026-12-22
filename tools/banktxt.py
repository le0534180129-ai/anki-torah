"""Read the question bank exactly as the add-on ships it: Anki import files (.txt, tab separated)
inside "מאגר השאלות.7z". Nothing is converted or rewritten; the viewer parses the same files
in the browser (site/assets/app.js, parseBank), and this module is its Python twin, used for the
folder tree, the question counts and the search index.

A bank file starts with Anki header lines ("#separator:tab", "#html:true", "#notetype column:1",
"#tags column:N") followed by rows: column 0 is the note type, then the fields, then the tags.
"""
from __future__ import annotations

import csv
import io
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVE = os.path.join(ROOT, "addons", "99900מאגרשאלות", "מאגר השאלות.7z")
TOP = "מאגר השאלות"          # the archive's top folder

# field index (0 = note type column) -> role, by note type
DEFAULT_ROLES = {1: "question", 2: "answer", 3: "source"}
CLOZE_ROLES = {1: "cloze", 2: "source"}
CLOZE08_ROLES = {1: "cloze", 2: "extra", 3: "source"}


def roles_for(notetype: str) -> dict:
    if notetype.startswith("08 השלם את החסר"):
        return CLOZE08_ROLES
    if notetype == "Anki-Daf-cloze":
        return CLOZE_ROLES
    return DEFAULT_ROLES


def tags_index(headers: list) -> int | None:
    # "#tags column:N" is 1-based; the bank's importer adds 1 for the note type column,
    # so the 0-based index of the tags is exactly N.
    for h in headers:
        m = re.match(r"#tags column:(\d+)", h.strip())
        if m:
            return int(m.group(1))
    return None


def parse(text: str):
    """-> (headers, rows). Header lines are the leading lines that start with "#"."""
    if text.startswith("\ufeff"):
        text = text[1:]
    headers = []
    pos = 0
    while text.startswith("#", pos):
        end = text.find("\n", pos)
        end = len(text) if end < 0 else end + 1
        headers.append(text[pos:end].rstrip("\r\n"))
        pos = end
    rows = [r for r in csv.reader(io.StringIO(text[pos:], newline=""), delimiter="\t") if r]
    return headers, rows


def read(path: str):
    with open(path, encoding="utf-8", newline="") as f:
        return parse(f.read())


def is_bank_file(name: str) -> bool:
    return name.endswith(".txt") and name != "read_me.txt"


# ---------------------------------------------------------------- names
_PREFIX = re.compile(r"^\d+")


def display_name(raw: str) -> str:
    """Folder/file names in the bank carry sort prefixes and markers: "01ברכות", "a%b", "x$"."""
    name = raw[:-4] if raw.endswith(".txt") else raw
    name = name.rstrip("$").replace("%", " ").replace("_", " ")
    stripped = _PREFIX.sub("", name).strip()
    return stripped or name.strip()


# ---------------------------------------------------------------- the archive
def _seven_zip() -> str | None:
    for exe in ("7z", "7za", "7zz"):
        if shutil.which(exe):
            return shutil.which(exe)
    for p in (r"C:\Program Files\7-Zip\7z.exe", r"C:\Program Files (x86)\7-Zip\7z.exe"):
        if os.path.exists(p):
            return p
    return None


def extract(dest: str, archive: str = ARCHIVE) -> str:
    """Unpack the archive into dest (unchanged bytes) and return the bank folder inside it."""
    os.makedirs(dest, exist_ok=True)
    exe = _seven_zip()
    if exe:
        subprocess.run([exe, "x", "-y", "-bso0", "-bsp0", f"-o{dest}", archive], check=True)
    else:
        try:
            import py7zr
        except ImportError:
            sys.exit("Need 7-Zip (7z) or the py7zr package (pip install py7zr) to unpack the bank.")
        with py7zr.SevenZipFile(archive) as z:
            z.extractall(dest)
    bank = os.path.join(dest, TOP)
    return bank if os.path.isdir(bank) else dest
