#!/usr/bin/env python3
"""Base classes as printed prose (phynics/cast-iron#540): the compare of the class features of a `kind = "class"` entry against print.

A companion of `feature-prose-540.py` and `feature-prose-540-class-options.py`, which it loads. This first step is a REPORT: it writes no entry and no
file. It reads each base class of a book the way the archetype pass reads an archetype, so that the verdicts and holds can be counted before a
writer is built (the pilot on the seven Advanced Player's Guide classes, phynics/cast-iron#540).

What is read
------------
- The **region** of a class is its feature heads: the lines from the first `####` head to the next `###` heading (the class table, the spells-known
  table, the alternate capstones and the archetypes are outside it and stay as they are). No head, no anchor and no key moves: only the text under a
  head is compared. Each `####` head is read as the bold name of a feature (`headings_as_names` of the class-option script).
- The **window** of print is the section "Class Features" of the class: from that title to the next title that is not the title of a table.
  A class table is set in the middle of the text in print, and a table title does not end the window.
- A feature has its **level** from the class table (`class_table_levels` of the archetype script), which is what a class feature's trades point at.

Usage
-----
    feature-prose-540-classes.py --self-test
    feature-prose-540-classes.py [CORPUS] --compare --book ID [--classes alchemist,cavalier] --books DIR --cache DIR
"""

from __future__ import annotations

import argparse
import dataclasses
import difflib
import importlib.util
import os
import re
import subprocess
import sys
import tomllib
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


co = _load("feature_prose_540_class_options", "feature-prose-540-class-options.py")
fp = co.fp


def load_manifest() -> dict:
    """The data manifest of the class chapters (`class-chapters-540.toml`)."""
    return tomllib.loads((HERE / "class-chapters-540.toml").read_text(encoding="utf-8"))


MANIFEST = load_manifest()


def feature_region(body: str) -> tuple[int, int] | None:
    """(first line, end line) of the class features of a base-class body: from the first `####` head to the next `###` or higher heading."""
    lines = body.split("\n")
    first = next((i for i, ln in enumerate(lines) if ln.startswith("#### ")), None)
    if first is None:
        return None
    end = next((i for i in range(first, len(lines)) if re.match(r"^#{1,3} ", lines[i])), len(lines))
    return first, end


# The size of a class title in print (the Core Rulebook and the Advanced Player's Guide set 38 and more, Ultimate Magic and Ultimate Combat 33, Ultimate Intrigue and
# Ultimate Wilderness 39): a title of this size ends the window and the gap of the class before it. A box title is 24 or less, a subsection title 18.
CLASS_TITLE_SIZE = 33


def is_table_title(text: str) -> bool:
    """The title of a class table ("Table 1-1: Magus"); the text layer of Ultimate Intrigue loses the drop cap of the first letter ("able 1-1: Vigilante")."""
    return bool(re.match(r"\s*t?able\s+\d", text, re.I))


# The cells of the header of a class table that the text layer sets as paragraphs of their own (Ultimate Magic: " Base", " Attack Fort Ref Will", "Level Bonus Save Save Save
# Special"); a paragraph of header words only is no text.
HEADER_WORDS = {"base", "attack", "bonus", "fort", "ref", "reflex", "will", "level", "save", "special", "spells", "per", "day", "known"}


def is_header_fragment(text: str) -> bool:
    toks = re.findall(r"[A-Za-z]+", text)
    return bool(toks) and all(t.lower() in HEADER_WORDS for t in toks) and not re.search(r"[.,;:]", text) and len(re.findall(r"\S+", text)) == len(toks)


NUMERIC = re.compile(r"^(?:[+\-\u2013\u2014]?\d+(?:/[+\-\u2013\u2014]?\d+)*(?:st|nd|rd|th)?|[\u2014\u2013-]|\+\d+)[,.]?$")


def is_table_para(text: str) -> bool:
    """A paragraph that is the cells of a class table: most of its words are numbers, dashes or ordinals, or it is the header row of the table (Fort, Ref and
    Will saves). Print sets the class table in the middle of the text and the reader makes paragraphs of the cells."""
    toks = text.split()
    if len(toks) >= 4 and re.search(r"\bFort\b.*\bRef(?:lex)?\b.*\bWill\b", text):
        return True
    if re.search(r"\d\s*\+\s*\d+\s+per\s+\w+|\bper\s+\d+\s+levels?\b", text):
        return False                                      # "1 + 1 per 3 levels": a progression in a sentence, not cells
    if re.fullmatch(r"\s*(?:spells|extracts|formulae)\s+(?:per\s+day|known)\s*", text, re.I):
        return True                                       # the title of the spell columns of a class table
    if len(toks) >= 3 and all(NUMERIC.match(x) for x in toks):
        return True                                       # "1st 2nd 3rd 4th": the ordinals over the columns
    return len(toks) >= 5 and sum(bool(NUMERIC.match(x)) for x in toks) / len(toks) >= 0.5


def end_index(blocks: list, win: list) -> int:
    """The place in `blocks` of the last block of the window. The window's last block may be a new one (two paragraphs that a table split are joined, or the cell of the
    table is cut off its start): then it is found by its first words, and by the blocks after it whose words it holds (Ultimate Intrigue: the Vigilante's Vengeance Strike).
    A block that is in no block of the page is an error (ValueError), not the start of the page."""
    if not win:
        return 0
    if win[-1] in blocks:
        return blocks.index(win[-1])
    norm = lambda b: " ".join(b.plain().split())
    text = norm(win[-1])
    head = text[:30]
    start = next((n for n, b in enumerate(blocks) if head and (head in norm(b) or (len(norm(b)) >= 12 and text.startswith(norm(b))))), None)
    if start is None:
        raise ValueError(f"the last block of the window is in no block of the page: {text[:60]!r}")       # a silent 0 would make the whole page the gap
    end = start
    while end + 1 < len(blocks) and blocks[end + 1].kind == "para" and norm(blocks[end + 1]) and norm(blocks[end + 1]) in text:
        end += 1
    return end


def section_behind(blocks: list, win: list, lacking: set[str]) -> list:
    """The sections that follow the class features in print under a title that is a head of the corpus (`lacking`): the title and its blocks up to the next
    title. The cells of a table in them are left out as in the window."""
    last = end_index(blocks, win)
    out: list = []
    on = False
    for b in blocks[last + 1:]:
        if b.kind == "title" and not is_table_title(b.plain()):
            on = fp.squash(b.plain()) in lacking
            if on:
                out.append(b)
            continue
        if on and not (b.kind == "para" and is_table_para(b.plain())):
            out.append(b)
    return out


def last_cell_end(toks: list[str]) -> int:
    """The index of the last token of the cells of a class table in a paragraph: the numbers that stand right after the "20th" of the last row; else the last
    numeric token. A number in the sentence after the table ("for 24 hours") is not the end of the cells."""
    last20 = max((n for n, x in enumerate(toks) if x == "20th"), default=-1)
    if last20 >= 0:
        j = last20 + 1
        while j < len(toks) and NUMERIC.match(toks[j]):
            j += 1
        return j - 1
    return max((n for n, x in enumerate(toks) if NUMERIC.match(x)), default=-1)


def prose_after_cells(text: str, tail: str = "") -> str:
    """The text of a sentence that shares a paragraph with the cells of a table: after the leading numbers ("6 6 6 6 due to encumbrance. At 5th level, ...") or
    after the last cell of a table ("... 6 6 6 4 \u2014 with the summoner. Effects that cause death ..."), when it holds a sentence (a full stop), else
    nothing (a row of a table with words in its cells)."""
    toks = text.split()
    cands = []
    i = 0
    while i < len(toks) and NUMERIC.match(toks[i]):
        i += 1
    if i > 0:
        cands.append(" ".join(toks[i:]))
    k = last_cell_end(toks)
    if 0 <= k < len(toks) - 1:
        cands.append(" ".join(toks[k + 1:]))
    for prose in cands:
        if tail and prose.lower().startswith(tail.lower() + " "):
            prose = prose[len(tail):].lstrip()              # the Special cell of the last row of the table stands between the cells and the sentence that goes on
        if len(prose.split()) >= 4 and re.search(r"[a-z]{3}[^.]*\.\s", prose + " ") and len(set(re.findall(r"\b(?:Fort|Ref|Will)\b", prose))) < 2:           # the header cells name two of the saves ("Fort Ref Will"); "Will saving throw" in a sentence is no header
            return prose
    return ""


TABLE_RUN = re.compile(r"^\s*(?:spells|extracts|formulae)\s+(?:per\s+day|known)|^\s*base\s+attack|^\s*level\s+(?:bonus|1st)|^\s*sacred\s+weapon\s+spells\s+per\s+day", re.I)


TABLE_ANY = re.compile(r"\bBase Attack\b|\b(?:Spells|Extracts|Formulae) (?:per Day|Known)\s+(?:\d|1st|[\u2014\u2013])")


def cut_runs(runs: list, offset: int) -> list:
    """The runs of a paragraph up to the character `offset` of its text."""
    out, seen = [], 0
    for txt, bold, it in runs:
        if seen + len(txt) <= offset:
            out.append((txt, bold, it))
        else:
            if offset > seen:
                out.append((txt[:offset - seen], bold, it))
            break
        seen += len(txt)
    return out


def runs_after(runs: list, offset: int) -> list:
    """The runs of a paragraph from the character `offset` of its text on."""
    out, seen = [], 0
    for txt, bold, it in runs:
        if seen + len(txt) > offset:
            out.append((txt[max(0, offset - seen):], bold, it))
        seen += len(txt)
    return out


def split_table_runs(b, tail: str = ""):
    """The paragraphs that stay of a paragraph that holds the header and the cells of a class table after its text ("Witch's Familiar (Ex): At 1st level, ...
    [bold] Spells per Day 0 3 1 -- ..."): the text before the first bold run that is a table header, and a sentence that follows the cells. When the header
    is not a run of its own ("... granted by the spirit Base Attack Fort Ref Will ..."), the text before the header's first word. None when the paragraph
    has no table header."""
    for n, (txt, bold, _it) in enumerate(b.runs):
        if n > 0 and bold and TABLE_RUN.match(txt):
            keep = [fp.Para("para", list(b.runs[:n]), b.page, b.col, 0)]
            rest = "".join(x[0] for x in b.runs[n:])
            prose = prose_after_cells(rest, tail)
            if prose:
                keep.append(fp.Para("para", [(prose, False, False)], b.page, b.col, 0))
            return keep
    text = "".join(x[0] for x in b.runs)
    m = TABLE_ANY.search(text)
    if m and m.start() > 0:
        keep = [fp.Para("para", cut_runs(list(b.runs), m.start()), b.page, b.col, 0)]
        prose = prose_after_cells(text[m.start():], tail)
        if prose:
            keep.append(fp.Para("para", [(prose, False, False)], b.page, b.col, 0))
        return keep
    return None


LEADING_CELLS = re.compile(r"^\s*(?:(?:[+\u2013-]?\d+(?:/[+\u2013-]?\d+)*(?:st|nd|rd|th)?|[\u2014\u2013])\s+){3,}")


def strip_leading_cells(b, tail: str = ""):
    """A paragraph that starts with the last cells of a class table ("+15/+10/+5 +12 +12 +6 Grand discovery Acid bomb*: When ...") without them (and without the
    Special cell of the last row), so that the head after them is the head of the paragraph. None when it does not start with cells."""
    if b.runs and b.runs[0][1] and TABLE_RUN.match(b.runs[0][0].strip()) and len(b.runs) > 1:
        return strip_leading_cells(fp.Para("para", list(b.runs[1:]), b.page, b.col, 0), tail) or fp.Para("para", list(b.runs[1:]), b.page, b.col, 0)      # the bold header of a table ("Spells per Day")
    text = "".join(x[0] for x in b.runs)
    m = LEADING_CELLS.match(text)
    if not m:
        # the Special cell of the last row alone in front of a head ("Final revelation Deaf: You cannot hear ...")
        if tail and text.lower().startswith(tail.lower() + " ") and text[len(tail) + 1:len(tail) + 2].isupper():
            m = re.match(r"", text)
            cut = len(tail) + 1
        else:
            return None
    else:
        cut = m.end()
    if m.end() == cut and tail and text[cut:].lower().startswith(tail.lower() + " "):
        cut += len(tail) + 1
    runs, seen = [], 0
    for txt, bold, it in b.runs:
        if seen + len(txt) <= cut:
            seen += len(txt)
            continue
        runs.append((txt[max(0, cut - seen):], bold, it))
        seen += len(txt)
    return fp.Para("para", runs, b.page, b.col, 0)


def table_tail(body: str) -> str:
    """The Special cell of the last row of the class table (the words that the text layer sets between the cells of the table and a sentence that the table
    broke): "Unholy champion"."""
    col, last = None, ""
    for ln in body.split("\n"):
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if col is None and ln.startswith("|Level|") and "Special" in cells:
            col = cells.index("Special")
        elif col is not None and re.match(r"\|\d+(?:st|nd|rd|th)\|", ln) and col < len(cells):
            last = cells[col]
            if ln.startswith("|20th|"):
                break                                        # the first table only (a spells-known table has no Special column)
    return last.split(",")[0].strip() if last and last != "\u2014" else ""


def table_last_cell(body: str) -> str:
    """The whole Special cell of the last row of the class table ("Mighty rage, Rage power"; `table_tail` is its first part)."""
    col, last = None, ""
    for ln in body.split("\n"):
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if col is None and ln.startswith("|Level|") and "Special" in cells:
            col = cells.index("Special")
        elif col is not None and re.match(r"\|\d+(?:st|nd|rd|th)\|", ln) and col < len(cells):
            last = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cells[col])
            if ln.startswith("|20th|"):
                break
    return "" if last == "\u2014" else last


# Tables that print sets in words under a title of their own inside the class features (the manifest's `[[word_table]]`): class entry -> specs, each with the token that
# stands for the table in the text until the table is written.
WORD_TABLES: dict[str, list[dict]] = {}              # filled where the manifest is read


def geometry_table(words: list[tuple[str, float, float]], spec: dict) -> list[list[str]] | None:
    """Read a rectangular table from positioned words, refusing partial or neighboring text.

    `words` are (token, x, y) triples from one PDF page. The manifest supplies a
    page-local region, row centers, column bounds, and a row tolerance. The
    caller must validate the returned dimensions and vocabulary before removing
    any of the table's words from feature prose.
    """
    x0, y0, x1, y1 = spec["region"]
    tolerance = float(spec["tolerance"])
    rows = [float(y) for y in spec["rows"]]
    cols = list(spec["columns"])
    if not rows or not cols or len(rows) != int(spec["expected_rows"]) or len(cols) != int(spec["expected_columns"]):
        return None
    grid: list[list[list[tuple[float, str]]]] = [[[] for _ in cols] for _ in rows]
    for token, x, y in words:
        if not (x0 <= x <= x1 and y0 <= y <= y1):
            continue
        ri = min(range(len(rows)), key=lambda i: abs(rows[i] - y))
        ci = next((i for i, bounds in enumerate(cols) if bounds[0] <= x <= bounds[1]), None)
        if abs(rows[ri] - y) > tolerance or ci is None:
            return None
        grid[ri][ci].append((x, token))
    if any(not cell for row in grid for cell in row):
        return None
    return [[" ".join(token for _, token in sorted(cell)) for cell in row] for row in grid]


def geometry_table_spans(words: list[tuple[str, float, float]], spec: dict) -> tuple[list[list[str]], set[int]] | None:
    """Return a checked table and indexes of its source words; leave adjacent prose untouched."""
    grid = geometry_table(words, spec)
    if grid is None:
        return None
    x0, y0, x1, y1 = spec["region"]
    tol = float(spec["tolerance"])
    rows, cols = [float(y) for y in spec["rows"]], list(spec["columns"])
    selected: set[int] = set()
    for n, (token, x, y) in enumerate(words):
        if x0 <= x <= x1 and y0 <= y <= y1:
            ri = min(range(len(rows)), key=lambda i: abs(rows[i] - y))
            ci = next((i for i, bounds in enumerate(cols) if bounds[0] <= x <= bounds[1]), None)
            if abs(rows[ri] - y) <= tol and ci is not None:
                selected.add(n)
    expected = int(spec["expected_rows"]) * int(spec["expected_columns"])
    occupied = sum(bool(cell) for row in grid for cell in row)
    if occupied != expected:
        return None
    return grid, selected


def poppler_words(pdf: Path, page: int) -> tuple[tuple[int, int], list[tuple[str, float, float]]]:
    """Read positioned words for one 1-based PDF page using Poppler's bbox XML."""
    result = subprocess.run(["pdftotext", "-bbox", "-f", str(page), "-l", str(page), str(pdf), "-"], check=True, capture_output=True, text=True)
    root = ET.fromstring(result.stdout)
    page_node = root.find(".//{*}page")
    if page_node is None:
        raise ValueError(f"Poppler returned no page {page}: {pdf}")
    words = [(node.text or "", float(node.attrib["xMin"]), float(node.attrib["yMin"])) for node in page_node.findall("{*}word")]
    return (round(float(page_node.attrib["width"])), round(float(page_node.attrib["height"]))), words


def validate_geometry(pdf: Path, spec: dict, expected: list[list[str]]) -> bool:
    """Validate a manifest-bounded table against expected cells; no cell is accepted on a near miss."""
    dimensions, words = poppler_words(pdf, int(spec["pdf_page"]))
    if dimensions != tuple(spec["page_dimensions"]):
        return False
    parsed = geometry_table(words, spec)
    normalize = lambda s: re.sub(r"[‐‑‒–—−]", "-", " ".join(s.split())).casefold()
    return parsed is not None and len(parsed) == len(expected) and all(
        len(got) == len(want) and all(normalize(a) == normalize(b) for a, b in zip(got, want))
        for got, want in zip(parsed, expected)
    )


def table_fragment_indexes(items: list[tuple[int, int, int, str, int]], spec: dict) -> set[int] | None:
    """Select whole text-layer boxes in a table band; reject every partial overlap."""
    x0, y0, x1, y1 = map(float, spec["region"])
    selected = set()
    for i, (top, left, _font, raw, width) in enumerate(items):
        y, x, right = top / 1.5, left / 1.5, (left + width) / 1.5
        if y1 < y or y < y0 or right < x0 or x > x1:
            continue
        if x < x0 or right > x1:
            return None
        if ''.join(value for value, _, _ in fp.runs_of(raw)).strip():
            selected.add(i)
    return selected


def monk_damage_page(book: fp.Book, pdf: Path, spec: dict, expected: list[list[str]]) -> fp.Book | None:
    """Return a per-call Book copy with only the verified Small/Large table fragments removed.

    Poppler word boxes prove every cell. The text-layer fragment boxes must contain exactly
    those words, lie wholly inside the table region, and have no partial horizontal overlap.
    A title, header, or adjacent prose therefore makes this pilot fail closed.
    """
    if not validate_geometry(pdf, spec, expected):
        return None
    _dims, words = poppler_words(pdf, int(spec["pdf_page"]))
    parsed = geometry_table(words, spec)
    if parsed is None:
        return None
    x0, y0, x1, y1 = map(float, spec["region"])
    page_items = book.pages.get(int(spec["pdf_page"]))
    if page_items is None:
        return None
    remove = verified_table_fragments(page_items, words, spec, expected)
    if remove is None:
        return None
    selected = [w for w in words if x0 <= w[1] <= x1 and y0 <= w[2] <= y1]
    if len(remove) != 18 or geometry_table(selected, spec) != parsed:
        return None
    pages = dict(book.pages)
    pages[int(spec["pdf_page"])] = [item for i, item in enumerate(page_items) if i not in remove]
    return dataclasses.replace(book, pages=pages)


def verified_table_fragments(items: list[tuple[int, int, int, str, int]], words: list[tuple[str, float, float]], spec: dict,
                             expected: list[list[str]]) -> set[int] | None:
    """Prove the XML layer's complete row sequence matches positioned PDF words, then select whole fragments."""
    x0, y0, x1, y1 = map(float, spec["region"])
    rows = [float(y) for y in spec["rows"]]
    if len(rows) != len(expected):
        return None
    bounds = [y0] + [(a + b) / 2 for a, b in zip(rows, rows[1:])] + [y1]
    normalize = lambda s: re.sub(r"\s+", "", re.sub(r"[‐‑‒–—−]", "-", re.sub(r"_([^_]+)_", r"\1", s))).casefold()
    selected: set[int] = set()
    for ri, (lo, hi) in enumerate(zip(bounds, bounds[1:])):
        raw_row = []
        for i, (top, left, _font, raw, width) in enumerate(items):
            y, x, right = top / 1.5, left / 1.5, (left + width) / 1.5
            if not (lo <= y < hi and y0 <= y <= y1 and x <= x1 and right >= x0):
                continue
            if x < x0 or right > x1 or i in selected:
                return None
            plain = ''.join(value for value, _, _ in fp.runs_of(raw))
            if plain.strip():
                selected.add(i)
                raw_row.append((y, x, plain))
        bbox_row = [(y, x, token) for token, x, y in words if x0 <= x <= x1 and lo <= y < hi]
        raw_text = ''.join(text for _, _, text in sorted(raw_row))
        bbox_text = ''.join(token for _, _, token in sorted(bbox_row, key=lambda item: (item[0], item[1])))
        if normalize(raw_text) != normalize(bbox_text):
            return None
    return selected


def unchained_monk_table_header_fragments(items: list[tuple[int, int, int, str, int]]) -> set[int] | None:
    """Select the residual Table 1–2 title and labels only when both prose joins remain at their audited XML coordinates.

    The checked table geometry removes its body cells. Poppler's XML places its title and column labels outside those
    row bands, where the paragraph assembler can join them to prose that continues around the table. Removing these
    exact source fragments lets the existing assembler join the printed continuations while leaving every prose run
    and its style untouched.
    """
    plain = lambda item: fp.squash(''.join(value for value, _, _ in fp.runs_of(item[3])))
    at: dict[tuple[int, int, str], list[int]] = {}
    for i, item in enumerate(items):
        at.setdefault((item[0], item[1], plain(item)), []).append(i)

    # These four feature boundaries and both continuation line sequences identify this one page layout. Coordinates
    # are in pdftohtml XML units; they are deliberately separate from the pdftotext bbox units used for table geometry.
    anchors = {
        (582, 108), (600, 108), (618, 108), (636, 108), (654, 108), (672, 108),
        (1032, 122), (1050, 108),
        (582, 468), (600, 468), (618, 468), (636, 468), (654, 468),
        (672, 482),
    }
    if any(sum(1 for item in items if (item[0], item[1]) == xy) != 1 for xy in anchors):
        return None
    heading_anchors = (
        (846, 108, "Small or Large Monk Natural Damage"),
        (1032, 122, "Evasion (Ex): At 2nd level, a monk can avoid damage from"),
        (672, 482, "Fast Movement (Ex): At 3rd level, a monk gains an"),
    )
    if any(len(at.get((top, left, fp.squash(text)), [])) != 1 for top, left, text in heading_anchors):
        return None

    # Table title and labels, including the right-hand half of Table 1–2. The prose rows are not candidates here.
    labels = (
        (108, 108, "Table 1–2: Monk"),
        (133, 152, "Base"),
        (151, 152, "Attack"), (151, 252, "Fort"), (151, 293, "Ref"), (151, 332, "Will"),
        (151, 616, "Unarmed"), (151, 694, "AC"), (151, 753, "Fast"),
        (169, 108, "Level Bonus"), (169, 250, "Save Save Save"), (169, 380, "Special"),
        (169, 618, "Damage"), (169, 684, "Bonus"), (169, 735, "Movement"),
    )
    found: set[int] = set()
    for top, left, text in labels:
        indexes = at.get((top, left, fp.squash(text)), [])
        if len(indexes) != 1:
            return None
        found.add(indexes[0])
    return found


def core_monk_table_header_fragments(items: list[tuple[int, int, int, str, int]]) -> set[int] | None:
    """Select the residual Table 3–10 title, labels, footnote, and table-band blanks on Core Rulebook p. 58.

    The checked table geometry removes Table 3–10's 20 data rows. Poppler's XML places the table title,
    column headers, footnote, and wrapped-row column whitespace outside those row matches, which would
    otherwise block `Flurry of Blows` and `Unarmed Strike` from joining across the page/column breaks.
    """
    plain = lambda item: fp.squash(''.join(value for value, _, _ in fp.runs_of(item[3])))
    at: dict[tuple[int, int, str], list[int]] = {}
    for i, item in enumerate(items):
        at.setdefault((item[0], item[1], plain(item)), []).append(i)

    anchors = {
        (708, 108), (762, 122), (1050, 108),
        (708, 468), (844, 482), (1032, 482),
    }
    if any(sum(1 for item in items if (item[0], item[1]) == xy) != 1 for xy in anchors):
        return None
    heading_anchors = (
        (708, 108, "weapons cannot use such weapons as part of a f lurry of"),
        (762, 122, "Unarmed Strike"),
        (1050, 108, "strikes than a normal person would, as shown above on"),
        (708, 468, "Table 3–10. The unarmed damage values listed on Table"),
        (844, 482, "Small or Large Monk Unarmed Damage"),
        (1032, 482, "Bonus Feat:"),
    )
    if any(len(at.get((top, left, fp.squash(text)), [])) != 1 for top, left, text in heading_anchors):
        return None

    labels = (
        (108, 122, "Table 3–10: Monk"),
        (133, 133, "Base"),
        (151, 166, "Attack"),
        (151, 216, "Fort Ref Will"),
        (151, 492, "Flurry of Blows"),
        (151, 614, "Unarmed"),
        (151, 682, "AC"),
        (151, 730, "Fast"),
        (169, 122, "Level Bonus Save Save Save Special"),
        (169, 492, "Attack"),
        (169, 527, "Bonus"),
        (169, 613, "Damage* Bonus Movement"),
        (673, 122, "*The value shown is for Medium monks. See below for Small or Large monk damage."),
    )
    found: set[int] = set()
    for top, left, text in labels:
        indexes = at.get((top, left, fp.squash(text)), [])
        if len(indexes) != 1:
            return None
        found.add(indexes[0])
    # Include whitespace-only spacer fragments inside the Table 3–10 box (wrapped Special rows and header alignment)
    # so `read_blocks` joins the split sentences around the table cleanly.
    for i, item in enumerate(items):
        if 108 <= item[0] <= 673 and 120 <= item[1] <= 770 and not plain(item):
            found.add(i)
    return found


def verified_monk_main_fragments(book: fp.Book, pdf: Path, spec: dict, expected: list[list[str]]) -> set[int] | None:
    """Return main-table XML indexes only when positioned cells and full XML rows agree."""
    dimensions, words = poppler_words(pdf, int(spec["pdf_page"]))
    if dimensions != tuple(spec["page_dimensions"]):
        return None
    normalize = lambda s: re.sub(r"\s+", "", re.sub(r"[‐‑‒–—−]", "-", re.sub(r"_([^_]+)_", r"\1", s))).casefold()
    rows = [float(y) for y in spec["rows"]]
    bounds = [float(spec["region"][1])] + [(a + b) / 2 for a, b in zip(rows, rows[1:])] + [float(spec["region"][3])]
    actual_rows = []
    for ri in range(len(rows)):
        cells = []
        for x0, x1 in spec["columns"]:
            cell = [(y, x, token) for token, x, y in words if token.strip() and x0 <= x < x1 and bounds[ri] <= y < bounds[ri + 1]]
            cells.append(" ".join(token for _, _, token in sorted(cell)))
        actual_rows.append(cells)
    if len(actual_rows) != len(expected) or any(
        len(got) != len(want) or any(normalize(a) != normalize(b) for a, b in zip(got, want))
        for got, want in zip(actual_rows, expected)
    ):
        return None
    items = book.pages.get(int(spec["pdf_page"]))
    if items is None:
        return None
    selected = verified_table_fragments(items, words, spec, expected)
    return selected


def monk_main_page(book: fp.Book, pdf: Path, spec: dict, expected: list[list[str]]) -> tuple[fp.Book, set[int]] | None:
    """Return a per-call Book copy with only fully verified main-table body fragments removed."""
    selected = verified_monk_main_fragments(book, pdf, spec, expected)
    if selected is None:
        return None
    page = int(spec["pdf_page"])
    pages = dict(book.pages)
    pages[page] = [item for i, item in enumerate(book.pages[page]) if i not in selected]
    return dataclasses.replace(book, pages=pages), selected


def ordered_page_anchors(text: str, anchors: list[str]) -> list[int] | None:
    """Find each boundary regex exactly once and in order, or fail closed."""
    positions = []
    for anchor in anchors:
        hits = [m.start() for m in re.finditer(anchor, text, re.I | re.M)]
        if len(hits) != 1:
            return None
        positions.append(hits[0])
    return positions if positions == sorted(positions) else None


def run_geometry_audit(args) -> int:
    """Read-only comparison of the Monk table regions against its checked-in class table."""
    corpus = Path(args.corpus).resolve()
    pdf = fp.find_pdf(Path(args.books), fp.publication_title(corpus, "core-rulebook"))
    if not pdf:
        raise SystemExit("no copy of core-rulebook under --books")
    specs = [x for x in MANIFEST.get("geometry_table", []) if x["class"] == "ref/class/monk"]
    if len(specs) != 2:
        raise SystemExit("geometry audit requires both Monk page regions")
    entry = next((e for e in co.load_entries(corpus, "class", "core-rulebook") if e.id == "ref/class/monk"), None)
    if entry is None:
        raise SystemExit("Core Rulebook Monk entry not found")
    table = []
    for line in entry.body.splitlines():
        if line.startswith("|1st|"):
            table.append([re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", c.strip()) for c in line.strip("|").split("|")])
        elif table and line.startswith("|") and re.match(r"\|\d+(?:st|nd|rd|th)\|", line):
            table.append([re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", c.strip()) for c in line.strip("|").split("|")])
            if line.startswith("|20th|"):
                break
    failures = []
    held_rows = []
    verified_rows = 0
    def normalize(cell: str) -> str:
        # Strip Markdown emphasis and layout whitespace, preserving numeric signs and separators.
        cell = re.sub(r"_([^_]+)_", r"\1", cell)
        return re.sub(r"\s+", "", re.sub(r"[‐‑‒–—−]", "-", cell)).casefold()
    spec = specs[0]
    dims, words = poppler_words(pdf, spec["pdf_page"])
    main_remove = None
    if dims != tuple(spec["page_dimensions"]) or len(table) != len(spec["rows"]):
        failures.append("class table dimensions or row count differ")
    else:
        ys = [float(y) for y in spec["rows"]]
        bounds = [float(spec["region"][1])] + [(a+b)/2 for a,b in zip(ys, ys[1:])] + [float(spec["region"][3])]
        for ri, expected in enumerate(table):
            actual = []
            for x0, x1 in spec["columns"]:
                cell = [(y, x, t) for t,x,y in words if t.strip() and x0 <= x < x1 and bounds[ri] <= y < bounds[ri+1]]
                actual.append(" ".join(t for _,_,t in sorted(cell)))
            if len(expected) != len(actual) or any(normalize(a) != normalize(b) for a,b in zip(actual, expected)):
                held_rows.append(ri + 1)
            else:
                verified_rows += 1
        bk = fp.load_book(fp.book_xml(pdf, Path(args.cache or "/tmp/cast-iron-geometry-cache")))
        page_items = bk.pages.get(int(spec["pdf_page"]))
        main_remove = verified_monk_main_fragments(bk, pdf, spec, table)
        if page_items is None or main_remove is None:
            failures.append("Table 3–10 raw XML fragments do not match the complete positioned row sequence")
    damage = specs[1]
    damage_table = []
    in_damage = False
    for line in entry.body.splitlines():
        if line.startswith("#### Unarmed Strike"):
            in_damage = True
        elif in_damage and line.startswith("#### "):
            break
        elif in_damage and re.match(r"\|\d", line):
            damage_table.append([c.strip() for c in line.strip("|").split("|")])
    expected_damage = damage_table[1:] if damage_table and damage_table[0][0].casefold() == "level" else damage_table
    if not validate_geometry(pdf, damage, expected_damage):
        failures.append("Small/Large damage table geometry or cells differ")
    else:
        bk = fp.load_book(fp.book_xml(pdf, Path(args.cache or "/tmp/cast-iron-geometry-cache")))
        filtered = monk_damage_page(bk, pdf, damage, expected_damage)
        page_items = bk.pages.get(int(damage["pdf_page"]), [])
        _dims, damage_words = poppler_words(pdf, int(damage["pdf_page"]))
        selected = verified_table_fragments(page_items, damage_words, damage, expected_damage)
        remaining = filtered.pages.get(int(damage["pdf_page"]), []) if filtered else []
        expected_remaining = [item for i, item in enumerate(page_items) if selected is not None and i not in selected]
        before_text = [''.join(v for v, _, _ in fp.runs_of(item[3])).strip() for item in page_items]
        after_text = [''.join(v for v, _, _ in fp.runs_of(item[3])).strip() for item in remaining]
        raw_anchors = ["Table 3–10: Monk", "Unarmed Strike", "Small or Large Monk Unarmed Damage", "Bonus Feat:"]
        for anchor in raw_anchors:
            if before_text.count(anchor) != 1 or after_text.count(anchor) != 1:
                failures.append("a unique feature heading/boundary anchor was not retained: " + anchor)
        main_result = monk_main_page(bk, pdf, spec, table) if main_remove is not None else None
        main_count = len(main_remove) if main_remove is not None else 0
        if filtered is None or selected is None or len(selected) != 18:
            failures.append("body-fragment removal could not prove the exact 18-fragment table boundary")
        elif remaining != expected_remaining:
            failures.append("damage-table removal changed retained raw XML, coordinates, or fragment order")
        if main_result is None:
            failures.append("main-table body removal could not prove the complete 20-row boundary")
        elif main_result[0].pages[int(spec["pdf_page"])] != [item for i, item in enumerate(page_items) if i not in main_remove]:
            failures.append("main-table removal changed retained raw XML, coordinates, or fragment order")
        if core_monk_table_header_fragments(page_items) is None:
            failures.append("Table 3–10 header/footnote anchors or labels were ambiguous")
    # Anchors prove both the heading and neighboring prose remain present in the source page.
    page_text = subprocess.run(["pdftotext", "-f", "59", "-l", "59", str(pdf), "-"], check=True, capture_output=True, text=True).stdout
    boundary_anchors = [r"^Table 3–10: Monk$", r"^Unarmed Strike:", r"^Small or Large Monk Unarmed Damage$", r"^Bonus Feat:"]
    if ordered_page_anchors(page_text, boundary_anchors) is None:
        failures.append("page boundary anchors are missing, duplicated, or out of order")
    if failures:
        for failure in failures:
            print("hold: " + failure)
        return 1
    if held_rows:
        print(f"hold: {verified_rows}/{spec['expected_rows']} Table 3–10 rows match; differing rows: " + ", ".join(map(str, held_rows)))
        return 1
    print(f"geometry audit: {verified_rows}/{spec['expected_rows']} Table 3–10 rows and all {damage['expected_rows']} Small/Large damage rows match the checked-in Monk entry")
    print(f"main-table pilot: removed exactly {main_count} verified body fragments; damage-table pilot: removed exactly 18 verified body fragments; adjacent prose and every non-table fragment retained")
    return 0


def run_unchained_monk_geometry_audit(args) -> int:
    """Fail-closed geometry and raw-fragment audit for Pathfinder Unchained p. 15."""
    corpus = Path(args.corpus).resolve()
    pdf = fp.find_pdf(Path(args.books), fp.publication_title(corpus, "pathfinder-unchained"))
    if not pdf:
        raise SystemExit("no copy of pathfinder-unchained under --books")
    specs = [x for x in MANIFEST.get("geometry_table", []) if x["class"] == "ref/class/unchained-monk"]
    if len(specs) != 2:
        raise SystemExit("Unchained Monk geometry audit requires both page regions")
    entry = next((e for e in co.load_entries(corpus, "class", "pathfinder-unchained") if e.id == "ref/class/unchained-monk"), None)
    if entry is None:
        raise SystemExit("Unchained Monk entry not found")
    main, damage = sorted(specs, key=lambda s: s["region"][1])
    rows, active = [], False
    for line in entry.body.splitlines():
        if line.startswith("|1st|"):
            active = True
        if active and re.match(r"\|\d+(?:st|nd|rd|th)\|", line):
            rows.append([re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", c.strip()) for c in line.strip("|").split("|")])
            if line.startswith("|20th|"):
                break
    failures = []
    if len(rows) != int(main["expected_rows"]):
        failures.append("main table row count differs")
        main_fragments = None
    else:
        book = fp.load_book(fp.book_xml(pdf, Path(args.cache or "/tmp/cast-iron-geometry-cache")))
        main_fragments = verified_monk_main_fragments(book, pdf, main, rows)
        if main_fragments is None:
            failures.append("Table 1–2 positioned cells or raw XML rows differ from the corpus")
    small_table = next((w for w in WORD_TABLES.get(entry.id, []) if w["title"] == "Small or Large Monk Natural Damage"), None)
    if small_table is None or not validate_geometry(pdf, damage, small_table["rows"]):
        failures.append("Small/Large table geometry or cells differ")
        damage_fragments = None
    else:
        book = fp.load_book(fp.book_xml(pdf, Path(args.cache or "/tmp/cast-iron-geometry-cache")))
        _dims, words = poppler_words(pdf, int(damage["pdf_page"]))
        damage_fragments = verified_table_fragments(book.pages.get(int(damage["pdf_page"]), []), words, damage, small_table["rows"])
        if damage_fragments is None or len(damage_fragments) != 18:
            failures.append("Small/Large raw XML fragments do not match the six complete rows")
    page = int(main["pdf_page"])
    book = fp.load_book(fp.book_xml(pdf, Path(args.cache or "/tmp/cast-iron-geometry-cache")))
    page_items = book.pages.get(page, [])
    before = [''.join(v for v, _, _ in fp.runs_of(item[3])).strip() for item in page_items]
    anchors = ["Table 1–2: Monk", "Small or Large Monk Natural Damage", "Evasion (Ex): At 2nd level, a monk can avoid damage from"]
    bad_anchors = [anchor for anchor in anchors if before.count(anchor) != 1]
    if bad_anchors:
        failures.append("a unique table or adjacent feature anchor is missing: " + ", ".join(f"{a} ({before.count(a)})" for a in bad_anchors))
    if main_fragments is not None and damage_fragments is not None:
        removed = main_fragments | damage_fragments
        expected_remaining = [item for i, item in enumerate(page_items) if i not in removed]
        pages = dict(book.pages)
        pages[page] = expected_remaining
        filtered = dataclasses.replace(book, pages=pages)
        remaining = filtered.pages[page]
        after = [''.join(v for v, _, _ in fp.runs_of(item[3])).strip() for item in remaining]
        if any(after.count(anchor) != 1 for anchor in anchors):
            failures.append("table filtering did not retain every adjacent anchor")
        if remaining != expected_remaining:
            failures.append("filtered raw XML changed retained fragments")
    if failures:
        for failure in failures:
            print("hold: " + failure)
        return 1
    print("geometry audit: 20/20 Table 1–2 rows and 6/6 Small/Large rows match the checked-in Unchained Monk entry")
    print("raw XML audit: selected complete table fragments; adjacent anchors retained")
    return 0


def word_table_words(spec: dict) -> list[str]:
    """The words of a word table in the order of the text layer: the header, the cells row by row."""
    cells = list(spec.get("layer_header", spec.get("header", []))) + [c for row in spec["rows"] for c in row]       # `layer_header`: the header words as the layer reads them ("Damage Damage Level (Small) (Large)")
    return " ".join(cells).split()


def word_table_md(spec: dict) -> str:
    """The table as Markdown (ruling 62) or as a list (ruling 45)."""
    if spec["kind"] == "list":
        return "\n".join(f"- {row[0]}" for row in spec["rows"])
    out = ["|" + "|".join(spec["header"]) + "|", "|" + "|".join(" --- " for _ in spec["header"]) + "|"]
    return "\n".join(out + ["|" + "|".join(row) + "|" for row in spec["rows"]])


def with_word_tables(class_id: str, text: str) -> str:
    """The text with the token of each word table of the class replaced by the table."""
    for spec in WORD_TABLES.get(class_id, []):
        text = text.replace(spec["token"] + ".", word_table_md(spec))
    return text


def cut_word_table(b, spec: dict):
    """(the runs of the paragraph without the words of the table at its start and without the words of the class table that the layout runs behind them (`after`), the words
    of the table that the layout set in the next paragraph: the last row of a table that a page or column ends); None when the printed words are not the table's (the check
    that the typed table is print's)."""
    toks = [(m.group(0), m.end()) for m in re.finditer(r"\S+", b.plain())]
    want = word_table_words(spec)
    if len(toks) < len(want):
        if toks and [t for t, _ in toks] == want[:len(toks)]:
            return [], want[len(toks):] + spec.get("after", "").split()                  # the table goes on in the next paragraph
        return None
    if [t for t, _ in toks[:len(want)]] != want:
        return None
    end = len(want)
    after = spec.get("after", "").split()
    if after and [t for t, _ in toks[end:end + len(after)]] == after:
        end += len(after)
        after = []
    return runs_after(b.runs, toks[end - 1][1]), after


def lowercase_titles_as_paras(blocks: list) -> list:
    """A title that is set smaller than a section title (under 18), starts in lower case and stands after a paragraph that has no end yet is a run of words of the sentence
    (Pathfinder Unchained p. 9: size 16)."""
    out: list = []
    for b in blocks:
        if (b.kind == "title" and b.size < 18 and b.plain().strip()[:1].islower() and out and out[-1].kind == "para" and not co.paragraph_complete(out[-1].plain())):
            b = fp.Para("para", b.runs, b.page, b.col, 0)
        out.append(b)
    return out


def window(blocks: list, heads: set[str] | frozenset = frozenset(), raw: bool = False, tail: str = "", cell: str = "", tables: tuple | list = ()) -> list:
    """The blocks of the section "Class Features" of the class: after that title, up to the next subsection or class title. A class table (its title and its
    cells) and a sidebar title (set larger, 24) do not end it; the cells of the table are not text of a feature."""
    at = next((i for i, b in enumerate(blocks) if b.kind == "title" and fp.squash(b.plain()) == "classfeatures"), None)
    if at is None:
        return []
    # a run of words in another size that the text layer sets inside a sentence (Pathfinder Unchained p. 9: "the spirits' favor to increase any d20 roll she just made by") reads as a title:
    # a title never starts in lower case, so it is a paragraph, and the sentence is joined below
    blocks = lowercase_titles_as_paras(blocks)
    out = []
    special = False                                        # the Special column that print sets beside the table, one block for each row (the Barbarian, p. 32)
    pending = None                                         # the word table whose title was the last block
    leaks: list[tuple[int, str]] = []                      # (place in `out`, the words of the class table that the layout runs in front of the text after a word table)
    for b in blocks[at + 1:]:
        if pending is not None:
            spec, pending = pending, None
            if b.kind == "para":
                cut = cut_word_table(b, spec)
                if cut is not None:
                    rest, owed = cut
                    if owed:
                        leaks.append((len(out), " ".join(owed)))
                    if not raw:
                        out.append(fp.Para("para", [(spec["token"] + ".", False, False)], b.page, b.col, 0))       # the full stop keeps it a paragraph of its own
                    if not "".join(x[0] for x in rest).strip():
                        continue
                    b = fp.Para("para", rest, b.page, b.col, 0)            # what follows the table words is read as a paragraph of its own (the class table's cells may stand in it)
        if b.kind == "title" and any(fp.squash(b.plain()) == fp.squash(t["title"]) for t in tables):
            pending = next(t for t in tables if fp.squash(b.plain()) == fp.squash(t["title"]))
            continue
        if b.kind == "para" and b.plain().strip() == "Special":
            special = True
            continue
        if b.kind == "para" and is_header_fragment(b.plain()):
            continue                                       # a cell of the header of the class table that the layout sets as a paragraph of its own
        if special and b.kind == "para":
            text = " ".join(b.plain().split())
            if len(text.split()) <= 10 and not re.search(r"[.!?]$", text):
                continue                                   # the cell of a row
            special = False
            if cell and text.lower().startswith(cell.lower() + " "):
                b = fp.Para("para", runs_after(b.runs, len(cell) + 1), b.page, b.col, 0)       # the last cell, in front of the sentence that the table broke
        if b.kind == "title" and not is_table_title(b.plain()) and (b.size == 18 or b.size >= CLASS_TITLE_SIZE) and fp.squash(b.plain()) not in heads:
            break                                          # a subsection title ends the window, unless the corpus has it as a feature head (Patron Spells)
        if b.kind == "title" and is_table_title(b.plain()):
            continue                                       # the title of a class table is not text of a feature
        if raw:                                            # the coverage check reads print without the table handling: only paragraphs that are cells alone go
            if b.kind == "para" and b.runs and TABLE_RUN.match(b.plain().strip()) and is_table_para(b.plain()):
                prose = prose_after_cells(b.plain(), tail)         # the header and the cells in front of a head (the Barbarian's Rage, p. 32): the head starts the paragraph
                at = b.plain().find(prose[:25]) if prose else -1
                if at >= 0:
                    out.append(fp.Para("para", runs_after(b.runs, at), b.page, b.col, 0))
                    continue
            if not (b.kind == "para" and is_table_para(b.plain()) and sum(not NUMERIC.match(x) for x in b.plain().split()) <= 12):
                out.append(b)
            continue
        if b.kind == "para":
            cut = split_table_runs(b, tail)
            if cut is not None:                            # prose, then the header and the cells of a class table in one paragraph
                out += cut
                continue
        if b.kind == "para" and not is_table_para(b.plain()):
            stripped = strip_leading_cells(b, tail)
            if stripped is not None:                       # the last cells of a table in front of the next feature
                out.append(stripped)
                continue
        if b.kind == "para" and is_table_para(b.plain()):
            prose = prose_after_cells(b.plain(), tail)
            if prose:                                      # the cells ran into the text of a sentence that the table broke: the sentence stays
                full = b.plain()
                at = full.find(prose[:25])
                runs = runs_after(b.runs, at) if at >= 0 else [(prose, False, False)]       # with its bold head, if it has one
                out.append(fp.Para("para", runs, b.page, b.col, 0))
            continue
        out.append(b)
    for n, b in enumerate(out):
        if b.kind == "para" and cell and b.plain().strip().lower().startswith(cell.lower() + " ") and fp.head_candidate(b) is None:       # (a head that is the cell's name stays: "Magical Supremacy (Su)")
            plain_b = b.plain()
            cand = fp.Para("para", runs_after(b.runs, len(plain_b) - len(plain_b.lstrip()) + len(cell) + 1), b.page, b.col, 0)
            if fp.head_candidate(cand) is not None:
                out[n] = cand                              # the last cell of the class table in front of a head (the Swashbuckler's Dodging Panache, p. 57): the head starts the paragraph
    out = [b for b in out if not (b.kind == "para" and not b.plain().strip())]         # a blank left where the cells of a table were cut
    for n in range(1, len(out) - 1):                           # a table that print sets in the middle of a sentence goes after the sentence (the sentence is joined below)
        if (out[n].kind == "para" and re.fullmatch(r"WORDTABLE\d+Z\.", out[n].plain().strip()) and out[n - 1].kind == "para" and not co.paragraph_complete(out[n - 1].plain())
                and out[n + 1].kind == "para" and out[n + 1].plain().strip()[:1].islower()):
            out[n], out[n + 1] = out[n + 1], out[n]
    for where, words in leaks:                                 # the first paragraph after the table that starts with those words (the class table stands between)
        want = words.split()
        for n in range(where, len(out)):
            toks = [(m.group(0), m.end()) for m in re.finditer(r"\S+", out[n].plain())] if out[n].kind == "para" else []
            if toks and [t for t, _ in toks[:len(want)]] == want:
                out[n] = fp.Para("para", runs_after(out[n].runs, toks[len(want) - 1][1]), out[n].page, out[n].col, 0)
                break
    return join_across_tables(out)


def bold_option_heads(blocks: list, names: set[str]) -> list:
    """A paragraph that starts with the name of an option of the class and a colon in a plain run ("Acid bomb*: When ...": the text layer leaves the head of
    a star-marked option unstyled) gets a bold head, as the other options have."""
    out = []
    for b in blocks:
        if b.kind == "para" and fp.head_candidate(b) is None:
            text = "".join(x[0] for x in b.runs)
            m = re.match(r"^\s*([A-Z][^:.]{1,45}?\*?)(?=:\s)", text)
            if m and fp.namekey(m.group(1)) in names:
                n = m.end()
                runs, seen = [(text[:n], True, False)], 0
                for txt, bold, it in b.runs:
                    if seen + len(txt) > n:
                        runs.append((txt[max(0, n - seen):], bold, it))
                    seen += len(txt)
                b = fp.Para("para", runs, b.page, b.col, b.size)
        out.append(b)
    return out


def join_across_tables(blocks: list) -> list:
    """A sentence that print breaks for a class table (the table stands in the middle of it) continues in the next paragraph, in lower case: the two
    are one paragraph. Only a paragraph that does not end in terminal punctuation, followed by one that starts in lower case, is joined."""
    out: list = []
    for b in blocks:
        if (out and b.kind == "para" and out[-1].kind == "para" and not co.paragraph_complete(out[-1].plain())
                and b.plain().strip()[:1].islower() and fp.head_candidate(b) is None):
            a = out.pop()
            out.append(fp.Para("para", list(a.runs) + [(" ", False, False)] + list(b.runs), a.page, a.col, 0))
        else:
            out.append(b)
    return out


HEAD_RE = re.compile(r"^#### (.*?)(?: \{#([^}]+)\})?\s*$")
WRITE_FEATURES = True         # the `features` of a class (owner call 5 answered: the app accepts them on `kind = "class"`; `class_features`, `with_features`)
# The printed name of a head that the corpus names otherwise and that no plural or tag rule reaches: (class entry, key) -> print's head
PRINT_NAMES: dict[tuple[str, str], str] = {}


# Items of a list that print sets in italics under the feature, and that have no entry of their own (the nine judgments of the Inquisitor, p. 40: Piercing, Purity and
# Smiting are set in italics, the others in bold): their names are heads of unlisted sections under the feature.
EXTRA_HEADS: dict[str, list[str]] = {"ref/class/inquisitor": ["Piercing", "Purity", "Smiting"]}
for _c in MANIFEST.get("class", []):
    EXTRA_HEADS.setdefault(_c["id"], []).extend(_c.get("extra_heads", []))        # `[[class]] extra_heads` of the manifest
# Where an unlisted section stands when print sets it away from its feature (the sidebar of the Witch's Familiar is in the next column, after Major Hex):
# (class entry, key) -> (the key of the feature it belongs under, its level: one level below the feature head, ruling 15)
# The features whose list marks some options with an asterisk that print's intro explains (the Investigator's talents that add effects to studied combat or studied strike, p. 31): the
# star is a key mark of the list, not the book marker of ruling 26, so it stays after the link. (class entry, key of the feature)
KEY_MARKS: set[tuple[str, str]] = {(_c["id"], _k) for _c in MANIFEST.get("class", []) for _k in _c.get("key_marks", [])}
# A box that the corpus holds as a head of the features and that print sets inside a list of the class (the Gunslinger's "Optional Rule: Daring Act" stands in the middle of the
# list of deeds, Ultimate Combat p. 12): the box is no class feature, the items of the list that follow it belong to the feature that the list is under, the paragraphs that
# the text layer reads as the label of the box ("Daring Act:") are its own, and the end of the paragraph that the box interrupts (`tail_marker`: the words where it goes on) goes
# back to its host (`host`: the key of the unlisted section it belongs to). From the manifest, `[[box_head]]`.
# A feature that the owner's printing lacks and that the corpus keeps from a later printing (owner ruling 68, the Shifter's Fury, A Thousand Faces and Timeless Body): the corpus's head and
# key stay, the text is the manifest's (the revised text in prose). From the manifest, `[[later_feature]]`.
LATER_FEATURES: dict[tuple[str, str], dict] = {(_f["class"], _f["key"]): _f for _f in MANIFEST.get("later_feature", [])}
# The key of an unlisted section whose printed head is a head of the corpus too (the Unchained Rogue's box lists "Rogue Talents:" and the class has the feature "Rogue Talents"): (class entry,
# squashed head) -> key. From the manifest, `[[new_key]]`.
NEW_KEYS: dict[tuple[str, str], str] = {(_k["class"], fp.squash(_k["head"])): _k["key"] for _k in MANIFEST.get("new_key", [])}
BOX_HEADS: dict[tuple[str, str], dict] = {(_b["class"], _b["key"]): _b for _b in MANIFEST.get("box_head", [])}
PLACE_UNDER: dict[tuple[str, str], tuple[str, int]] = {}
for _p in MANIFEST.get("place_under", []):
    PLACE_UNDER[(_p["class"], _p["key"])] = (_p["under"], _p.get("level", 5))        # `[[place_under]]` of the manifest
# A box that print sets inside a feature and that the corpus has once, as a `###` section after the class features (ruling 41): the sections that its head and its
# sub-heads would make are not written a second time. (class entry, key of the section) -> the heading of the corpus section that holds the box.
BOX_AS_SECTION: dict[tuple[str, str], str] = {
    ("ref/class/witch", key): "### Adding Spells to a Witch's Familiar"
    for key in ("adding-spells-to-a-witch-s-familiar", "spells-gained-at-a-new-level", "familiar-teaching-familiar", "learn-from-a-scroll")}
# A box that interrupts a feature in print and that the corpus has as a `###` section: (class entry, key of the box) -> the key of the feature that its last
# paragraph ends (the Antipaladin's box "Fall From Grace" stands inside Spells, p. 121)
SIDEBAR_TAILS: dict[tuple[str, str], str] = {("ref/class/antipaladin", "fall-from-grace"): "spells"}
SIDEBAR_MARKERS: dict[tuple[str, str], str] = {}                       # (class, key of the box) -> the words that the end of the host's paragraph starts with in the box's last paragraph
for _t in MANIFEST.get("sidebar_tail", []):                            # the manifest's `[[sidebar_tail]]`: class, key of the box, host feature, marker
    SIDEBAR_TAILS[(_t["class"], _t["key"])] = _t["host"]
    if _t.get("marker"):
        SIDEBAR_MARKERS[(_t["class"], _t["key"])] = _t["marker"]
# Text of another owner book that the class entry carries (owner ruling 32): the battle standards of the Cavalier are printed in Chronicle of Legends p. 4 (the
# box "Flying the Flag of War"), not in Advanced Player's Guide; the corpus words them as heads of its own. Each section is print's text, typed from the other book
# and checked against it (`OTHER_TEXT`, every word of the text must stand in that page of the book), under a head that names the book and the page (as the
# class-option sections of ruling 32 do). A key that the corpus has as a head is reused (no key moves); the heads the corpus has twice (`-2`) go.
# (class entry) -> (book, the pdf page that holds the text, the key of the item that the sections stand before, [(key, head, text)])
def other_book_of(manifest: dict) -> dict[str, list[tuple[str, int, str, list[tuple[str, str, str]]]]]:
    """(class entry) -> [(book, the pdf page that holds the text, the key of the item that the sections stand before, [(key, head, text)])]."""
    out: dict[str, list] = {}
    for ob in manifest.get("other_book", []):
        out.setdefault(ob["class"], []).append((ob["book"], ob["page"] if isinstance(ob["page"], int) else tuple(ob["page"]), ob["before"], [(x["key"], x["head"], x["text"]) for x in ob["section"]]))
    return out


OTHER_BOOK = other_book_of(MANIFEST)
# Titles inside the class features that print sets as a section of their own and that do not end the window (the Ranger's lists of favored enemies and terrains stand
# between two features): (class entry) -> squashed titles. From the manifest, `[[class]] keep_titles`.
for _n, _wt in enumerate(MANIFEST.get("word_table", [])):
    WORD_TABLES.setdefault(_wt["class"], []).append(dict(_wt, token=f"WORDTABLE{_n}Z"))
WINDOW_KEEP: dict[str, set[str]] = {c["id"]: {fp.squash(t) for t in c.get("keep_titles", [])} for c in MANIFEST.get("class", [])}
OTHER_TEXT: dict[tuple[str, int], str] = {}      # (book, pdf page) -> the squashed text of the pages that `OTHER_BOOK` cites, filled by `load_other_books`


def load_other_books(corpus: Path, books_dir: str, cache: str, main_book: str) -> None:
    """Read the pages of the other owner books that `OTHER_BOOK` cites, so that each section can be checked against print."""
    for book, page, _before, _secs in (x for xs in OTHER_BOOK.values() for x in xs):
        if (book, page) in OTHER_TEXT:
            continue
        fp.configure_book(book)
        pdf = fp.find_pdf(Path(books_dir), fp.publication_title(corpus, book))
        if not pdf:
            raise SystemExit(f"no copy of the book {book} under {books_dir}")
        bk = fp.load_book(fp.book_xml(pdf, Path(cache)))
        pgs = [page] if isinstance(page, int) else list(page)                     # the pdf pages that hold the text (a section can run over a page)
        text = " ".join(b.plain() for pg in pgs for b in fp.read_blocks(bk, pg, pg))
        OTHER_TEXT[(book, page)] = fp.squash(re.sub(r"(?<=[a-z])(?:B[1-6]|UW|UC|UM|APG|ARG)(?=[\s,.;):])", "", text))      # the book markers after a name (ruling 26)
    fp.configure_book(main_book)


def other_book_sections(e_id: str, items: list[dict]) -> None:
    """Put the sections of another owner book into the plan (see `OTHER_BOOK`): the corpus head of the same key becomes the section (text and head from
    print), the other sections stand before `before`. A text that is not in the other book's page is a hold."""
    for book, page, before, secs in OTHER_BOOK.get(e_id, []):
        seen = OTHER_TEXT.get((book, page))
        firsts = [n for n, x in enumerate(items) if x["key"] in {k for k, _, _ in secs}]            # a first run: the corpus heads of the standards are in the plan
        at = min(firsts) if firsts else next((n for n, x in enumerate(items) if x["key"] == before), len(items))
        for key, head, text in secs:
            status, notes = "print", [f"text of another owner book (owner ruling 32): {book}, checked against that print"]
            if seen is None or fp.squash(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)) not in seen:
                status = "hold"
                notes = [f"the text is not found on the page of {book} that it cites"]
            old = next((x for x in items if x["key"] == key), None)
            sec = {"key": key, "line": -1, "head": head, "print": text, "status": status, "notes": notes, "level": 5, "unlisted": True}
            if old is not None:
                old.update(sec, line=old["line"], drop=False)
                at = items.index(old) + 1
            else:
                items.insert(at, sec)
                at += 1


# The end of a feature's text that print sets in the paragraph of another feature (a box sits in the middle of a feature's paragraph and the text layer joins the
# rest of that paragraph to the last paragraph of the box): (class entry, key of the feature whose paragraph holds it) -> (the words that it starts with, the entry that
# it belongs to: an option of the feature that the box interrupted, which is a link; the class-option pass of the book reads its text from print). The Witch's box "Adding Spells to a Witch's
# Familiar" stands inside the Hag's Eye hex (p. 68).
TAIL_OF_LINKED: dict[tuple[str, str], tuple[str, str]] = {}
TAIL_ENDS: dict[tuple[str, str], str] = {}                      # where the tail ends in the text of the head (a regular expression); the Witch's ends at "increments."
for _t in MANIFEST.get("tail_of_linked", []):                   # the manifest's `[[tail_of_linked]]`: class, key, marker, entry, and `end` (default: the rest of the text)
    TAIL_OF_LINKED[(_t["class"], _t["key"])] = (_t["marker"], _t["entry"])
    TAIL_ENDS[(_t["class"], _t["key"])] = _t.get("end", ".*")
# Sections that print sets behind the class features and that the corpus has inside a feature (the Antipaladin's code of conduct is a row of its
# proficiencies): they become unlisted sections of their own, so the text stays where print has it.
SECTIONS_BEHIND: dict[str, set[str]] = {}
for _c in MANIFEST.get("class", []):
    SECTIONS_BEHIND.setdefault(_c["id"], set()).update(fp.squash(t) for t in _c.get("sections_behind", []))        # `[[class]] sections_behind` of the manifest
TABLE_LEAK = re.compile(r"\b(?:Spells|Extracts) per Day\s+(?:\d|1st|[\u2014\u2013])|\bBase Attack\b|(?:(?:[\u2014\u2013]|[+\u2013-]?\d+(?:/[+\u2013-]?\d+)*(?:st|nd|rd|th)?)\s+){6,}")


# Print's layout puts a class table beside the text, and the text layer of the page runs words of the table's Special column into a sentence. Known cases:
# (class entry, key) -> [(what the layer has, what the sentence says)], each checked against the page.
# A paragraph that print sets behind a sub-head and that applies to the whole feature (the Unchained Rogue's Debilitating Injury: the rule on the penalties stands behind Hampered, the third
# of three): it goes back to the feature (the manifest's `[[para_to_host]]`: class, key of the item whose text ends with it, marker (its first words), host).
# A link that the text of a feature has lost where a box tail was set back (the Spiritualist's Incorporeal Bonded Manifestation: "invisibility", "ghost touch"): the manifest's
# `[[text_link]]` (class, key of the feature, the words, the entry). It is placed at the first free occurrence of the words.
TEXT_LINKS: dict[str, list[dict]] = {}
for _l in MANIFEST.get("text_link", []):
    TEXT_LINKS.setdefault(_l["class"], []).append(_l)
PARA_TO_HOST: dict[str, list[dict]] = {}
for _p in MANIFEST.get("para_to_host", []):
    PARA_TO_HOST.setdefault(_p["class"], []).append(_p)
LAYOUT_FIXES: dict[tuple[str, str], list[tuple[str, str]]] = {}
LAYOUT_APPLIED: set[tuple[str, str, int]] = set()          # (class, key, n) of the layout fixes that found their words (a fix that finds none is an error: `layout_unused`)
for _fix in MANIFEST.get("layout_fix", []):
    LAYOUT_FIXES.setdefault((_fix["class"], _fix["key"]), []).append((_fix["find"], _fix["replace"]))


# The Paizo errata for a book of the owner's copy that is an earlier printing (the Advanced Class Guide: 1st printing, August 2014; the errata brings it to the 2nd). The corpus
# follows print plus the recorded errata (#309, ruling 1), so a change of the errata is written in print's place, and `scripts/errata.tsv` has a row of class `errata` and decision
# `keep` for it. (class entry, key) -> the `[[errata]]` rows of the manifest: `find` is print's words in one paragraph (blanks as one space), `replace` the errata's.
ERRATA_FIXES: dict[tuple[str, str], list[dict]] = {}
for _er in MANIFEST.get("errata", []):
    ERRATA_FIXES.setdefault((_er["class"], _er["key"]), []).append(_er)
ERRATA_APPLIED: set[tuple[str, str, int]] = set()


def errata_fixed(class_id: str, key: str, text: str, notes: list[str] | None = None) -> str:
    """The text with each errata change of the feature written (its `find` must stand once, in one paragraph); a change that finds no place is reported by
    `errata_unused`."""
    for n, er in enumerate(ERRATA_FIXES.get((class_id, key), [])):
        paras = text.split("\n\n")
        flat = [" ".join(x.split()) for x in paras]
        hits = sum(x.count(er["find"]) for x in flat)
        if hits != 1:
            continue
        text = "\n\n".join(x.replace(er["find"], er["replace"]) if er["find"] in x else p_ for x, p_ in zip(flat, paras))
        ERRATA_APPLIED.add((class_id, key, n))
        if notes is not None:
            notes.append(f"{'misprint' if er.get('kind') == 'misprint' else 'errata: ' + er.get('source', 'Paizo errata for Advanced Class Guide')} p. {er['page']}: print has \"{er['find'][:70]}\", written \"{er['replace'][:70]}\"")
    return text


def errata_unused(class_id: str) -> list[str]:
    return [f"errata change not applied ({k}): \"{er['find'][:50]}\"" for (c, k), ers in ERRATA_FIXES.items() if c == class_id
            for n, er in enumerate(ers) if (c, k, n) not in ERRATA_APPLIED]


def stem(name: str) -> str:
    """A head without its tag, in lower case, the last word in the singular ("Weapon and Armor Proficiencies" and "... Proficiency" are one head)."""
    s = " ".join(fp.ABILITY_TAG.sub("", name).strip().rstrip(":").strip().lower().split())        # print sets some heads with double spaces
    s = re.sub(r"ies$", "y", s)
    return re.sub(r"(?<!s)s$", "", s)


def references(corpus: Path, class_id: str, key: str) -> list[str]:
    """The entries that point at a head of a base class: a trade of an archetype of the class (`feature = "<key>"`, in `entries/arc-<class>/`) or a link to
    `<class id>#<key>` anywhere, a deep link in `aliases.toml` or `history.toml`, or an option group of the class tied to it (`feature =` in `option-groups.toml`). A head that print does not set may be dropped only when nothing points at its key."""
    cls = class_id.rsplit("/", 1)[1]
    out = []
    for p in sorted((corpus / "entries").rglob("*.md")):
        text = p.read_text(encoding="utf-8")
        if f"{class_id}#{key})" in text or (p.parent.name == f"arc-{cls}" and f'feature = "{key}"' in text):
            out.append(p.stem)
    for name in ("aliases.toml", "history.toml"):                # a deep link of an old id or a retired page can name the head: `<class id>#<key>`
        path = corpus / name
        if path.exists() and re.search(re.escape(class_id) + "#" + re.escape(key) + r"(?![\w-])", path.read_text(encoding="utf-8")):
            out.append(name)
    if key in {f for f in class_groups(corpus, class_id).values() if f}:           # an option group points at the feature (`feature =` in option-groups.toml)
        out.append("option-groups.toml")
    return out


def overlap(a: str, b: str) -> int:
    wa = set(re.findall(r"[a-z']{4,}", a.lower()))
    return len(wa & set(re.findall(r"[a-z']{4,}", b.lower())))


def split_between(paras: list[str], first_corpus: str, second_corpus: str) -> int:
    """Where a printed feature ends and the next feature of the corpus (that print sets inside it, as text) begins: the paragraph index that gives the best
    overlap of words, the first part with the corpus text of the first feature and the rest with the second (at least one paragraph each)."""
    best, at = -1, len(paras)
    for k in range(1, len(paras)):
        s = sum(overlap(x, first_corpus) for x in paras[:k]) + sum(overlap(x, second_corpus) for x in paras[k:])
        if s > best:
            best, at = s, k
    return at


def corpus_heads(lines: list[str], region: tuple[int, int]) -> list[tuple[int, str, str]]:
    """(line, head text, key) of each `####` head of the region."""
    out = []
    for i in range(region[0], region[1]):
        m = HEAD_RE.match(lines[i])
        if m:
            out.append((i, m.group(1), m.group(2) or fp.slugify(fp.ABILITY_TAG.sub("", m.group(1)))))
    return out


def option_title_keys(corpus: Path) -> dict[str, list[tuple[str, str]]]:
    """namekey -> [(entry id, group)] of every class option: an item of an option list in print (a curse, a mystery) that has its own entry is linked.
    Titles repeat across groups ("Tongues" is an oracle curse and a shaman hex), so the group of the list decides (`pick_options`)."""
    out: dict[str, list[tuple[str, str]]] = {}
    for x in co.load_class_options(corpus):
        out.setdefault(fp.namekey(x.title), []).append((x.id, (x.data.get("fields") or {}).get("group", "")))
        base = re.match(r"^(.*?)\s*\(Unchained [A-Za-z]+\)$", x.title)       # "Combat Swipe (Unchained Rogue)": the Unchained sibling of an entry is a candidate of the plain name too
        if base:
            out.setdefault(fp.namekey(base.group(1)), []).append((x.id, (x.data.get("fields") or {}).get("group", "")))
    return out


def option_names(options: dict, own: dict) -> list[str]:
    """The names (as `namekey`) of the options of the class's own groups: print sets some of them in a plain run ("Acid bomb*: When ..."), and the split of the
    printed features expects them as heads."""
    return sorted(k for k, cands in options.items() if any(g in own for _, g in cands))


def class_groups(corpus: Path, class_id: str) -> dict[str, str | None]:
    """The option groups that the class owns (`option-groups.toml`: `classes`), each with the class feature that the group is tied to (`feature`, or None)."""
    import tomllib
    path = corpus / "option-groups.toml"
    data = tomllib.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return {name: g.get("feature") for name, g in (data.get("groups") or {}).items() if class_id in (g.get("classes") or [])}


def own_candidates(cands: list[tuple[str, str]], own: dict[str, str | None], feature: str) -> list[tuple[str, str]]:
    """The entries of an option name that the list may link: those in a group that the class owns, and whose group is not tied to another feature of the class
    (the Inquisitor's inquisition "Justice" is no judgment). Never an entry of another class, whatever its place in the list of candidates."""
    return [(i, g) for i, g in cands if g in own and own[g] in (None, feature)]


# The entry that a class links when the group of its options holds two entries of the name (the Barbarian's and the Unchained Barbarian's rage powers share a group):
# (class entry, squashed name) -> entry id. From the manifest, `[[option_pick]]`: the entry whose first source is the book of the class.
OPTION_PICKS: dict[tuple[str, str], str] = {(x["class"], fp.squash(x["name"])): x["entry"] for x in MANIFEST.get("option_pick", [])}


def pick_options(items: list[tuple[str, list[tuple[str, str]]]], picks: dict[str, str] | None = None, prefer: str = "") -> tuple[list[tuple[str, str]], list[str]]:
    """The links of one option list: (name, entry id) for each name, from the group that most of its items belong to, and the names that stay ambiguous
    (two entries of the chosen group, or none in it). No fallback to another group: an item without a candidate of its class is no link."""
    groups = Counter(g for _, cands in items for _, g in cands)
    top = {g for g, c in groups.items() if c == max(groups.values())} if groups else set()      # groups with as many items as the most common one: a tie has no winner
    out, unsure = [], []
    for name, cands in items:
        pool = sorted({i for i, g in cands if g in top})
        chosen = (picks or {}).get(fp.squash(fp.ABILITY_TAG.sub("", name)))
        if chosen and chosen in pool:
            out.append((name, chosen))
        elif len(pool) == 1:
            out.append((name, pool[0]))
        elif prefer.startswith("unchained-") and len([i for i in pool if i.endswith("-" + prefer)]) == 1:
            out.append((name, next(i for i in pool if i.endswith("-" + prefer))))      # the entry of the class's own sibling ("combat-swipe-unchained-rogue" for the Unchained Rogue)
        elif not prefer.startswith("unchained-") and len([i for i in pool if not re.search(r"-unchained-[a-z]+$", i)]) == 1:
            out.append((name, next(i for i in pool if not re.search(r"-unchained-[a-z]+$", i))))      # another class: the entry that is no Unchained sibling
        else:
            unsure.append(name)
    return out, unsure


def repair_ligature(corpus: Path, name: str, entry_id: str) -> str:
    """The name of a link where the text layer left a gap at a ligature ("Ref lection (Su)", Ultimate Magic p. 11): when the name without its tag is the entry's title with
    a space in it, the title is the name (the tag stays)."""
    path = corpus / "entries" / (entry_id.removeprefix("ref/") + ".md")
    m = re.search(r'^title = "([^"]+)"', path.read_text(encoding="utf-8")[:800], re.M) if path.exists() else None
    base = fp.ABILITY_TAG.sub("", name).strip()
    if m and " " in base and base != m.group(1) and fp.squash(base) == fp.squash(m.group(1)) and base.replace(" ", "") == m.group(1).replace(" ", ""):
        return name.replace(base, m.group(1), 1)
    return name


# The Unchained classes link an option only when the target entry holds the Unchained text or print states the same rule (interim rule, data #405): the entry of the Unchained sibling
# (`-unchained-rogue`), an entry whose words are print's, or an option that the manifest lists as the same rule (`[[class]] same_rule`, read against print). Else the printed name is
# plain text and print's text of the option stays under the feature.
LINK_IF_SAME: dict[str, set[str]] = {c["id"]: {fp.squash(x) for x in c.get("same_rule", [])} for c in MANIFEST.get("class", []) if c.get("link_if_same")}
for _c in MANIFEST.get("class", []):
    if _c["id"] in LINK_IF_SAME:
        LINK_IF_SAME[_c["id"]] |= {fp.squash(x) for x in _c.get("same_rule", [])}


def option_same_rule(corpus: Path, class_id: str, name: str, entry_id: str, print_text: str) -> bool:
    if entry_id.endswith("-" + class_id.rsplit("/", 1)[1]):
        return True                                               # the entry of the class's own sibling ("combat-swipe-unchained-rogue") holds that class's text
    if fp.squash(fp.ABILITY_TAG.sub("", name)) in LINK_IF_SAME.get(class_id, set()):
        return True
    path = corpus / "entries" / (entry_id.removeprefix("ref/") + ".md")
    if not path.exists() or not print_text.strip():
        return False
    return same_words(print_text, path.read_text(encoding="utf-8").split("\n+++\n", 1)[-1])


FREQUENCY = re.compile(r"\b(?:once|twice|times?|per|each|every|round|rounds|day|days|rage|encounter)\b")


def same_words(print_text: str, body: str) -> bool:
    """Whether an entry says print's words: 97% of the words in order, and every number and every word of frequency ("once", "per", "day", "rage", "times") the same: a changed number
    or "once per rage" for "once per day" is a difference in a text of 34 words or more that the ratio alone lets through."""
    norm = lambda t: re.findall(r"[a-z0-9+/'-]+", re.sub(r"[*_`\\]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)).lower().replace("\u2019", "'").replace("\u2013", "-"))
    a, b = norm(print_text), norm(body)
    digits = lambda ws: sorted(w for w in ws if re.search(r"\d", w))
    freq = lambda ws: sorted(w for w in ws if FREQUENCY.fullmatch(w))
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() >= 0.97 and digits(a) == digits(b) and freq(a) == freq(b)


def class_decisions(corpus: Path, book: str) -> dict[tuple[str, str], tuple[str, str]]:
    """The decisions of the book's class options file for classes: (class id, key) -> (decision, note); `print` settles a hold as print has it (the corpus
    wording is the import's paraphrase, or print has text that the corpus lacks), `hold` keeps it for an errata check."""
    rows = dict(co.read_decisions(co.decisions_file(corpus, book)))
    own = corpus / "scripts" / co.DIR / f"540-{book}.classes.decisions.tsv"        # the base classes of a book have a file of their own when the book's class options are written by another hand at the same time
    rows.update(co.read_decisions(own))
    return rows


SENTENCE_END = re.compile(r"(?<=[.!?])[\"\u201d\u2019)]*\s+(?=[A-Z\u201c\"(+\u2013\d])")
MARKDOWN = re.compile(r"\[([^\]]*)\]\([^)]*\)")


def has_prose_word(text: str) -> bool:
    """Whether `text` holds at least one word that is not a bare table cell or ordinal."""
    return any(not NUMERIC.match(t) and re.search(r"[A-Za-z]", t) for t in text.split())


def sentences(text: str) -> list[str]:
    """The printed sentences of a text (containing at least one prose word, so short sentences like "It cannot." are checked), for the coverage check."""
    text = " ".join(text.split())
    return [s for s in SENTENCE_END.split(text) if has_prose_word(s)]


def plain_text(md: str) -> str:
    """Written Markdown as the words that print has: links to their names, emphasis, bullets and the tags of heads gone."""
    return re.sub(r"[_*>]|^\s*[-\u2022]\s+", "", MARKDOWN.sub(r"\1", md), flags=re.M)


def drop_cell_runs(sentence: str) -> str:
    """The sentence without the runs of three or more numeric tokens in it (cells of a class table that the text layer set inside it: "This ability 4 4 3 3 is")."""
    toks, out, run = sentence.split(), [], []
    for x in toks + [""]:
        if x and NUMERIC.match(x):
            run.append(x)
            continue
        if len(run) < 3:
            out += run
        run = []
        if x:
            out.append(x)
    return " ".join(out)


HEADER_TOKENS = {"ref", "fort", "will", "save", "base", "attack", "bonus", "level", "special"}


def special_word(token: str, table_words: frozenset | set) -> bool:
    """A word of the Special cell of the class table (four letters or more, in the table, not a word of its header: "bonus", "level" and "save" start prose too)."""
    letters = re.sub(r"[^a-z]", "", token.lower())
    return len(letters) >= 4 and letters in table_words and letters not in HEADER_TOKENS


def real_header(tokens: list[str], i: int) -> bool:
    """Whether a class table begins at token `i`: "Base Attack" followed within a few words by "Fort", "Ref" or "Reflex", and "Will", then cells (a run of numbers); or
    the title of the spell columns ("Spells per Day", "Spells Known") followed by its columns and cells. The words "base attack bonus" in a sentence are no table."""
    low = [re.sub(r"[^A-Za-z]", "", x).lower() for x in tokens[i:i + 14]]
    cells = sum(NUMERIC.match(x) is not None for x in tokens[i:i + 60])
    if low[:2] == ["base", "attack"]:
        rest = low[2:]
        return (cells >= 5 and "fort" in rest and "will" in rest and any(x in ("ref", "reflex") for x in rest)
                and rest.index("fort") < rest.index("will") and [x for x in rest if x in ("fort", "ref", "reflex", "will")][:3] in (["fort", "ref", "will"], ["fort", "reflex", "will"]))
    if low[:1] in (["spells"], ["extracts"], ["formulae"]):
        nxt = tokens[i + 3] if i + 3 < len(tokens) else "x"
        if low[1:2] == ["per"] and low[2:3] == ["day"]:
            return cells >= 5 and NUMERIC.match(nxt) is not None
        if low[1:2] == ["known"]:
            return cells >= 5 and (NUMERIC.match(tokens[i + 2] if i + 2 < len(tokens) else "x") is not None or low[2:3] == ["level"])
    return False


def split_junk(tokens: list[str], table_words: frozenset | set) -> list[list[str]] | None:
    """The prose of a sentence that the text layer ran a class table into: the words before the header of the table and after its last row (the numbers after the
    "20th", then the words of the last Special cell). None when the sentence has no real table header (`real_header`). The two stretches must stand in the written
    text as they are: a number in them is a number of the sentence."""
    n = len(tokens)
    for i in range(n):
        if real_header(tokens, i):
            end = i + last_cell_end(tokens[i:]) + 1
            if end <= i + 2:
                end = i + 3
            while end < n and special_word(tokens[end], table_words):
                end += 1                                                    # the Special cell of the last row
            return [tokens[:i], tokens[end:]]
    return None


def junk_free(sentence: str, table_words: frozenset | set) -> list[str]:
    """The stretches of prose of a sentence that a class table was run into (`split_junk`), as strings; [] when it has no table."""
    pieces = split_junk(sentence.split(), table_words)
    return [" ".join(p) for p in (pieces or []) if p]


def lost_sentences(printed: str, written: str, table_words: frozenset | set = frozenset()) -> list[str]:
    """The printed sentences that the written text lacks. A sentence is there when its letters and digits stand in the written text on word boundaries with the same number tokens (`co.stands_in`), or when it is one written
    sentence up to a misprint (`co.near_exact`: the same words, numbers and negations, and one word of six letters or more that is `co.one_misprint` apart). A sentence with a class table run into it is
    there when the words before the table and the words after it, joined in order, stand together in the written text as one stretch/sentence, numbers included. No allowance is made by the
    words of the whole text."""
    plain = co.strip_see(plain_text(written))                     # a short printed "(see ...)" cross-reference is kept in the text but the corpus may link the thing (ruling 16)
    sq_w = co.squash_map(plain)
    wsents = sentences(plain)
    out = []
    for s in sentences(co.strip_see(printed)):
        s = re.sub(r"^\((?:Ex|Su|Sp)(?:(?:, or |, and |, | or | and )(?:Ex|Su|Sp))*\):\s*", "", s)       # the tag of a head stands in the head
        pieces = split_junk(s.split(), table_words)
        if pieces is not None:
            joined = " ".join(" ".join(drop_cell_runs(" ".join(piece)).split()) for piece in pieces if piece)
            if not has_prose_word(joined) or co.stands_in(joined, plain, sq_w) or co.near_exact(joined, wsents) or not co.print_lost(joined, written):
                continue
            out.append(s)
            continue
        if co.stands_in(s, plain, sq_w):
            continue                                              # a list of ordinals ("(6th, 9th, 12th, 15th, and 18th level)") is no table: it stands as printed
        s = drop_cell_runs(s)
        if not has_prose_word(s):
            continue
        if co.stands_in(s, plain, sq_w) or co.near_exact(s, wsents):
            continue
        if not co.print_lost(s, written):
            continue                                              # a citation of a book and a page where a link stands (ruling 26)
        out.append(s)
    return out


def print_text(pf) -> str:
    return " ".join("".join(r[0] for r in para) for para in pf.paras)


def covered_loosely(sentence: str, text: str) -> bool:
    """Whether the sentence is, in its words, one sentence of the text of an unconverted option that has an entry of its own (the entry still words it as the import did,
    until the class-option pass of the book converts it): the best single sentence of that text shares at least four fifths of its words in order with the same number tokens and negations."""
    ws = re.findall(r"[a-z0-9']+", sentence.lower().replace("\u2019", "'"))
    for other in sentences(plain_text(text)):
        wo = re.findall(r"[a-z0-9']+", other.lower().replace("\u2019", "'"))
        if (ws and wo and co.number_tokens(sentence) == co.number_tokens(other) and len(co.NEGATIONS.findall(sentence)) == len(co.NEGATIONS.findall(other))
                and difflib.SequenceMatcher(None, ws, wo, autojunk=False).ratio() >= 0.8):
            return True
    return False


def sidebar_matches(box_text: str, sect_text: str) -> bool:
    """Whether a sidebar's printed text matches its corpus section under the exact coverage rules (`stands_in` both ways, or sentence-by-sentence `stands_in` / `co.near_exact`)."""
    box_plain = " ".join(co.strip_see(box_text).split())
    sect_plain = " ".join(co.strip_see(plain_text(sect_text)).split())
    if not box_plain or not sect_plain:
        return False
    if co.stands_in(box_plain, sect_plain) and co.stands_in(sect_plain, box_plain):
        return True
    bs = [x for x in SENTENCE_END.split(box_plain) if has_prose_word(x)]
    ss = [x for x in SENTENCE_END.split(sect_plain) if has_prose_word(x)]
    if len(bs) != len(ss) or not bs:
        return False
    return all((co.stands_in(b, s) and co.stands_in(s, b)) or co.near_exact(b, [s]) for b, s in zip(bs, ss))


def sidebar_tail_cut(sents: list[str], sect_text: str) -> int | None:
    """The sentence index where a sidebar's corpus text ends and the interrupted host feature's tail begins, or None when no prefix matches under `sidebar_matches`."""
    for k in range(1, len(sents)):
        if sidebar_matches(" ".join(sents[:k]), sect_text):
            return k
    return None


def box_tail_split(box_print: str, marker: str, host_print: str, host_links: list | None = None) -> tuple[str, str]:
    """A box that stands inside a paragraph of the class (`[[sidebar_tail]]`): (the box's text before the marker, the host's text with the end of its paragraph that the text layer
    set at the end of the box). The tail goes on the host's last paragraph when that has no end yet, else it is a paragraph of its own; the links of the host's old text
    stay where their words are."""
    at = box_print.index(marker)
    box_text, tail_text = box_print[:at].rstrip(), box_print[at:].strip()
    if host_links:
        tail_text, _ = fp.apply_links(tail_text, host_links)
    joiner = " " if not co.paragraph_complete(host_print.strip().split("\n\n")[-1]) else "\n\n"
    return box_text, host_print.rstrip() + joiner + tail_text


def special_cells(body: str) -> list[str]:
    """The Special cells of the class tables of a body (all rows, links out) that name more than one feature: "Mesmerist trick, rule minds"."""
    out, col = [], None
    for ln in body.split("\n"):
        cells = [re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", c.strip()) for c in ln.strip().strip("|").split("|")]
        if ln.startswith("|Level|") and "Special" in cells:
            col = cells.index("Special")
        elif col is not None and re.match(r"\|\d+(?:st|nd|rd|th)\|", ln) and col < len(cells):
            c = cells[col].strip()
            if c and c != "\u2014" and "," in c:                  # a cell of more than one feature: a single feature name ("Hide in plain sight") is a phrase of print's text too
                out.append(c)
        elif not ln.startswith("|"):
            col = None
    return out


def spliced_cells(body: str, text: str) -> list[str]:
    """The Special cells of the class table that stand in a feature's text as they are: the text layer sets the cells of a table inside a sentence that the table broke, and the
    coverage check cannot see it (print's raw text has them too). A cell that is a phrase of the text by chance has more words than that."""
    flat = " ".join(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text).replace("_", "").replace("*", "").replace("\\", "").lower().replace("\u2019", "'").split())
    return sorted({c for c in special_cells(body) if " ".join(c.lower().split()) in flat})


def table_words(body: str) -> set[str]:
    """The words (four letters or more) of the rows of the Markdown tables of a class body."""
    return set(re.findall(r"[a-z]{4,}", " ".join(ln for ln in body.split("\n") if ln.startswith("|")).lower().replace("\u2019", "'")))


# The section of a class chapter from which print sets what other entries hold (the spell list: each spell has its class level; the orders, the mysteries,
# the eidolon rules and the evolutions: entries of their own): the gap check stops at that title. (class entry) -> the squashed title.
GAP_STOP: dict[str, str] = {
    "ref/class/alchemist": "alchemistformulae", "ref/class/cavalier": "cavalierorders", "ref/class/inquisitor": "inquisitorspells", "ref/class/oracle": "mysteries",
    "ref/class/summoner": "eidolons", "ref/class/witch": "witchspells"}
GAP_STOP.update({c["id"]: fp.squash(c["gap_stop"]) for c in MANIFEST.get("class", []) if c.get("gap_stop")})        # `[[class]] gap_stop` of the manifest


def apply_layout(class_id: str, key: str, text: str, notes: list[str] | None = None) -> str:
    """The text of a feature (or of an unlisted section) without the words of a class table that the layout runs into it (the manifest's `[[layout_fix]]`)."""
    for n, (old, new) in enumerate(LAYOUT_FIXES.get((class_id, key), [])):
        fix = (lambda s, o=old, n=new: re.sub(o[3:], n, s)) if old.startswith("re:") else (lambda s, o=old, n=new: s.replace(o, n))
        if fix(" ".join(text.split())) != " ".join(text.split()):
            text = "\n\n".join(fix(" ".join(x.split())) for x in text.split("\n\n"))
            LAYOUT_APPLIED.add((class_id, key, n))
            if notes is not None:
                notes.append(f"layout: words or cells of a class table are in the sentence ({old[:50]!r})")
    return text


def layout_unused(class_id: str) -> list[str]:
    return [f"layout fix not applied ({k}): {old[:60]!r}" for (c, k), fixes in LAYOUT_FIXES.items() if c == class_id for n, (old, _new) in enumerate(fixes) if (c, k, n) not in LAYOUT_APPLIED]


def layout_fixed(class_id: str, key: str, text: str) -> str:
    """The text with the table words that the layout runs into it taken out (`LAYOUT_FIXES`, the manifest's `[[layout_fix]]`); the paragraph breaks do not matter to
    the checks that use it."""
    flat = " ".join(text.split())
    for n, (old, new) in enumerate(LAYOUT_FIXES.get((class_id, key), [])):
        before = flat
        flat = re.sub(old[3:], new, flat) if old.startswith("re:") else flat.replace(old, new)
        if flat != before:
            LAYOUT_APPLIED.add((class_id, key, n))
    for er in ERRATA_FIXES.get((class_id, key), []):
        flat = flat.replace("\u2019", "'").replace(er["find"], er["replace"])      # (the text layer's apostrophe is a curly one)                       # the printed text as the errata has it: the sentences that it replaces are no loss
    return flat


def cut_tails(class_id: str, text: str) -> str:
    """The text without the end of an option's paragraph that print sets after a box (`TAIL_OF_LINKED`): it belongs to the link's own entry."""
    text = " ".join(text.split())
    for (c, _k), (marker, _eid) in TAIL_OF_LINKED.items():
        if c == class_id and marker in text:
            text = re.sub(re.escape(marker) + TAIL_ENDS.get((c, _k), r".*?\bincrements\."), "", text)
    return text


CLASS_TITLES: dict[str, set[str]] = {}


def class_titles(corpus: Path) -> set[str]:
    """The squashed titles of the base classes of the corpus: a class title in print (the Core Rulebook sets "MONK" over the same size as its subsections) ends the gap
    of the class before it."""
    key = str(corpus)
    if key not in CLASS_TITLES:
        CLASS_TITLES[key] = {fp.squash(m.group(1)) for p in (corpus / "entries" / "class").glob("*.md") if (m := re.search(r'^title = "([^"]+)"', p.read_text(encoding="utf-8")[:600], re.M))}
    return CLASS_TITLES[key]


def gap_blocks(blocks: list, win: list, lacking: set[str], stop: str | set[str] = "") -> list:
    """The blocks between the end of the class window (a subsection title ends it) and the next title that is a head the corpus lacks (`lacking`, read by
    `section_behind`), or the next large title: the sections that neither reading covers (the Witch's box "Witch's Familiar", p. 69)."""
    last = end_index(blocks, win)
    out = []
    for b in blocks[last + 1:]:
        if b.kind == "title" and not is_table_title(b.plain()) and (fp.squash(b.plain()) in lacking or b.size >= CLASS_TITLE_SIZE or (stop and fp.squash(b.plain()) in ({stop} if isinstance(stop, str) else stop))):
            break
        if b.kind == "para" and not is_table_para(b.plain()):
            out.append(b)
    return out


def gap_sections(blocks: list, win: list, lacking: set[str], stop: set[str]) -> list[tuple[str, list]]:
    """The sections behind the class features, up to the same end as `gap_blocks`: (title, [paragraphs]) ("Ex-Barbarians")."""
    last = end_index(blocks, win)
    out: list = []
    for b in blocks[last + 1:]:
        if b.kind == "title" and not is_table_title(b.plain()):
            if fp.squash(b.plain()) in lacking or b.size >= CLASS_TITLE_SIZE or fp.squash(b.plain()) in stop:
                break
            out.append((" ".join(b.plain().split()), []))
        elif b.kind == "para" and out and not is_table_para(b.plain()):
            out[-1][1].append(b)
    return out


# The lead-in of the section where the gap of a class ends (the Cleric's "Domains": "Clerics may select any two of the domains ..."): written as a `###` section of the class
# before `### Alternate Capstones`, under print's title with the key of the manifest's `[[class]] lead_key`; the list that follows is other entries'.
# One lead-in of a class: the section title (squashed), the title as print spells it (`heading`, where the text layer sets small capitals: "alChemist Formulae"), the key of
# the `###` section that the lead-in is written as (`key`; none when an entry holds it), the entry that holds it (`entry`: the Summoner's Eidolons are the entry of the eidolon)
# and the sentences that point at a table that the entry holds (`ok`). The manifest gives the lead-in of the title where the gap ends (`[[class]] gap_stop` with `lead_key`,
# `lead_title`, `lead_entry`, `lead_ok`) and others (`[[lead]]`: the spells of a class that follow its bloodlines).
LEADS: dict[str, list[dict]] = {}
for _c in MANIFEST.get("class", []):
    if any(k in _c for k in ("lead_key", "lead_title", "lead_entry", "lead_ok")):
        _t = _c.get("gap_stop") or GAP_STOP.get(_c["id"])
        if _t:
            LEADS.setdefault(_c["id"], []).append({"title": fp.squash(_t), "heading": _c.get("lead_title"), "key": _c.get("lead_key"), "entry": _c.get("lead_entry"), "ok": _c.get("lead_ok", []), "until": _c.get("lead_until", "")})
for _l in MANIFEST.get("lead", []):
    LEADS.setdefault(_l["class"], []).append({"title": fp.squash(_l["title"]), "heading": _l.get("heading"), "key": _l.get("key"), "entry": _l.get("entry"), "ok": _l.get("ok", []), "until": _l.get("until", "")})


# A list that print sets inside a feature and that a hub entry holds (the Hunter's animal foci: `ref/ability/animal-foci`): the class does not copy its items (ruling 52); the
# manifest's `[[hub_items]]` gives the class, the feature that the list stands in and the hub entry.
HUB_ITEMS: dict[str, list[dict]] = {}
for _h in MANIFEST.get("hub_items", []):
    HUB_ITEMS.setdefault(_h["class"], []).append(_h)


def hub_heads(corpus: Path, entry: str) -> set[str]:
    """The squashed heads of the bold-lead items of a hub entry ("**Bat (Su):**")."""
    text = (corpus / "entries" / (entry.removeprefix("ref/") + ".md")).read_text(encoding="utf-8")
    return {fp.squash(fp.ABILITY_TAG.sub("", re.sub(r"\s*\([^)]*\)\s*$", "", h))) for h in re.findall(r"^\*\*([^*\n]{2,80}?):\*\*", text, re.M)}


def hub_text(corpus: Path, class_id: str) -> str:
    return "\n".join((corpus / "entries" / (h["entry"].removeprefix("ref/") + ".md")).read_text(encoding="utf-8") for h in HUB_ITEMS.get(class_id, []))


def leads_of(class_id: str) -> list[dict]:
    """The lead-ins of a class: the manifest's, and the one of the title where its gap ends when the manifest has none for it."""
    out = list(LEADS.get(class_id, []))
    if class_id in GAP_STOP and not any(l["title"] == GAP_STOP[class_id] for l in out):
        out.append({"title": GAP_STOP[class_id], "heading": None, "key": None, "entry": None, "ok": []})
    return out


SPELL_LIST_PARA = re.compile(r"^\s*(?:\d+(?:st|nd|rd|th)|0)-Level\b[^:\u2014]*[:\u2014]")                       # "1st-Level Alchemist Formulae\u2014ant haul*, ..." or "1st-Level Shaman Spells: ...": the spell lists are spell data, not text of the class


def lead_in(blocks: list, win: list, stop_title: str, until: str = "") -> tuple[str, list] | None:
    """(title, [paragraphs]) of the section whose title ends the gap: the paragraphs between that title and the next title (the first of the list under it)."""
    last = end_index(blocks, win)
    out = None
    for b in blocks[last + 1:]:
        if b.kind == "title" and not is_table_title(b.plain()):
            if out is not None:
                break
            if fp.squash(b.plain()) == stop_title:
                out = (" ".join(b.plain().split()), [])
        elif b.kind == "para" and out is not None and not is_table_para(b.plain()) and not SPELL_LIST_PARA.match(b.plain()):
            if until and any(" ".join(x.plain().split()).endswith(until) for x in out[1]):
                break                                         # `lead_until`: the last words of the lead-in; the cells of a table and the spell list behind them are not text of it
            out[1].append(b)
    return out


def section_plain(text: str) -> str:
    """A section's text without links, italics, line breaks and the kind of quote: the words and stops as they stand."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text).replace("_", "").replace("*", "").replace("\u2019", "'")
    return " ".join(text.split())


def section_rewrites(corpus: Path, e, bk, blocks: list, rwin0: list, lacking: set[str], lines: list[str], region: tuple[int, int]) -> list[dict]:
    """The `###` sections behind the class features that print sets under the same title ("Ex-Barbarians") and whose text differs from print's: each is written from
    print (the links of the old text stay where their words are). A section with a table is left as it is."""
    stops = class_titles(corpus) | ({GAP_STOP[e.id]} if e.id in GAP_STOP else set())
    vocab = bk.vocab | {w.lower() for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", e.body)}
    out = []
    secs = gap_sections(blocks, rwin0, lacking | SECTIONS_BEHIND.get(e.id, set()), stops)
    lead_of: dict[int, dict] = {}                                  # the lead-ins that are written as sections: id of the paragraphs -> their lead
    for ld in leads_of(e.id):
        li = lead_in(blocks, rwin0, ld["title"], ld.get("until", "")) if ld["key"] else None
        if li and li[1]:
            secs = secs + [(ld["heading"] or li[0], li[1])]
            lead_of[id(li[1])] = ld
    for title, paras in secs:
        at = next((i for i in range(region[1], len(lines)) if (m := re.match(r"^### (.*?)(?: \{#[^}]+\})?\s*$", lines[i])) and fp.squash(m.group(1)) == fp.squash(title)), None)
        ld = lead_of.get(id(paras))
        if at is None and paras and ld is not None:        # the lead-in is not in the entry yet: a new section before the capstones
            pf = fp.PrintFeature(title, [b.runs for b in paras], paras[0].page)
            text, _lost, _notes = fp.print_md(pf, [], vocab, e.id)
            text = errata_fixed(e.id, ld["key"], text)             # a certain misprint of the lead-in (`[[errata]]`, owner ruling 9)
            before = next((i for i in range(region[1], len(lines)) if re.match(r"^### Alternate Capstones", lines[i])), None)
            if before is None:
                before = next((i for i in range(region[1], len(lines)) if re.match(r"^### ", lines[i])), len(lines))
            out.append({"head": f"### {title} {{#{ld['key']}}}", "line": before, "end": before, "insert": True, "old": "", "print": text.strip()})
            continue
        if at is None or not paras:
            continue
        end = next((i for i in range(at + 1, len(lines)) if re.match(r"^#{1,3} ", lines[i])), len(lines))
        old = "\n".join(lines[at + 1:end]).strip()
        if not old or any(ln.startswith("|") for ln in lines[at + 1:end]):
            continue
        pf = fp.PrintFeature(title, [b.runs for b in paras], paras[0].page)
        skey = (ld or {}).get("key") or fp.slugify(title)
        text, _lost, _notes = fp.print_md(pf, [], vocab, e.id)
        text = errata_fixed(e.id, skey, text)                             # a certain misprint (`[[errata]]`)
        if section_plain(text) == section_plain(old):
            continue                                                  # print's words, hyphens and stops as the corpus has them (the sentences of the corpus that print lacks make it differ too)
        links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", old)
        if links:
            text, unplaced, _ = fp.print_md(pf, links, vocab, e.id)
            text = errata_fixed(e.id, skey, text)
            fallback = []
            for label in unplaced:                                    # the words of the old link are not in print's sentence: the link goes on the title of its entry ("atones" -> "atonement")
                target = next(t for l, t in links if l == label)
                path = corpus / "entries" / (target.removeprefix("ref/") + ".md")
                tm = re.search(r'^title = "([^"]+)"', path.read_text(encoding="utf-8")[:600], re.M) if path.exists() else None
                if tm:
                    fallback.append((tm.group(1).lower(), target))
            if fallback:
                text, _, _ = fp.print_md(pf, [(l, t) for l, t in links if l not in unplaced] + fallback, vocab, e.id)
                text = errata_fixed(e.id, skey, text)
        out.append({"head": lines[at], "line": at, "end": end, "old": old, "print": text.strip()})
    return out


def written_options_of_book(corpus: Path, book: str | None) -> set[str]:
    """Entry IDs of class options in `book` whose ledger rows are all `written` (already converted from print, so no `covered_loosely` allowance)."""
    if not book:
        return set()
    tsv = co.tsv_file(corpus, book)
    if not tsv.exists():
        return set()
    by_entry: dict[str, list[str]] = {}
    for r in co.read_tsv(tsv):
        by_entry.setdefault(r["entry"], []).append(r["status"])
    return {eid for eid, statuses in by_entry.items() if statuses and all(s == co.LEDGER for s in statuses)}


def coverage_check(corpus: Path, e, items: list[dict], blocks: list, title, heads: list, lacking: set[str], region: tuple[int, int], lines: list[str], options: dict, own: dict) -> list[str]:
    """Print-coverage check (independent of the comparison's own reading): every printed sentence of the span of a feature, read from the blocks of the page
    without the table handling of `window`, must stand in the written text of the class. The feature holds otherwise, with the sentences in its notes.
    A sentence of a printed head that has no item (a box, a section of its own) must stand somewhere in the written entry (features, unlisted sections,
    the text outside the feature region)."""
    rwin0 = bold_option_heads(window(blocks, WINDOW_KEEP.get(e.id, frozenset()), raw=True, tail=table_tail(e.body), cell=table_last_cell(e.body), tables=WORD_TABLES.get(e.id, ())), set(option_names(options, own)))
    rwin = rwin0 + section_behind(blocks, rwin0, lacking | SECTIONS_BEHIND.get(e.id, set()))
    _, rpfs = fp.split_print([title] + rwin, [h for _, h, _ in heads] + option_names(options, own) + EXTRA_HEADS.get(e.id, []))
    written_opts = written_options_of_book(corpus, getattr(e, "book", None))
    linked_text = []
    unconverted_linked_text = []
    for x in items:
        for _, eid in x.get("links", []):                       # the text of a linked option is the text of its entry
            path = corpus / "entries" / (eid.removeprefix("ref/") + ".md")
            if path.exists():
                body_text = path.read_text(encoding="utf-8").split("\n+++\n", 1)[-1]
                linked_text.append(body_text)
                if eid not in written_opts:
                    unconverted_linked_text.append(body_text)
    union = "\n".join([feature_text(x) for x in items if not x.get("drop")] + lines[:region[0]] + lines[region[1]:] + linked_text + [hub_text(corpus, e.id)])
    cells = table_words(e.body)
    linked = {fp.namekey(n) for x in items for n, _ in x.get("links", [])}      # an item of an option list that has an entry of its own: its text is that entry's
    gap = gap_blocks(blocks, rwin0, lacking | SECTIONS_BEHIND.get(e.id, set()), class_titles(corpus) | {GAP_STOP.get(e.id, "")} - {""})
    gap_text = cut_tails(e.id, " ".join(" ".join(b.plain().split()) for b in gap))
    gap_lost = lost_sentences(gap_text, union, cells)
    problems: list[str] = []
    if gap_lost and not items:
        problems.append(f"{len(gap_lost)} printed sentences between the class features and the next head that the corpus lacks, and no feature to hold: " + " | ".join(s[:70] for s in gap_lost[:3]))
    if gap_lost and items:
        host = next((x for x in items if not x.get("drop")), items[0])
        host["status"] = "hold"
        host["notes"].insert(0, f"print sections between the class features and the next head that the corpus lacks are not in the written entry ({len(gap_lost)} sentences): "
                             + " | ".join(s[:70] for s in gap_lost[:3]))
        host["lost"] = gap_lost
    for ld in leads_of(e.id):                                     # a gap stop must not swallow the lead-in of the section it stops at (review of #389)
        lead = lead_in(blocks, rwin0, ld["title"], ld.get("until", ""))
        if lead and lead[1]:
            lead_union = union + ("\n" + (corpus / "entries" / (ld["entry"].removeprefix("ref/") + ".md")).read_text(encoding="utf-8") if ld["entry"] else "")
            lead_lost = lost_sentences(layout_fixed(e.id, ld["key"] or "", " ".join(" ".join(b.plain().split()) for b in lead[1])), lead_union, cells)
            lead_lost = [x for x in lead_lost if x not in ld["ok"]]
            if lead_lost and items:
                host = next((x for x in items if not x.get("drop")), items[0])
                host["status"] = "hold"
                host["lead_lost"] = host.get("lead_lost", []) + lead_lost
                host["notes"].insert(0, f"the lead-in of the section `{lead[0]}` (where the gap check stops) is not in the written entry ({len(lead_lost)} sentences): " + " | ".join(x[:70] for x in lead_lost[:3]))
    for pf in rpfs:
        name = fp.head_text(pf.head)
        if fp.namekey(fp.ABILITY_TAG.sub("", name)) in linked or fp.namekey(name) in linked:
            continue
        it = (next((x for x in items if not x.get("drop") and fp.namekey(fp.ABILITY_TAG.sub("", x["head"])) == fp.namekey(fp.ABILITY_TAG.sub("", name))), None)
              or next((x for x in items if not x.get("drop") and stem(x["head"]) == stem(name)), None))        # the head of the same name first ("Phantoms" is the box, "Phantom" the feature)
        lost = lost_sentences(layout_fixed(e.id, it["key"] if it else fp.slugify(fp.ABILITY_TAG.sub("", name)), cut_tails(e.id, print_text(pf))), feature_text(it) if it else "", cells)
        if os.environ.get("COVDEBUG") and lost:
            print("COV", e.id, repr(name), "->", it["key"] if it else None, "|", [s[:90] for s in lost][:6])
        lost = lost_sentences(" ".join(lost), union, cells) if it is None else [s for s in lost if s in lost_sentences(s, union, cells)]
        lost = [s for x in lost for s in [(" ".join(junk_free(x, cells)) or x)] if not covered_loosely(s, " ".join(unconverted_linked_text))]      # only unconverted linked options keep import wording
        if lost:
            if it is None:
                it = next((x for x in items if x.get("unlisted")), items[0] if items else None)
            if it is not None:
                it["status"] = "hold"
                it["notes"].insert(0, f"print sentences that the written text lacks ({len(lost)}): " + " | ".join(s[:70] for s in lost[:3]))
                it["lost"] = lost
            else:
                problems.append(f"{len(lost)} printed sentences of `{name}` are not in the entry and no feature holds them: " + " | ".join(s[:70] for s in lost[:3]))
    return problems


def printed_opening(e, win: list) -> tuple[str, str]:
    """(the title, the text) of the printed paragraphs over the first printed head of the class features that the entry lacks ("The following are class features of
    the inquisitor.", set under the title "Class Features"): the inventory of the opening (review of #379, 2026-11-27). Empty when the entry has them."""
    first = next((n for n, b in enumerate(win) if b.kind == "para" and (hc := fp.head_candidate(b)) and hc[2]), None)
    if not first:
        return "", ""
    text = " ".join(" ".join(b.plain().split()) for b in win[:first] if b.kind == "para" and not is_table_para(b.plain()))
    if not text.strip() or not co.print_lost(text, plain_text(e.body)):
        return "", ""
    title = next((" ".join(b.plain().split()) for b in reversed(win[:first]) if b.kind == "title"), "Class Features")       # every class chapter sets its features under the title "Class Features"
    return title, text


def compare_class(corpus: Path, e, bk, cache: dict, options: dict | None = None, decisions: dict | None = None, pdf: Path | None = None) -> dict:
    """The comparison of one base class, as a plan for the writer: one item per `####` head of the class (its key, print's head text, print's text and
    status), the print heads that the corpus has no head for (`extra`), the heads that print does not have (`missing`), and the items of option lists
    (owner call 4: an item that has an entry of its own is a link, the feature keeps print's lead-in)."""
    region = feature_region(e.body)
    if region is None or not e.page.isdigit():
        return {"items": [], "extra": [], "missing": [], "window": 0, "problems": ["no `####` head, or no page"], "region": None}
    if e.id in {"ref/class/monk", "ref/class/unchained-monk"} and pdf is not None:
        monk_removal_problem = ""
        monk_book = "core-rulebook" if e.id == "ref/class/monk" else "pathfinder-unchained"
        specs = [s for s in MANIFEST.get("geometry_table", []) if s["class"] == e.id and s["book"] == monk_book]
        main_spec = next((s for s in specs if s["region"][1] < 500), None)
        spec = next((s for s in specs if s["region"][1] >= 500), None)
        main_table = []
        reading_main = False
        for line in e.body.splitlines():
            if line.startswith("|1st|"):
                reading_main = True
                main_table.append([re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", c.strip()) for c in line.strip("|").split("|")])
            elif reading_main and line.startswith("|") and re.match(r"\|\d+(?:st|nd|rd|th)\|", line):
                main_table.append([re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", c.strip()) for c in line.strip("|").split("|")])
                if line.startswith("|20th|"):
                    break
        table, active = [], False
        if e.id == "ref/class/monk":
            for line in e.body.splitlines():
                if line.startswith("#### Unarmed Strike"):
                    active = True
                elif active and line.startswith("#### "):
                    break
                elif active and re.match(r"\|\d", line):
                    table.append([c.strip() for c in line.strip("|").split("|")])
            expected = table[1:] if table and table[0][0].casefold() == "level" else table
            damage_spec = next((w for w in WORD_TABLES.get(e.id, []) if w["title"] == "Small or Large Monk Unarmed Damage"), None)
            if not expected or damage_spec is None or expected != damage_spec["rows"]:
                expected = []
        else:
            damage_spec = next((w for w in WORD_TABLES.get(e.id, []) if w["title"] == "Small or Large Monk Natural Damage"), None)
            expected = damage_spec["rows"] if damage_spec else []
        if spec and main_spec and expected and len(main_table) == int(main_spec["expected_rows"]):
            main_result = monk_main_page(bk, pdf, main_spec, main_table)
            damage_result = monk_damage_page(bk, pdf, spec, expected)
            # The title/header and both adjoining prose boundaries must remain uniquely identifiable.
            page = int(main_spec["pdf_page"])
            raw = [''.join(v for v, _, _ in fp.runs_of(item[3])).strip() for item in bk.pages.get(page, [])]
            anchors = (("Table 3–10: Monk", "Unarmed Strike", "Small or Large Monk Unarmed Damage", "Bonus Feat:")
                       if e.id == "ref/class/monk" else
                       ("Table 1–2: Monk", "Small or Large Monk Natural Damage", "Evasion (Ex): At 2nd level, a monk can avoid damage from"))
            if main_result is not None and damage_result is not None and all(raw.count(anchor) == 1 for anchor in anchors):
                pages = dict(bk.pages)
                page_items = bk.pages[page]
                damage_remove = verified_table_fragments(page_items, poppler_words(pdf, page)[1], spec, expected)
                if damage_remove is None:
                    return {"items": [], "extra": [], "missing": [], "window": 0, "problems": ["damage table became ambiguous during read-only comparison"], "region": region}
                header_remove = (core_monk_table_header_fragments(page_items)
                                 if e.id == "ref/class/monk" else
                                 unchained_monk_table_header_fragments(page_items))
                if header_remove is None:
                    return {"items": [], "extra": [], "missing": [], "window": 0,
                            "problems": [f"{e.title} continuation coordinates or residual table headers were ambiguous; no table fragments removed"],
                            "region": region}
                # Keep the verified Small/Large damage table intact in the page XML so `window` / `cut_word_table`
                # matches its full `layer_header + rows` sequence and substitutes its `WORDTABLE` Markdown table.
                remove = main_result[1] | header_remove
                pages[page] = [item for i, item in enumerate(page_items) if i not in remove]
                bk = dataclasses.replace(bk, pages=pages)
            else:
                monk_removal_problem = "hold: main and damage table regions or adjoining anchors were ambiguous; no Monk table body removed"
        else:
            monk_removal_problem = "hold: Monk table geometry or row count was not verified; no table body removed"
    else:
        monk_removal_problem = ""
    lines = e.body.split("\n")
    heads = corpus_heads(lines, region)
    own = class_groups(corpus, e.id)
    page = int(e.page)
    blocks = lowercase_titles_as_paras(fp.read_blocks(bk, page, min(page + 24, max(bk.pages))))
    first_own = next((n for n, b in enumerate(blocks) if b.kind == "title" and fp.squash(b.plain()) == fp.squash(e.title)), None)
    if first_own:
        blocks = blocks[first_own:]              # the page row is where the class starts: the end of the class before it (the Fighter's features on the Monk's page) is not this class's window
    class_tail = table_tail(e.body)
    opt_names = set(option_names(options or {}, own))
    win = bold_option_heads(window(blocks, WINDOW_KEEP.get(e.id, frozenset()), tail=class_tail, cell=table_last_cell(e.body), tables=WORD_TABLES.get(e.id, ())), opt_names)
    # the heads that print marks with a star before the tag ("Blinding Strike* (Ex): ..."): the text layer's head has no star
    starred_heads = {fp.namekey(m.group(1)) for b in win if b.kind == "para"
                     if (m := re.match(r"^\s*([A-Z][^:*]{2,45}?)\*\s*(?:\((?:Ex|Su|Sp)[^)]*\))?\s*:", b.plain()))}
    title = fp.Para("title", [(e.title, True, False)], page, 0, 20)
    expected = [h for _, h, _ in heads] + option_names(options or {}, own) + EXTRA_HEADS.get(e.id, [])
    _, pfs = fp.split_print([title] + win, expected)
    printed = {fp.namekey(fp.head_text(f.head)): fp.head_text(f.head) for f in pfs}
    # a corpus head that print sets as the title of a section behind the class features ("Patron Spells" over the patrons of the Witch, p. 70): that
    # section is read as the text of the head
    lacking = {fp.squash(fp.ABILITY_TAG.sub("", h)) for _, h, _ in heads if fp.namekey(h) not in printed and not any(stem(ph) == stem(h) for ph in printed.values())}
    win = win + section_behind(blocks, win, lacking | SECTIONS_BEHIND.get(e.id, set()))
    _, pfs = fp.split_print([title] + win, expected)
    printed = {fp.namekey(fp.head_text(f.head)): fp.head_text(f.head) for f in pfs}
    names = {}                                                    # key -> the name that the pseudo body gives the head
    for _, text, key in heads:
        want = PRINT_NAMES.get((e.id, key))
        if want is None and fp.namekey(text) not in printed:
            want = next((ph for ph in printed.values() if stem(ph) == stem(text)), None)       # "Proficiency" for "Proficiencies"
        names[key] = (want or text).rstrip(":").strip()            # "Order (Ex):" is a name without its colon (a name that ends in one is no feature name)
    pseudo_lines = []
    in_section = False
    for ln in lines[region[0]:region[1]]:
        if re.match(r"^#{5,} ", ln):
            in_section = True                                      # an unlisted section of an earlier write: written again from print, not part of the text of the feature
            continue
        if in_section and not HEAD_RE.match(ln):
            continue
        in_section = False
        m = HEAD_RE.match(ln)
        pseudo_lines.append(f"**{names[m.group(2) or fp.slugify(fp.ABILITY_TAG.sub('', m.group(1)))]}**" if m else ln)
    pseudo = "\n".join(pseudo_lines)
    probe = {fp.namekey(h) for h in (fp.head_of_para(p_) for p_ in win) if h}                  # as the print comparison reads the import: a row that print sets as a head is split off
    _, feats_all = fp.parse_import(pseudo, probe)
    feats = [f for f in feats_all if not f.pseudo]
    if len(feats) != len(heads):
        problems = [f"{len(heads)} heads but {len(feats)} features read from them"]
        if monk_removal_problem:
            problems.append(monk_removal_problem)
        return {"items": [], "extra": [], "missing": [], "window": len(win), "problems": problems, "region": region}
    e2 = dataclasses.replace(e, body=pseudo)
    old_heads = fp.ITALIC_HEADS.get(e.id)
    fp.ITALIC_HEADS[e.id] = list(old_heads or []) + option_names(options or {}, own) + EXTRA_HEADS.get(e.id, [])      # the options of the class's groups are heads even when print sets them in a plain run
    try:
        res = fp.compare_entry(e2, [title] + win, bk)
    finally:
        if old_heads is None:
            fp.ITALIC_HEADS.pop(e.id, None)
        else:
            fp.ITALIC_HEADS[e.id] = old_heads
    by_span = {r["span"]: r for r in res["rows"] if r["span"]}
    if monk_removal_problem:
        res.setdefault("problems", []).append(monk_removal_problem)
    items, missing = [], []
    all_spans = {f.span_sha() for f in feats_all}
    for (line, text, key), f in zip(heads, feats):
        r = by_span.get(f.span_sha())
        if r is None or "head not printed" in r["notes"]:
            missing.append(key)
            items.append({"key": key, "line": line, "head": text, "print": "", "status": "hold", "notes": ["head not printed"]})
        else:
            status, notes = r["status"], list(r["notes"])
            dec = (decisions or {}).get((e.id, key))
            if dec and dec[0] == "print" and status == "hold":
                status = "print"
                notes.append(f"decision: {dec[1]}")
            head, text = r["head"], r["print"]
            tag = re.match(r"^_?\(((?:Ex|Su|Sp)(?:(?:, or |, and |, | or | and )(?:Ex|Su|Sp))*)\)_?:\s*", text)       # the tag may be set in italics: "_(Ex)_:" (the Rogue's Master Strike, p. 70)
            if tag:                                       # the tag of the head ("Summon Monster I" "(Sp):") stands in the first run: it belongs to the head
                head = f"{head} ({tag.group(1)})" if not re.search(r"\((?:Ex|Su|Sp)[^)]*\)\s*$", head) else head
                text = text[tag.end():]
            text = apply_layout(e.id, key, text, notes)
            text = with_word_tables(e.id, text)
            text = errata_fixed(e.id, key, text, notes)
            leak = TABLE_LEAK.search(" ".join(text.split()))
            if leak:                                      # cells of a class table in the sentence: a layout fix (`LAYOUT_FIXES`) must name them
                status = "hold"
                notes.append(f"cells of a class table are in the text: ...{' '.join(text.split())[max(0, leak.start() - 40):leak.end() + 30]}...")
            cut = co.incomplete_paragraph(text)
            pre_cut = status
            if cut:                                       # the completeness guard: the window ended, or a table stands in the sentence
                status = "hold"
                notes.append(f"print text may be cut at a page or column break: ...{cut}")
            items.append({"key": key, "line": line, "head": head, "print": text, "status": status, "notes": notes, "pre_cut": pre_cut if cut else None})
    ends = [h[0] for h in heads[1:]] + [region[1]]
    for (ln, _txt, _key), end, it in zip(heads, ends, items):
        it["corpus"] = "\n".join(lines[ln + 1:end])
    for n, it in enumerate(items):
        if "head not printed" not in it["notes"]:
            continue
        later = LATER_FEATURES.get((e.id, it["key"]))
        if later is not None:
            # a feature of a later printing than the owner's copy that the corpus keeps (owner ruling 68, the Shifter): the text is the manifest's, `scripts/errata.tsv` has its `keep` row
            it["print"], it["status"] = later["text"].strip(), "print"
            it["notes"] = [f"not in the owner's printing; the corpus's revised text is kept (later printing; owner ruling 68)"]
            continue
        refs = references(corpus, e.id, it["key"])
        prev = next((x for x in reversed(items[:n]) if "head not printed" not in x["notes"]), None)
        if not refs:
            it["drop"] = True                                     # nothing points at the key: print sets the text inside another feature, written once, there
            it["status"] = "print"
            it["notes"] = [f"dropped: no trade or link points at `{it['key']}`; print sets its text inside the feature above it"]
        elif prev is not None and prev["print"]:
            paras = prev["print"].split("\n\n")
            if len(paras) > 1:
                k = split_between(paras, prev["corpus"], it["corpus"])
                prev["print"], it["print"] = "\n\n".join(paras[:k]), "\n\n".join(paras[k:])
                it["status"] = "hold"
                it["notes"] = [f"print sets this head's text inside `{prev['key']}` (split by the corpus text); referenced by {refs[:3]}"]
                it["split_from"] = prev["key"]
                dec = (decisions or {}).get((e.id, it["key"]))
                if dec and dec[0] == "print":
                    it["status"] = "print"
                    it["notes"].append(f"decision: {dec[1]}")
    extra, options = [], options or {}                          # the items of an option list are collected, then linked from one group
    last = None
    # keys that an unlisted section must not take: the keys of the heads, and the anchors outside the feature region (a rerun finds the unlisted sections of
    # an earlier write inside the region, which the write replaces)
    outside = "\n".join(lines[:region[0]] + lines[region[1]:])
    head_keys = {k for _, _, k in heads}
    taken = set(re.findall(r"\{#([^}]+)\}", outside)) | head_keys | {fp.slugify(fp.ABILITY_TAG.sub("", t_)) for _, t_, _ in heads}
    title_heads = {fp.squash(b.plain()) for b in win if b.kind == "title"}
    new_after: dict[str, str | None] = {}
    problems_extra: list[str] = []
    new_items: list[tuple[str | None, dict]] = []                # (key of the item before it in print, the unlisted section)
    head_spans = {f.span_sha() for f in feats}
    box_spans = {f.span_sha(): key for (_ln, _tx, key), f in zip(heads, feats) if (e.id, key) in BOX_HEADS}
    in_box = None
    for r in res["rows"]:
        if r["span"] and r["span"] in box_spans:
            in_box = box_spans[r["span"]]                           # a box inside a list: the list goes on after it, under the feature that it belongs to
            continue
        if r["span"] and in_box and r["span"] in all_spans and r["span"] not in head_spans:
            # a row that the box's body made (its label "Daring Act:"): the box's own paragraph; where the text layer runs the end of the interrupted paragraph into it, that goes back to the host
            box, bit = BOX_HEADS[(e.id, in_box)], next(x for x in items if x["key"] == in_box)
            body_text, tail_text = r["print"].strip(), ""
            marker = box.get("tail_marker")
            if marker and marker in body_text:
                body_text, tail_text = body_text[:body_text.index(marker)].rstrip(), body_text[body_text.index(marker):].strip()
            label = r["head"].rstrip(":").strip()
            bit["print"] = bit["print"].rstrip() + f"\n\n**{label}:** " + body_text
            bit["status"] = "print"
            bit["notes"].append(f"the box's run-in paragraph `{label}` is part of its text")
            host = next((sec for _a, sec in new_items if sec["key"] == box.get("host")), None)
            if tail_text and host is not None:
                host["print"] = host["print"].rstrip() + " " + tail_text
                host["notes"].append(f"print sets the end of this feature after the box `{bit['head']}`")
            elif tail_text:
                bit["status"] = "hold"
                bit["notes"].append(f"the end of the interrupted paragraph has no host: {tail_text[:60]}")
            continue
        if r["span"] and r["span"] in head_spans:
            in_box = None
        if r["span"] and r["span"] in all_spans:
            if fp.squash(r["head"]) in SECTIONS_BEHIND.get(e.id, set()) and r["print"].strip() and fp.slugify(r["head"].rstrip(":").strip()) not in head_keys:
                # a row of the corpus (its code of conduct, under the proficiencies) that print sets as a paragraph of its own behind the last feature
                head = r["head"].rstrip(":").strip()
                key = fp.slugify(head)
                status, notes = r["status"], list(r["notes"]) + ["printed behind the class features, a row of the proficiencies in the corpus: an unlisted section"]
                if key in taken:
                    status = "hold"
                    notes.append(f"the new key `{key}` is a key of the class already")
                taken.add(key)
                new_items.append((items[-1]["key"], {"key": key, "line": -1, "head": head, "print": r["print"], "status": status, "notes": notes,
                                                      "level": 4, "unlisted": True}))
            last = r
            continue
        it = next((x for x in items if last is not None and x["head"] == last["head"]), None)
        opt = own_candidates(options.get(fp.namekey(r["head"])) or [], own, it["key"] if it else "")
        if opt and it is not None:                                  # an item of an option list that has its own entry (in a group of this class): a link under the feature
            it.setdefault("candidates", []).append((r["head"].rstrip("*").strip(), opt))      # the star after a name is print's book marker (ruling 26): the link replaces it
            it.setdefault("opt_print", {})[r["head"].rstrip("*").strip()] = r["print"]
            if (e.id, it["key"]) in KEY_MARKS and fp.namekey(fp.ABILITY_TAG.sub("", r["head"])) in starred_heads:
                it.setdefault("starred", set()).add(r["head"].rstrip("*").strip())              # ... unless the feature's intro explains the star (`KEY_MARKS`)
            continue
        if "head printed, not in the import" in " ".join(r["notes"]) and not is_table_para(r["head"]):
            # a printed head that the corpus lacks: an unlisted section, one level below the feature (a sub-head, ruling 15) or a rules box at the level
            # of the features (a sidebar title, ruling 41), with a new explicit key that no key of the class has
            head = r["head"]
            key = NEW_KEYS.get((e.id, fp.squash(head)), fp.slugify(fp.ABILITY_TAG.sub("", head)))      # `[[new_key]]`: a printed head that repeats the title of a head of the corpus gets a key of its own
            host_key = (items[next((n for n, x in enumerate(items) if last is not None and x["head"] == last["head"]), len(items) - 1)]["key"]) if items else ""
            if any(h["feature"] == host_key and fp.squash(fp.ABILITY_TAG.sub("", head)) in hub_heads(corpus, h["entry"]) for h in HUB_ITEMS.get(e.id, [])):
                continue                                          # an item of a list that a hub entry holds: not copied (ruling 52)
            if (e.id, key) in BOX_AS_SECTION:
                if not re.search("^" + re.escape(BOX_AS_SECTION[(e.id, key)]) + r"\s*$", outside, re.M):
                    problems_extra.append(f"the box `{key}` is not the section `{BOX_AS_SECTION[(e.id, key)]}` of the corpus")
                continue                                          # the box is the corpus section `###`: written once, there (its text is checked by the coverage check)
            status, notes = r["status"], list(r["notes"])
            if key in taken:
                status = "hold"
                notes.append(f"the new key `{key}` is a key of the class already")
            taken.add(key)
            cut = co.incomplete_paragraph(r["print"])
            if cut:
                status = "hold"
                notes.append(f"print text may be cut at a page or column break: ...{cut}")
            prev = next((x for x in items if last is not None and x["head"] == last["head"]), None)
            after = prev["key"] if prev else (new_after.get(last["head"]) if last is not None else None)       # a section after an unlisted section stands after the same feature
            new_after[r["head"]] = after
            new_items.append((after, {"key": key, "line": -1, "head": head, "print": r["print"], "status": status, "notes": notes,
                                                          "level": 4 if fp.squash(head) in title_heads else 5, "unlisted": True}))
            if (e.id, key) not in PLACE_UNDER:
                last = r                                         # a sidebar that stands inside a list (the Witch's familiar box in the major hexes) leaves the list open
    for it in items:
        if it.get("candidates"):
            it["links"], unsure = pick_options(it.pop("candidates"), {n: i for (c, n), i in OPTION_PICKS.items() if c == e.id}, e.id.rsplit("/", 1)[1])
            it["links"] = [(repair_ligature(corpus, n, i), i) for n, i in it["links"]]
            if e.id in LINK_IF_SAME:
                kept = []
                for n, i in it["links"]:
                    txt = next((v for k, v in (it.get("opt_print") or {}).items() if fp.squash(k) == fp.squash(n)), "")      # (the link's name was repaired at a ligature: "Ref lexive")
                    if option_same_rule(corpus, e.id, n, i, txt):
                        kept.append((n, i))
                        continue
                    # the entry of this option holds other rules than print's (an older book's): the printed name is no link, and print's text stays under the feature (data #405)
                    pkey = fp.slugify(fp.ABILITY_TAG.sub("", n))
                    if pkey in taken:
                        it["status"] = "hold"
                        it["notes"].append(f"the new key `{pkey}` of the option `{n}` is a key of the class already")
                    taken.add(pkey)
                    new_items.append((it["key"], {"key": pkey, "line": -1, "head": n, "print": apply_layout(e.id, pkey, txt, None), "status": "print", "level": 5, "unlisted": True,
                                                  "notes": [f"the entry `{i}` has other rules than print's: the option stays plain text with print's words (interim rule, data #405)"]}))
                it["links"] = kept
            if unsure:
                it["status"] = "hold"
                it["notes"].insert(0, "option names with more than one entry of the class's groups: " + ", ".join(unsure))
        if re.search(r"[a-z][A-Z]", it["head"]) and fp.namekey(it["head"]) in {fp.namekey(t_) for _, t_, _ in heads}:
            it["head"] = next(t_ for _, t_, _ in heads if fp.namekey(t_) == fp.namekey(it["head"]))      # small capitals in the text layer ("Patron sPells")
    box_rewrites: list[dict] = []
    for after, sec in list(new_items):
        tail_to = SIDEBAR_TAILS.get((e.id, sec["key"]))
        if tail_to:
            # a sidebar that the corpus has as a section of its own after the class features (`### Fall from Grace`): not a second copy. The paragraph after
            # the box in the text layer is the end of the feature that the box interrupts; it goes back there. The rest of the box must be the section's text.
            sect = re.search(r"^### " + re.escape(sec["head"]) + r"\s*\n(.*?)(?=^### |\Z)", e.body, re.M | re.S | re.I)
            sents = re.split(r"(?<=[.!?])[\"\u201d\u2019)]*\s+", sec["print"].strip())
            host = next((x for x in items if x["key"] == tail_to), None)
            marker = SIDEBAR_MARKERS.get((e.id, sec["key"]))
            if marker and host is not None and marker in sec["print"]:
                # the marker names where the host's paragraph goes on; the box is what stands before it, and the section of the corpus is written from it (ruling 10: the
                # corpus's sentences that print lacks go)
                box_text, host["print"] = box_tail_split(sec["print"], marker, host["print"], re.findall(r"\[([^\]]+)\]\(([^)]+)\)", host.get("corpus", "")))
                host["notes"].append(f"print sets the last sentences of this feature after the box `{sec['head']}`")
                if host.get("pre_cut") and not co.incomplete_paragraph(host["print"]):
                    host["notes"] = [n for n in host["notes"] if not n.startswith("print text may be cut")]          # the tail completes the paragraph
                    host["status"] = host["pre_cut"]
                if sect:
                    at_line = e.body[:sect.start()].count("\n")
                    old_links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", sect.group(1))
                    box_text = errata_fixed(e.id, sec["key"], box_text)
                    box_text, _ = fp.apply_links(box_text, old_links) if old_links else (box_text, [])          # the links of the old text stay where their words are
                    box_rewrites.append({"head": e.body.split("\n")[at_line], "line": at_line, "end": at_line + sect.group(0).count("\n"), "old": sect.group(1).strip(), "print": box_text})
                if sect:
                    new_items.remove((after, sec))
                    continue
                sec["print"] = box_text                               # a box that the corpus has not: it stays an unlisted section, and the end of the host's paragraph is back with the host
                sec["notes"].append(f"the last words of the box are the end of `{host['key']}`")
            else:
                cut = sidebar_tail_cut(sents, sect.group(1)) if sect else None
                if cut is None or host is None:
                    sec["status"] = "hold"
                    sec["notes"].append(f"the box does not match the section `### {sec['head']}` of the corpus")
                    continue
                tail = " ".join(sents[cut:])
                host["print"] = host["print"].rstrip() + "\n\n" + tail
                host["notes"].append(f"print sets the last sentences of this feature after the box `{sec['head']}`")
                new_items.remove((after, sec))
                continue
        placed = PLACE_UNDER.get((e.id, sec["key"]))
        if placed:
            after, sec["level"] = placed
        at = next((n for n, x in enumerate(items) if x["key"] == after), len(items) - 1)
        while at + 1 < len(items) and items[at + 1].get("unlisted"):
            at += 1                                              # after the sections that already follow the feature, in print order
        sec["print"] = errata_fixed(e.id, sec["key"], apply_layout(e.id, sec["key"], sec["print"], sec["notes"]), sec["notes"])        # the layout fixes of the manifest apply to an unlisted section as to a feature (after the box tails above took their markers)
        items.insert(at + 1, sec)
    missing = [i["key"] for i in items if "head not printed" in i["notes"] and not i.get("drop") and not i.get("split_from")]      # a head that no rule resolved
    for it in items:
        tail_of = TAIL_OF_LINKED.get((e.id, it["key"]))
        if tail_of and tail_of[0] in it["print"]:
            cut = it["print"].index(tail_of[0])
            it["notes"].append(f"the end of the paragraph ({tail_of[0]}...) is the end of `{tail_of[1]}`, a link: it belongs to that entry, not here")
            it["print"] = it["print"][:cut].rstrip()
    for pm in PARA_TO_HOST.get(e.id, []):
        src = next((x for x in items if x["key"] == pm["key"]), None)
        host = next((x for x in items if x["key"] == pm["host"]), None)
        if src is None or host is None or pm["marker"] not in src["print"]:
            problems_extra.append(f"the paragraph `{pm['marker'][:40]}` of `{pm['key']}` is not there, or its host `{pm['host']}` is not")
            continue
        at_ = src["print"].index(pm["marker"])
        joiner = " " if not co.paragraph_complete(host["print"].strip().split("\n\n")[-1]) else "\n\n"        # the end of a sentence that the host's text stops in goes on in the same paragraph
        tail_ = src["print"][at_:].strip()
        if pm.get("lower_first") and joiner == " ":
            tail_ = tail_[:1].lower() + tail_[1:]                  # the layout fix made the first word of the tail a sentence start, for the coverage check; it is the middle of a sentence
        host["print"] = host["print"].rstrip() + joiner + tail_
        src["print"] = src["print"][:at_].rstrip()
        host["notes"].append(f"print sets this paragraph behind `{pm['key']}`; it applies to the whole feature")
    for tl in TEXT_LINKS.get(e.id, []):
        tgt = next((x for x in items if x["key"] == tl["key"]), None)
        if tgt is None:
            problems_extra.append(f"the text link `{tl['text']}` has no feature `{tl['key']}`")
            continue
        if f"]({tl['entry']})" not in tgt["print"]:
            ital = re.compile(r"(?<![\w\[])_" + re.escape(tl["text"]) + r"_(?!\w)")                 # an italic name: the link goes inside the italics, as the corpus's other entries have it
            if ital.search(tgt["print"]):
                tgt["print"], lost_ = ital.sub(lambda m: f"_[{tl['text']}]({tl['entry']})_", tgt["print"], count=1), []
            else:
                tgt["print"], lost_ = fp.apply_links(tgt["print"], [(tl["text"], tl["entry"])])
            if lost_:
                problems_extra.append(f"the words `{tl['text']}` of the link to `{tl['entry']}` are not in `{tl['key']}`")
    rwin_keep = bold_option_heads(window(blocks, WINDOW_KEEP.get(e.id, frozenset()), raw=True, tail=table_tail(e.body), cell=table_last_cell(e.body)), set(option_names(options or {}, own)))
    rewrites = section_rewrites(corpus, e, bk, blocks, rwin_keep, lacking, lines, region) + box_rewrites
    for rw in sorted(rewrites, key=lambda x: -x["line"]):
        if rw.get("insert"):
            lines[rw["line"]:rw["line"]] = [rw["head"], "", rw["print"], ""]
        else:
            lines[rw["line"] + 1:rw["end"]] = ["", rw["print"], ""]                  # the check reads the section as it is written
    for it_ in items:
        spliced = spliced_cells(e.body, feature_text(it_)) if not it_.get("drop") else []
        if spliced:
            it_["status"] = "hold"
            it_["notes"].append(f"a Special cell of the class table stands in the text (a layout fix of the manifest must take it out): {spliced[0]!r}")
            problems_extra.append(f"`{it_['key']}`: a Special cell of the class table stands in the text: {spliced[0]!r}")
    cov_problems = coverage_check(corpus, e, items, blocks, title, heads, lacking, region, lines, options or {}, own)
    opening = printed_opening(e, win)
    unresolved = {i["key"] for i in items if "head not printed" in i["notes"] and not i.get("drop") and not i.get("split_from")}
    problems = [x for x in res["problems"] if not (x.startswith("head not printed: ") and fp.slugify(x.split(": ", 1)[1]) not in unresolved and
                                                    not any(fp.namekey(i["head"]) == fp.namekey(x.split(": ", 1)[1]) and "head not printed" in i["notes"] for i in items))]
    return {"items": items, "extra": extra, "missing": missing, "window": len(win), "problems": problems + problems_extra + cov_problems + errata_unused(e.id) + layout_unused(e.id), "region": region, "opening": opening, "body": "\n".join(lines), "rewrites": rewrites,
            "levels": fp.class_table_levels(corpus, e.id, cache)}


def bulletize(text: str) -> str:
    """The printed bullets of a paragraph as a Markdown list (ruling 45): the text layer sets each bullet as an italic run "_\u2022 Fatigued_: The target ...", all of
    them in the paragraph of the lead-in. The lead-in stays a paragraph; each bullet is an item "- Fatigued: The target ..."."""
    out = []
    for para in text.split("\n\n"):
        plain_bullets = re.split(r"(?:^|\s)\u2022\s+(?=_[^_]+_:)", para)
        if len(plain_bullets) > 1:                    # "\u2022 _Arms_: The target ..." (the bullet is a plain run, the name an italic one: Targeted Strike, p. 58)
            if plain_bullets[0].strip():
                out.append(plain_bullets[0].strip())
            items = []
            for b in plain_bullets[1:]:
                m = re.match(r"_([^_]+)_:\s*(.*)$", " ".join(b.split()), re.S)
                items.append(f"- {m.group(1).strip()}: {m.group(2).strip()}" if m else "- " + " ".join(b.split()))
            if out and out[-1].startswith("- "):
                out[-1] += "\n" + "\n".join(items)       # the bullets that print sets as paragraphs of their own are one list
            else:
                out.append("\n".join(items))
            continue
        if out and out[-1].startswith("- ") and re.fullmatch(r"This [^.]{0,60}\.", para.strip()):
            out[-1] += " " + para.strip()                 # the sentence that goes on the last bullet ("This is a mind-affecting effect.")
            continue
        para = re.sub(r"_\u2022\s+", "_\u2022 ", para)
        if "_\u2022 " not in para:
            out.append(para)
            continue
        lead, *bullets = re.split(r"\s*_\u2022 ", para)
        if lead.strip():
            out.append(lead.strip())
        items = []
        for b in bullets:
            m = re.match(r"([^_]*)_:\s*(.*)$", " ".join(b.split()), re.S)
            items.append(f"- {m.group(1).strip()}: {m.group(2).strip()}" if m else "- " + " ".join(b.split()))
        out.append("\n".join(items))
    return "\n\n".join(out)


def feature_text(it: dict) -> str:
    """The text under a head: print's paragraphs; the items of an option list that have entries of their own are links after the lead-in."""
    text = re.sub(r"_([,;.:)]+) __(?=\s)", r"\1_", bulletize(it["print"].strip()))       # an empty emphasis after a punctuation mark: the punctuation belongs to the italics
    if it.get("links"):
        text += "\n\n" + "\n".join(f"- [{name}]({eid})" + ("\\*" if name in it.get("starred", ()) else "") for name, eid in it["links"])
    return text


# The headings that structure a page and are no class features (`NOT_FEATURE_HEADINGS` of the app's `check_features.rs`): they stay out of `features`.
NOT_FEATURE_HEADINGS = {fp.squash(x) for x in (
    "Size", "Speed", "Attack", "AC", "Ability Scores", "Companion Type", "Prerequisites", "Effect", "Use", "Cost", "Action", "Bonus Spells", "Bonus Feats",
    "Weapon and Armor Proficiency", "Skills", "Alignment", "Weapon and Armor Proficiencies", "Weapon Proficiencies", "Armor Proficiency", "Armor Proficiencies",
    "Skill Ranks per Level", "Class Skills", "Armor Proficiency and Class Skills")}
# Level-4 sections that print sets behind the class features: sections of the page, no class features: (class entry, key)
NOT_CLASS_FEATURES = ({(c["id"], fp.slugify(t)) for c in MANIFEST.get("class", []) for t in c.get("sections_behind", [])} | set(BOX_HEADS)
                      | {(c["id"], k) for c in MANIFEST.get("class", []) for k in c.get("not_features", [])})        # `[[class]] not_features`: heads that are run-in sub-heads of a feature, not features        # the manifest's `sections_behind`: the Antipaladin's and the Paladin's
LEVEL_LEAD = re.compile(r"^(?:starting at |beginning at |starting with |at )(\d+)(?:st|nd|rd|th)\s+level\b", re.I)


def level_lead(text: str) -> int | None:
    """The level of an "At Nth level" or "Starting at Nth level" lead at the start of a paragraph (the app's `level_lead`)."""
    m = LEVEL_LEAD.match(text.strip())
    return int(m.group(1)) if m else None


def class_features(class_id: str, body: str, levels: dict[str, int]) -> list[tuple[str, int | None]]:
    """The `features` of a class, read from its body: (key, level) for each `####` head with its explicit anchor, in body order. A scaffold heading
    (proficiencies, skills) and a section that print sets behind the features are left out. The level is the one of an "At Nth level" lead in the
    first paragraph (the checker holds a stated level to it), else the lowest level at which the Special column of the class table lists the feature
    (`class_table_levels`; ruling 57), else none."""
    region = feature_region(body)
    if region is None:
        return []
    lines = body.split("\n")
    out: list[tuple[str, int | None]] = []
    for line, head, key in corpus_heads(lines, region):
        if fp.squash(fp.ABILITY_TAG.sub("", head)) in NOT_FEATURE_HEADINGS or (class_id, key) in NOT_CLASS_FEATURES:
            continue
        para = []
        for ln in lines[line + 1:region[1]]:
            if not ln.strip():
                if para:
                    break
                continue
            para.append(ln.strip())
        lead = level_lead(" ".join(para))
        out.append((key, lead if lead else levels.get(fp.first_level_key(head))))
    return out


def with_features(front: str, features: list[tuple[str, int | None]]) -> str:
    """The front matter with the `features` of the class as the last rows of `[fields]` (the rows of a class end the front matter; an earlier list is replaced)."""
    front = re.sub(r"^features = \[\n(?:  \{[^\n]*\},\n)*\]\n?", "", front.strip("\n") + "\n", flags=re.M).rstrip("\n")
    items = "".join("  { anchor = \"%s\"%s },\n" % (a, f", level = {l}" if l else "") for a, l in features)
    return front + "\nfeatures = [\n" + items + "]\n"


def settled(plan: dict) -> bool:
    return bool(plan["items"]) and not plan["extra"] and not plan["missing"] and not plan.get("problems") and all(i["status"] in ("print", "draft") for i in plan["items"] if not i.get("drop"))


def converted_body(body: str, plan: dict) -> str:
    """The class body with the text under each head replaced by print's, the head as print has it with the key written out, the class table and every
    other line as they were (rule 3 of AGENTS.md: no key moves)."""
    lines = body.split("\n")
    a, b = plan["region"]
    out = []
    title, text = plan.get("opening") or ("", "")
    if text:
        # print's lead-in of the class features, under print's title. When the class table already has that title as its heading (`### Class Features` over the table: a second
        # heading of the same text would give two headings one anchor, #397, and an explicit key on the old one would move its key `sec-class-features`), the lead-in follows
        # the table under that heading, which holds the features as well
        same = next((n for n in range(a - 1, -1, -1) if title and lines[n].strip() == f"### {title}"), None)
        if same is not None:
            out += [text, ""]
        else:
            out += ([f"### {title} {{#{fp.slugify(title)}}}", ""] if title else []) + [text, ""]
    for it in plan["items"]:
        if it.get("drop"):
            continue
        out += ["#" * it.get("level", 4) + f" {it['head']} {{#{it['key']}}}", "", feature_text(it), ""]
    return "\n".join(lines[:a] + out + lines[b:]) if plan["items"] else body


def keys_that_move(class_id: str, old_body: str, new_body: str, plan: dict) -> list[str]:
    """The heading keys of the old body that the new body lacks, apart from the dropped heads (nothing points at them) and the keys of a box that the corpus has
    as a section (`BOX_AS_SECTION`). A key is public (AGENTS rule 3): the write stops when one would move."""
    gone = co.heading_keys(old_body) - co.heading_keys(new_body)
    allowed = {"sec-" + it["key"] for it in plan["items"] if it.get("drop")} | {it["key"] for it in plan["items"] if it.get("drop")}
    allowed |= {k for (c, k) in BOX_AS_SECTION if c == class_id}
    return sorted(gone - allowed)


def run_compare(args) -> int:
    corpus = Path(args.corpus).resolve()
    book = args.book
    fp.configure_book(book)
    pdf = fp.find_pdf(Path(args.books), fp.publication_title(corpus, book))
    if not pdf:
        raise SystemExit(f"no copy of the book {book} under {args.books}")
    bk = fp.load_book(fp.book_xml(pdf, Path(args.cache)))
    co.install_split([x.title for x in co.load_class_options(corpus)])
    options = option_title_keys(corpus)
    wanted = set(args.classes.split(",")) if args.classes else None
    total, cache, written = Counter(), {}, 0
    plans = []
    for e in co.load_entries(corpus, "class", book):
        if not e.id.startswith("ref/class/") or (wanted and e.id.rsplit("/", 1)[1] not in wanted):
            continue
        use_geometry_pdf = (book == "pathfinder-unchained" and e.id == "ref/class/unchained-monk") or (
            book == "core-rulebook" and e.id == "ref/class/monk"
        )
        plans.append((e, compare_class(corpus, e, bk, cache, options, class_decisions(corpus, book), pdf=pdf if use_geometry_pdf else None)))
    # the other books are read after the class pages (reading another book first changes how the window of a class page is read)
    load_other_books(corpus, args.books, args.cache, book)
    for e, plan in plans:
        other_book_sections(e.id, plan["items"])
        c = Counter(x["status"] for x in plan["items"])
        total.update(c)
        links = sum(len(x.get("links", [])) for x in plan["items"])
        print(f"{e.id}: window {plan['window']} blocks; " + ", ".join(f"{k} {v}" for k, v in sorted(c.items()))
              + f"; heads not printed {len(plan['missing'])}; print heads not in the corpus {len(plan['extra'])}" + (f"; option links {links}" if links else ""))
        for x in plan["items"]:
            if x["status"] == "hold":
                print(f"    hold {x['head'][:34]}: {(x['notes'] or [''])[0][:100]}")
        for pr_ in plan.get("problems", []):
            print(f"    problem: {pr_[:200]}")
        if plan["extra"]:
            print("    print heads not in the corpus: " + ", ".join(plan["extra"][:8]))
        if plan.get("opening", ("", ""))[1]:
            print(f"    the entry lacks print's opening over the first head ({plan['opening'][0] or 'no title'}): {plan['opening'][1][:90]}")
        if args.write and settled(plan):
            body2 = converted_body(plan.get("body") or e.body, plan)
            moved = keys_that_move(e.id, e.body, body2, plan)
            if moved:
                raise SystemExit(f"{e.id}: the heading keys {moved} would move (only a dropped head without a reference may go)")
            front2 = with_features(e.front, class_features(e.id, body2, plan.get("levels", {}))) if WRITE_FEATURES else e.front.strip("\n") + "\n"
            co.write_atomic(e.path, "+++\n" + front2 + "+++\n" + body2)
            written += 1
            print("    written")
    print("total: " + ", ".join(f"{k} {v}" for k, v in sorted(total.items())) + (f"; {written} classes written" if args.write else ""))
    if args.write and written and args.checker:
        import subprocess
        subprocess.run([args.checker, "fmt", str(corpus)], check=True)
    return 0


def self_test() -> int:
    ok, bad = 0, []

    def eq(a, b, what):
        nonlocal ok
        if a == b:
            ok += 1
        else:
            bad.append(f"{what}: {a!r} != {b!r}")

    body = "Intro.\n\n### Class Features and Spells Per Day\n\n|Level|\n| --- |\n|1st|\n\n#### Spells {#spells}\n\n**Ability:** A.\n\n#### Mystery {#mystery}\n\nB.\n\n### Alternate Capstones\n\nC.\n"
    r = feature_region(body)
    eq(body.split("\n")[r[0]:r[1]][0], "#### Spells {#spells}", "the region starts at the first head")
    eq("### Alternate Capstones" in "\n".join(body.split("\n")[r[0]:r[1]]), False, "the region ends at the next ### heading")
    eq(feature_region("No heads here.\n"), None, "a class with no head has no region")
    eq((stem("Weapon and Armor Proficiencies"), stem("Weapon  and  Armor  Proficiency")), ("weapon and armor proficiency",) * 2, "a head in the plural and in the singular, with double spaces, is one head")
    eq(stem("Oracle's Curse (Ex)"), "oracle's curse", "a tag is not part of the stem")
    cl = "Intro.\n\n### Class Features\n\n|L|\n\n#### Weapon and Armor Proficiencies {#weapon-and-armor-proficiencies}\n\n**Weapons:** Simple.\n\n#### Mystery {#mystery}\n\nOld.\n\n### Alternate Capstones\n\nC.\n"
    reg = feature_region(cl)
    eq([(h, k) for _, h, k in corpus_heads(cl.split("\n"), reg)], [("Weapon and Armor Proficiencies", "weapon-and-armor-proficiencies"), ("Mystery", "mystery")], "the heads of the region with their keys")
    plan = {"region": reg, "items": [{"key": "weapon-and-armor-proficiencies", "head": "Weapon and Armor Proficiency", "print": "Oracles are proficient with simple weapons.", "status": "print"},
                                     {"key": "mystery", "head": "Mystery", "print": "Each oracle draws.", "status": "print", "links": [("Clouded Vision", "ref/oraclecurse/clouded-vision")]}],
            "extra": [], "missing": []}
    nb = converted_body(cl, plan)
    eq(("#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}" in nb, "**Weapons:**" in nb, "- [Clouded Vision](ref/oraclecurse/clouded-vision)" in nb, "### Alternate Capstones" in nb),
       (True, False, True, True), "owner calls 1, 2 and 4: print's head with the old key, no invented row, an option item as a link, the rest of the class as it was")
    eq("\n\n### Alternate Capstones" in nb, True, "a blank line stands before the next heading")
    eq(co.heading_keys(cl) <= co.heading_keys(nb), True, "no heading key of the class moves")
    eq(pick_options([("Concussive bomb", [("ref/discovery/concussive-bomb", "alchemist-discovery")])])[0], [("Concussive bomb", "ref/discovery/concussive-bomb")], "an option name has no star in its link text")
    eq(pick_options([("Clouded Vision", [("ref/oraclecurse/clouded-vision", "oracle-curse")]), ("Tongues", [("ref/shamanhex/tongues", "shaman-hex"), ("ref/oraclecurse/tongues", "oracle-curse")]),
                     ("Lame", [("ref/oraclecurse/lame", "oracle-curse")])])[0],
       [("Clouded Vision", "ref/oraclecurse/clouded-vision"), ("Tongues", "ref/oraclecurse/tongues"), ("Lame", "ref/oraclecurse/lame")], "owner call 4: a title that two groups share is linked from the group of the list")
    eq(LAYOUT_FIXES[("ref/class/cleric", "channel-energy")][0][1], "dealt or healed", "a known layout fix names the words of the table that the layer ran into a sentence")
    eq(WRITE_FEATURES, True, "owner call 5 answered: the `features` are written")
    body = "#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}\n\nAre proficient.\n\n#### Mystery {#mystery}\n\nAt 1st level, an oracle.\n\n#### Bomb (Su) {#bomb}\n\nA\nbomb.\n\n#### Spells {#spells}\n\nAt 4th level, an antipaladin casts.\n\n#### Code of Conduct {#code-of-conduct}\n\nText.\n\n### Next\n"
    eq(class_features("ref/class/oracle", body, {fp.first_level_key("Mystery"): 3, fp.first_level_key("Bomb"): 2}),
       [("mystery", 1), ("bomb", 2), ("spells", 4), ("code-of-conduct", None)], "a stated level wins over the class table, the table gives the level otherwise, scaffold heads are left out")
    eq(class_features("ref/class/antipaladin", body, {})[-1][0], "spells", "a section behind the features is no feature")
    eq(with_features("id = \"x\"\n[fields]\nskill_ranks = \"2\"\n", [("a", 1), ("b", None)]), 'id = "x"\n[fields]\nskill_ranks = "2"\nfeatures = [\n  { anchor = "a", level = 1 },\n  { anchor = "b" },\n]\n', "features are the last rows of the front")
    eq(with_features(with_features("[fields]\nx = 1\n", [("a", 1)]), [("a", 1)]), with_features("[fields]\nx = 1\n", [("a", 1)]), "an earlier list is replaced, not doubled")
    eq(re.match(r"^_?\(((?:Ex|Su|Sp)[^)]*)\)_?:\s*", "_(Ex)_: Upon reaching 20th level, a rogue").group(1), "Ex", "the tag of a head that print sets in italics (the Rogue's Master Strike) is found")
    eq(re.match(r"^\(((?:Ex|Su|Sp)[^)]*)\):\s*", "(Sp): Starting at 1st level, a summoner").group(1), "Sp", "the tag that print leaves in the first run is found")
    eq((settled(plan), settled(dict(plan, extra=["X"])), settled(dict(plan, missing=["mystery"]))), (True, False, False), "a class is written all or nothing")
    P = fp.Para
    # the Core Rulebook's base classes (phynics/cast-iron#540, the Core Rulebook round)
    eq(runs_after([("abc", True, False), ("defgh", False, True)], 4), [("efgh", False, True)], "the runs of a paragraph from a character on keep their style")
    body_t = "|Level|Base Attack Bonus|Special|\n| --- | --- | --- |\n|19th|+19|Armor mastery|\n|20th|+20|[Damage reduction](ref/rule/damage-reduction) 5/-, Rage power|\n"
    eq(table_last_cell(body_t), "Damage reduction 5/-, Rage power", "the whole Special cell of the last row, without its link")
    cols = [P("title", [("Class Features", True, False)], 31, 1, 18), P("para", [("Fast Movement (Ex): A barbarian is fast.", False, False)], 31, 1),
            P("title", [("Table 3-2: Barbarian", True, False)], 32, 0, 23), P("para", [("Special", False, False)], 32, 1), P("para", [("Fast movement, rage", False, False)], 32, 1),
            P("para", [("Mighty rage, Rage power encounter or combat. If a barbarian falls unconscious.", False, False)], 32, 1)]
    eq([b.plain() for b in window(cols, cell="Mighty rage, Rage power")], ["Fast Movement (Ex): A barbarian is fast.", "encounter or combat. If a barbarian falls unconscious."],
       "the Special column that print sets beside a table is no text; the last cell in front of the broken sentence goes")
    cells_head = P("para", [("Base Attack Fort Ref Will Level Bonus Save Save Save ", True, False), (" 1st +1 +2 +0 +0 20th +20/+15/+10/+5 +12 +6 +6 ", False, False), ("Rage (Ex)", True, False),
                            (": A barbarian can call upon inner reserves of strength. Starting at 1st level, a barbarian can rage.", False, False)], 32, 0)
    eq(window([P("title", [("Class Features", True, False)], 31, 1, 18), cells_head])[0].runs[0][:2], ("Rage (Ex)", True), "the bold head after the cells of a table stays a head")
    eq(bulletize("The swashbuckler chooses a part.\n\n\u2022 _Arms_: The target drops an item.\n\n\u2022 _Head_: The target is confused.\n\nThis is a mind-affecting effect.\n\n\u2022 _Legs_: The target is prone. \u2022 _Torso_: The target is staggered."),
       "The swashbuckler chooses a part.\n\n- Arms: The target drops an item.\n- Head: The target is confused. This is a mind-affecting effect.\n- Legs: The target is prone.\n- Torso: The target is staggered.",
       "bullets that print sets as paragraphs of their own, with a plain bullet and an italic name, are one list; the sentence after a bullet goes on it")
    eq(errata_fixed("ref/class/arcanist", "consume-spells", "She cannot do it, just as if she had used it to cast a spell. Doing this adds points."),
       "She cannot do it, just as if she had used it to cast a spell. She can use this ability a number of times per day equal to her Charisma modifier (minimum 1). Doing this adds points.",
       "a change of the Paizo errata is written in print's place (the manifest's `[[errata]]`)")
    eq(errata_fixed("ref/class/arcanist", "consume-spells", "A text without the printed words."), "A text without the printed words.", "an errata change that finds no place changes nothing")
    eq(layout_fixed("ref/class/arcanist", "spellbooks", "spells found in other wizards\u2019 spellbooks to her own"), "spells found in wizards' or other arcanists' spellbooks to her own",
       "the printed text of a feature is read with the errata, so the sentence that the errata replaces is no loss")
    eq(layout_fixed("ref/class/cleric", "channel-energy", 'dealt 4 4+1 4+1 \u2014 Note: "+1" represents the domain spell slot or healed is equal'), "dealt or healed is equal", "table cells and their note are taken out of the sentence")
    eq(lost_sentences("These bonuses increase every three levels thereafter (6th, 9th, 12th, 15th, and 18th level).", "These bonuses increase every three levels thereafter (6th, 9th, 12th, 15th, and 18th level)."), [],
       "a list of ordinals in a sentence is no table: it stands as printed")
    eq(pick_options([("Combat Swipe", [("ref/talent/combat-swipe", "rogue-talent"), ("ref/talent/combat-swipe-unchained-rogue", "rogue-talent")])], None, "unchained-rogue")[0], [("Combat Swipe", "ref/talent/combat-swipe-unchained-rogue")],
       "an Unchained class prefers the sibling entry of its own (`-unchained-rogue`)")
    eq(pick_options([("Combat Swipe", [("ref/talent/combat-swipe", "rogue-talent"), ("ref/talent/combat-swipe-unchained-rogue", "rogue-talent")])], None, "rogue")[0], [("Combat Swipe", "ref/talent/combat-swipe")],
       "the Rogue links the plain entry, not the Unchained Rogue's sibling (`-rogue` is the end of `-unchained-rogue` too)")
    eq(pick_options([("Guarded Stance (Ex)", [("ref/ragepower/guarded-stance", "rage-power"), ("ref/ragepower/guarded-stance-stance", "rage-power")])]), ([], ["Guarded Stance (Ex)"]),
       "two entries of a name in one group stay unsure")
    eq(pick_options([("Guarded Stance (Ex)", [("ref/ragepower/guarded-stance", "rage-power"), ("ref/ragepower/guarded-stance-stance", "rage-power")])], {"guardedstance": "ref/ragepower/guarded-stance"}),
       ([("Guarded Stance (Ex)", "ref/ragepower/guarded-stance")], []), "the manifest's pick settles it")
    gb = [P("title", [("Class Features", True, False)], 1, 0, 18), P("para", [("A.", False, False)], 1, 0), P("para", [("Gap text.", False, False)], 1, 0),
          P("title", [("MONK", True, False)], 1, 0, 18), P("para", [("Monk text.", False, False)], 1, 0)]
    eq([x.plain() for x in gap_blocks(gb, gb[:2], set(), {"monk"})], ["Gap text."], "the gap of a class ends at the title of the next class")
    eq([x.plain() for x in gap_blocks(gb, gb[:2], set(), set())], ["Gap text.", "Monk text."], "without the stop it runs on into the next class")
    wt = {"class": "x", "title": "Favored Terrains", "kind": "list", "header": [], "rows": [["Jungle"], ["Plains"]], "after": "favored enemy, master hunter", "token": "WORDTABLE9Z"}
    wt2 = {"class": "x", "title": "Enemies", "kind": "table", "header": ["Type", "Type"], "rows": [["Aberration", "Plant"]], "token": "WORDTABLE8Z"}
    eq(word_table_md(wt), "- Jungle\n- Plains", "a column of single cells is a list (ruling 45)")
    eq(word_table_md(wt2), "|Type|Type|\n| --- | --- |\n|Aberration|Plant|", "a table with a header is a Markdown table (ruling 62)")
    printed = P("para", [("Jungle  Plains favored enemy, master hunter  ", False, False), ("Hunter's Bond (Ex)", True, False), (": At 4th level.", False, False)], 65, 1)
    eq([x[0] for x in cut_word_table(printed, wt)[0]], ["  ", "Hunter's Bond (Ex)", ": At 4th level."], "the words of the table and the class table's words behind it are cut, the bold head stays")
    eq(cut_word_table(P("para", [("Jungle", False, False)], 65, 1), wt), ([], ["Plains", "favored", "enemy,", "master", "hunter"]), "a table that goes on in the next paragraph owes its last words")
    eq(cut_word_table(P("para", [("Jungle Swamp Plains", False, False)], 65, 1), wt), None, "words that are not the typed table's are not cut (the check that the table is print's)")
    ww = [P("title", [("Class Features", True, False)], 64, 1, 18), P("para", [("Intro.", False, False)], 64, 1), P("title", [("Enemies", True, False)], 64, 1, 18),
          P("para", [("Type Type Aberration Plant ", False, False), ("Track (Ex)", True, False), (": A ranger tracks.", False, False)], 64, 1)]
    eq([b.plain().strip() for b in window(ww, tables=[wt2])], ["Intro.", "WORDTABLE8Z.", "Track (Ex): A ranger tracks."], "a word table in the window is a paragraph of its token, the text behind it a paragraph of its own")
    eq([b.plain().strip() for b in window(ww, tables=[wt2], raw=True)], ["Intro.", "Track (Ex): A ranger tracks."], "the coverage reading leaves the table out")
    wt3 = {"class": "x", "title": "Small or Large Monk Natural Damage", "kind": "table",
           "header": ["Level", "Damage (Small Monk)", "Damage (Large Monk)"],
           "layer_header": ["Damage", "Damage", "Level", "(Small Monk)", "(Large Monk)"],
           "rows": [["1st\u20133rd", "1d4", "1d8"], ["20th", "2d8", "4d8"]], "token": "WORDTABLE7Z"}
    ww3 = [P("title", [("Class Features", True, False)], 16, 0, 18),
           P("para", [("Unarmed Strike (Ex)", True, False), (": The damage for Small or Large monks is listed below.", False, False)], 16, 0),
           P("title", [("Small or Large Monk Natural Damage", True, False)], 16, 0, 21),
           P("para", [(" Damage Damage Level (Small Monk) (Large Monk) 1st\u20133rd 1d4 1d8 20th 2d8 4d8", True, False)], 16, 0),
           P("para", [("Evasion (Ex)", True, False), (": At 2nd level.", False, False)], 16, 0)]
    eq([b.plain().strip() for b in window(ww3, tables=[wt3])],
       ["Unarmed Strike (Ex): The damage for Small or Large monks is listed below.", "WORDTABLE7Z.", "Evasion (Ex): At 2nd level."],
       "a word table with layer_header matches its bold PDF header and rows cleanly")
    eq([b.plain().strip() for b in window(ww3, tables=[wt3], raw=True)],
       ["Unarmed Strike (Ex): The damage for Small or Large monks is listed below.", "Evasion (Ex): At 2nd level."],
       "raw mode drops the word table without leaving a bold header fragment")
    eq(with_word_tables("x", "A.\n\nWORDTABLE8Z.\n\nB."), "A.\n\nWORDTABLE8Z.\n\nB.", "no table of the class: the text stays")
    _cm_items = [
        (708, 108, 53, "weapons cannot use such weapons as part of a f lurry of ", 333),
        (762, 122, 61, "<b>Unarmed Strike</b>", 93),
        (1050, 108, 53, "strikes than a normal person would, as shown above on ", 333),
        (708, 468, 53, "Table 3\u201310. The unarmed damage values listed on Table ", 333),
        (844, 482, 69, "Small or Large Monk Unarmed Damage", 261),
        (1032, 482, 61, "<b>Bonus Feat:</b>", 69),
        (108, 122, 69, "Table 3\u201310: Monk", 117),
        (133, 122, 70, "<b> </b>", 36),
        (133, 133, 70, "<b> Base     </b>", 230),
        (151, 166, 70, "<b>Attack </b>", 35),
        (151, 216, 70, "<b>Fort  Ref  Will </b>", 96),
        (151, 492, 70, "<b>Flurry of Blows </b>", 80),
        (151, 614, 70, "<b>Unarmed </b>", 51),
        (151, 682, 70, "<b>AC </b>", 17),
        (151, 730, 70, "<b>Fast</b>", 21),
        (169, 122, 70, "<b>Level  Bonus  Save Save Save  Special </b>", 254),
        (169, 492, 70, "<b>Attack </b>", 45),
        (169, 527, 70, "<b>Bonus </b>", 46),
        (169, 613, 70, "<b>Damage* Bonus Movement</b>", 155),
        (205, 122, 71, "   ", 14),
        (673, 122, 71, "*The value shown is for Medium monks. See below for Small or Large monk damage.", 423),
    ]
    eq(core_monk_table_header_fragments(_cm_items), set(range(6, len(_cm_items))),
       "Core Monk Table 3\u201310 header/footnote/blank filter selects only table-band fragments when anchors are unique")
    eq(core_monk_table_header_fragments(_cm_items[:-1]), None,
       "Core Monk Table 3\u201310 filter fails closed when the footnote is missing")
    # the Advanced Class Guide's hybrid classes (phynics/cast-iron#540)
    eq([l["title"] for l in leads_of("ref/class/bloodrager")], ["bloodragerbloodlines", "bloodragerspells"], "a class has the lead-in of the title where its gap ends and the ones that follow")
    eq(bool(SPELL_LIST_PARA.match("1st-Level Shaman Spells: Arcane mark, bleed.")) and bool(SPELL_LIST_PARA.match("0-Level Alchemist Formulae\u2014acid splash")) and not SPELL_LIST_PARA.match("Shamans gain access to the following spells."), True,
       "the spell lists under a lead-in are spell data (both forms), the lead-in sentences are not")
    eq(prose_after_cells("1 \u2014 \u2014 \u2014 2 \u2014 \u2014 \u2014 3 1 \u2014 \u2014 If an ally has her own rage class ability, she may use the Strength, Constitution, and Will saving throw bonuses of her own."),
       "If an ally has her own rage class ability, she may use the Strength, Constitution, and Will saving throw bonuses of her own.", "a sentence that names the Will saving throw is no header of a table")
    eq(section_plain("A [paladin](ref/class/paladin) who _atones_ for her deeds"), "A paladin who atones for her deeds", "a section's text without links and italics")
    for ob in MANIFEST.get("other_book", []):
        eq(bool(ob["section"]) and all(x["key"] and x["head"] and x["text"] for x in ob["section"]), True, f"manifest: the sections of {ob['class']} are complete")
    for kind in ("class", "layout_fix", "option_pick", "other_book"):
        for x in MANIFEST.get(kind, []):
            cid = x.get("id") or x["class"]
            if (HERE.parent / "entries" / "class").exists():
                eq((HERE.parent / "entries" / (cid.removeprefix("ref/") + ".md")).exists(), True, f"manifest: {cid} is a class entry")
    P = fp.Para
    ent = type("E", (), {"body": "### Class Features and Spells Per Day\n\n#### Spells {#spells}\n\nAn oracle casts divine spells."})()
    win2 = [P("para", [("The following are the class features of the oracle.", False, False)], 42, 1), P("para", [("Spells", True, False), (": An oracle casts divine spells.", False, False)], 42, 1)]
    eq(printed_opening(ent, win2), ("Class Features", "The following are the class features of the oracle."), "the printed lead-in of the class features that the entry lacks is found (review of #379)")
    ent2 = type("E", (), {"body": ent.body + "\n\nThe following are the class features of the oracle."})()
    eq(printed_opening(ent2, win2), ("", ""), "a lead-in that the entry has is no loss (a rerun adds nothing)")
    eq(printed_opening(ent, win2[1:]), ("", ""), "no paragraph over the first head: nothing to add")
    blocks = [P("title", [("Oracle", True, False)], 42, 1, 38), P("title", [("Class Features", True, False)], 42, 1, 18),
              P("para", [("Spells: A.", False, False)], 42, 1), P("title", [("Table 2–5: Oracle", True, False)], 44, 0, 24), P("para", [("1st +0", False, False)], 44, 0),
              P("para", [("Orisons: B.", False, False)], 45, 0), P("title", [("Alternate Capstones", True, False)], 46, 0, 18), P("para", [("Late.", False, False)], 46, 0)]
    eq([b.plain() for b in window(blocks)], ["Spells: A.", "1st +0", "Orisons: B."], "the window runs over a table (its title is no text) and ends at the next title")
    side = blocks[:3] + [P("title", [("Fall From Grace", True, False)], 46, 0, 24), P("para", [("Sidebar.", False, False)], 46, 0), P("title", [("Ex-Antipaladins", True, False)], 46, 0, 18)]
    eq([b.plain() for b in window(side)], ["Spells: A.", "Fall From Grace", "Sidebar."], "a sidebar title (larger) does not end the window, the next subsection does")
    eq(window([blocks[0]]), [], "a page without the Class Features title has no window")
    eq((prose_after_cells("6 6 6 6 6 6 due to encumbrance. At 5th level, you are immune to fatigue."), prose_after_cells("1st +0 +0 +0 +2 Mystery, oracle's curse, orisons 3 \u2014 \u2014")),
       ("due to encumbrance. At 5th level, you are immune to fatigue.", ""), "a sentence that the cells ran into stays, a table row with words in its cells does not")
    cutp = [P("para", [("A damage remains", False, False)], 44, 0), P("para", [("with the summoner. Effects", False, False)], 45, 0), P("para", [("Next: B.", True, False)], 45, 0)]
    eq([b.plain() for b in join_across_tables(cutp)], ["A damage remains with the summoner. Effects", "Next: B."], "a sentence that a table broke is joined, a new paragraph is not")
    mixed = P("para", [("Witch's Familiar (Ex)", True, False), (": At 1st level, a witch forms a bond.", False, False), ("    Spells per Day 0", True, False), (" 3 1 \u2014 \u2014 \u2014 \u2014 \u2014 \u2014 \u2014", False, False)], 67, 0)
    eq([x.plain() for x in split_table_runs(mixed)], ["Witch's Familiar (Ex): At 1st level, a witch forms a bond."], "a paragraph with prose and then a table keeps its prose")
    eq(split_table_runs(P("para", [("Plain: text.", False, False)], 1, 0)), None, "a paragraph without a table header run is left")
    eq((is_table_para("6 6 6 6 6 6 6 6 6"), is_table_para("1st +0 +0 +0 +2 Mystery, oracle's curse, orisons 3 \u2014 \u2014 \u2014"), is_table_para("Base Attack Fort Ref Will Level Bonus Save Save Save Special"),
        is_table_para("An oracle casts divine spells drawn from the cleric spell lists.")), (True, True, True, False), "the cells of a class table are no text of a feature")
    # the coverage check and the table handling (review of #373, #384)
    eq(sentences("Short one. 1st. 4 4 3 3. It cannot. This sentence has enough letters to count."),
       ["Short one.", "It cannot.", "This sentence has enough letters to count."], "short prose sentences are checked; bare ordinals and cell runs are not")
    eq(lost_sentences("The character can use this ability. It cannot.", "The character can use this ability."), ["It cannot."], "a dropped short sentence is a loss (#384)")
    eq(lost_sentences("The character can use this ability. It cannot.", "The character can use this ability. It cannot."), [], "a short sentence that stands in the written text is covered")
    eq(lost_sentences("Whenever an inquisitor uses her judgment ability, she can invoke true judgment. Regardless of whether the save is made, the target is immune for 24 hours.",
                      "Whenever an inquisitor uses her judgment ability, she can invoke true judgment."),
       ["Regardless of whether the save is made, the target is immune for 24 hours."], "a sentence that the written text lacks is lost (a cut in the middle of a paragraph)")
    eq(lost_sentences("This ability 4 4 3 3 is the equivalent of a spell of a level equal to one-third the level.", "This ability is the equivalent of a spell of a level equal to one-third the level."),
       [], "cells inside a sentence are no words of it")
    eq(lost_sentences("(Sp): Starting at 1st level, a summoner can cast summon monster.", "Starting at 1st level, a summoner can cast summon monster."), [], "the tag of a head stands in the head")
    eq(lost_sentences("Spells per Day 1 2 3 4 5 6 7 8 Whenever an inquisitor uses her judgment ability, she can invoke true judgment.", "Whenever an inquisitor uses her judgment ability, she can invoke true judgment.", {"spells"}),
       [], "a sentence behind the cells of a table is there when its words are")
    eq(last_cell_end("20th +15/+10/+5 +12 +6 +12 Unholy champion are determined for 24 hours".split()), 4, "the cells end after the numbers that follow the 20th of the last row, not at a number of the sentence")
    eq(last_cell_end("a b 3 4 c 24 hours".split()), 5, "without a last row, the last numeric token")
    eq(table_tail("|Level|Base Attack Bonus|Special|\n| --- | --- | --- |\n|1st|+0|Alchemy|\n|20th|+15|Grand discovery, x|\n\n|Level|0|1st|\n|20th|9|5|\n"), "Grand discovery", "the tail is the Special cell of the first table only")
    pb = fp.Para("para", [("+15/+10/+5 +12 +12 +6 Grand discovery Acid bomb*: When it", False, False)], 1, 0, 0)
    eq(strip_leading_cells(pb, "Grand discovery").plain(), "Acid bomb*: When it", "the last cells of a table and its last Special cell in front of a head go")
    eq(strip_leading_cells(fp.Para("para", [("Final revelation Deaf: You cannot hear", False, False)], 1, 0, 0), "Final revelation").plain(), "Deaf: You cannot hear", "the Special cell alone in front of a head goes")
    eq(strip_leading_cells(fp.Para("para", [("Unholy champion are determined", False, False)], 1, 0, 0), "Unholy champion"), None, "a tail in front of a lowercase word is a sentence that goes on")
    eq(strip_leading_cells(fp.Para("para", [("Spells per Day", True, False), (" away but closer", False, False)], 1, 0, 0), "").plain(), " away but closer", "the bold header of a table goes")
    eq((is_table_para("1 + 1 per 3 levels"), is_table_para("1st 2nd 3rd 4th"), is_table_para("Spells per Day"), is_table_para("6 6 6 6 6 6 5 5 4")), (False, True, True, True), "a progression in a sentence is no cells; ordinals and headers are")
    eq(bulletize("Choose from these. _\u2022 Fatigued_: The target is [fatigued](ref/misc/fatigued). _\u2022\nShaken_: The target is shaken."),
       "Choose from these.\n\n- Fatigued: The target is [fatigued](ref/misc/fatigued).\n- Shaken: The target is shaken.", "printed bullets are a Markdown list (ruling 45)")
    eq(bulletize("No bullets here."), "No bullets here.", "a paragraph without bullets stays")
    eq(re.sub(r"_([,;.:)]+) __(?=\s)", r"\1_", "use _[detect good](ref/x)_, __ as the spell"), "use _[detect good](ref/x),_ as the spell", "an empty emphasis after a comma is repaired")
    # option lists: only entries of the class's own groups, no fallback to another group
    own = {"inquisition": "domain", "bane": None}
    eq(own_candidates([("ref/blessing/destruction", "blessing"), ("ref/inquisition/justice", "inquisition")], own, "judgment"), [], "no entry of another class's group; a group tied to another feature is no list of this one")
    eq(own_candidates([("ref/inquisition/justice", "inquisition")], own, "domain"), [("ref/inquisition/justice", "inquisition")], "a group tied to this feature is linked")
    eq(own_candidates([("ref/x/a", "bane")], own, "judgment"), [("ref/x/a", "bane")], "a group of the class that is tied to no feature is linked from any list")
    eq(pick_options([("Tongues", [("ref/shamanhex/tongues", "shaman-hex"), ("ref/oraclecurse/tongues", "oracle-curse")]), ("Lame", [("ref/oraclecurse/lame", "oracle-curse")])]),
       ([("Tongues", "ref/oraclecurse/tongues"), ("Lame", "ref/oraclecurse/lame")], []), "the group of the list decides")
    eq(pick_options([("X", [("ref/a/x", "g1"), ("ref/b/x", "g2")])])[1], ["X"], "two entries in two groups, none chosen by the list: ambiguous, never the first")
    eq(pick_options([("X", [("ref/a/x", "g1"), ("ref/a/x2", "g1")])])[1], ["X"], "two entries of the chosen group: ambiguous")
    # keys: the write stops when a public key would go; a dropped head without a reference may go
    old = "#### A {#a}\n\ntext\n\n#### B {#b}\n\ntext\n"
    eq(keys_that_move("ref/class/x", old, "#### A {#a}\n\ntext\n", {"items": [{"key": "b"}]}), ["b"], "a key that goes without a drop is stopped")
    eq(keys_that_move("ref/class/x", old, "#### A {#a}\n\ntext\n", {"items": [{"key": "b", "drop": True}]}), [], "a dropped head goes")
    eq(keys_that_move("ref/class/witch", "#### A {#a}\n\n##### Learn from a Scroll {#learn-from-a-scroll}\n", "#### A {#a}\n", {"items": []}), [], "the keys of a box that the corpus has as a section go")
    # references: trades, links, deep links, option groups
    la_, lb_, lc_ = (fp.Para("para", [(t, False, False)], 1, 0, 0) for t in ("A last feature of the class, with some words.", "Gain access to the following spells; the lead-in of the section.", "Dex Cha Slam Bonus damage and the words of a table that the layout runs behind it."))
    lt_ = fp.Para("title", [("Spiritualist Spells", True, False)], 1, 0, 18)
    lead_all_, lead_cut_ = lead_in([la_, lt_, lb_, lc_], [la_], "spiritualistspells"), lead_in([la_, lt_, lb_, lc_], [la_], "spiritualistspells", "the lead-in of the section.")
    eq([len(lead_all_[1]), len(lead_cut_[1])], [2, 1], "`lead_until` ends the lead-in after the paragraph with the last words; the table cells behind it are not text of it")
    pl_ = lambda t: fp.Para("para", [(t, False, False)], 1, 0, 0)
    tl_ = lambda t, size: fp.Para("title", [(t, True, False)], 1, 0, size)
    lo_ = lowercase_titles_as_paras([pl_("As a swift action, she can call upon"), tl_("the spirits' favor to increase any d20 roll", 16), pl_("rolling 1d6."), tl_("ex-Warpriests", 18)])
    eq([b.kind for b in lo_], ["para", "para", "para", "title"], "a small title in lower case after an unfinished paragraph is words of the sentence; a section title of 18 is not")
    eq([b.kind for b in lowercase_titles_as_paras([pl_("A finished paragraph."), tl_("the title", 16)])], ["para", "title"], "after a finished paragraph it stays a title")
    box_, host_ = "A box about phantoms, with its own words. melee attacks; her unarmed strikes count as ghost touch.", "At 8th level, the spiritualist can better affect incorporeal creatures with"
    eq(box_tail_split(box_, "melee attacks;", host_), ("A box about phantoms, with its own words.", host_ + " melee attacks; her unarmed strikes count as ghost touch."), "the end of the paragraph goes on the host's unfinished paragraph")
    eq(box_tail_split(box_, "melee attacks;", "A finished host paragraph.")[1], "A finished host paragraph.\n\nmelee attacks; her unarmed strikes count as ghost touch.", "or a paragraph of its own when the host's is finished")
    eq(box_tail_split(box_, "melee attacks;", host_, [("ghost touch", "ref/magic-enh/ghost-touch-weapon")])[1].endswith("count as [ghost touch](ref/magic-enh/ghost-touch-weapon)."), True, "the links of the host's old text stay where their words are")
    tb_ = "|Level|Base Attack Bonus|Special|\n| --- | --- | --- |\n|1st|+0|Rage|\n|20th|+15|Infusion specialization 6, omnikinesis, utility wild talent|\n"
    eq(spliced_cells(tb_, "(though only area blasts deal Infusion specialization 6, omnikinesis, utility wild talent extra damage to swarms)."),
       ["Infusion specialization 6, omnikinesis, utility wild talent"], "a Special cell inside a sentence is found")
    eq(spliced_cells(tb_, "(though only area blasts deal extra damage to swarms). A kineticist gains infusion specialization and omnikinesis."), [], "the words of the cell in another order are no cell; the text without it is clean")
    eq(spliced_cells(tb_, "She can gain rage."), [], "a one-word cell is never searched")
    eq(spliced_cells("|Level|Special|\n| --- | --- |\n|3rd|Hide in plain sight|\n", "She can use hide in plain sight at will."), [], "the name of one feature is a phrase of the text too: not a cell that was spliced in")
    base_ = ("The barbarian can attack the floor around her as a full-round action. This attack automatically hits and deals damage normally. If the barbarian deals more damage than the "
             "floor's hardness, the space she occupies and all of the squares adjacent to her become difficult terrain. Creatures in those squares must succeed at DC 15 Reflex saves or be knocked prone once per day.")
    eq(same_words(base_, base_), True, "the same words are the same")
    eq(same_words(base_, base_.replace("DC 15", "DC 20")), False, "one changed number in a text of 50 words is a difference")
    eq(same_words(base_, base_.replace("once per day", "once per rage")), False, "once per rage for once per day is a difference")
    eq(same_words(base_, base_.replace("squares adjacent", "squares next")), True, "a changed word that is no number and no frequency stays within the ratio")
    LAYOUT_FIXES[("ref/class/zz", "k")] = [("words that are not there", "")]
    apply_layout("ref/class/zz", "k", "A text without them.")
    eq(len(layout_unused("ref/class/zz")), 1, "a layout fix that finds no words is reported (the compare stops on it)")
    apply_layout("ref/class/zz", "k", "A text with words that are not there at all.")
    eq(layout_unused("ref/class/zz"), [], "a layout fix that found its words is no longer unused")
    del LAYOUT_FIXES[("ref/class/zz", "k")]
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        cd = Path(td)
        (cd / "entries" / "arc-x").mkdir(parents=True)
        (cd / "entries" / "arc-x" / "a.md").write_text('trades = [{ feature = "alpha" }]\n', encoding="utf-8")
        (cd / "aliases.toml").write_text('old = "ref/class/x#beta"\n', encoding="utf-8")
        (cd / "history.toml").write_text('page = "ref/class/x#gamma"\n', encoding="utf-8")
        (cd / "option-groups.toml").write_text('[groups.g]\nclasses = ["ref/class/x"]\nfeature = "delta"\n', encoding="utf-8")
        eq([references(cd, "ref/class/x", k) for k in ("alpha", "beta", "gamma", "delta", "none")], [["a"], ["aliases.toml"], ["history.toml"], ["option-groups.toml"], []],
           "a trade, an old deep link, a retired page and an option group each point at a head; nothing else does")
    eq(settled({"items": [{"status": "print", "notes": []}], "extra": [], "missing": [], "problems": ["a problem of the comparison"]}), False, "a problem of the comparison holds the class")
    eq(sorted(NOT_FEATURE_HEADINGS), sorted(fp.squash(x) for x in ("Size", "Speed", "Attack", "AC", "Ability Scores", "Companion Type", "Prerequisites", "Effect", "Use", "Cost", "Action",
       "Bonus Spells", "Bonus Feats", "Weapon and Armor Proficiency", "Skills", "Alignment", "Weapon and Armor Proficiencies", "Weapon Proficiencies", "Armor Proficiency", "Armor Proficiencies",
       "Skill Ranks per Level", "Class Skills", "Armor Proficiency and Class Skills")), "the scaffold headings are the app's NOT_FEATURE_HEADINGS (check_features.rs)")
    # the gaps of the coverage check (review of #373)
    Pp = fp.Para
    gblocks = [Pp("title", [("Class Features", True, False)], 1, 0, 18), Pp("para", [("Last feature text.", False, False)], 1, 0), Pp("title", [("Box", True, False)], 1, 0, 18),
               Pp("para", [("A printed section between the features and the next head that the corpus lacks.", False, False)], 1, 0), Pp("title", [("Patron Spells", True, False)], 1, 0, 18),
               Pp("para", [("Patron text.", False, False)], 1, 0)]
    gap = gap_blocks(gblocks, gblocks[:2], {"patronspells"})
    eq([b.plain() for b in gap], ["A printed section between the features and the next head that the corpus lacks."], "the gap is the text between the window end and the next head that the corpus lacks")
    eq(gap_blocks(gblocks, gblocks[:2], {"patronspells"}, "box"), [], "the gap stops at a title whose section other entries hold (GAP_STOP)")
    eq(lost_sentences(" ".join(b.plain() for b in gap), "Last feature text. Patron text.", set()), ["A printed section between the features and the next head that the corpus lacks."],
       "a printed section that the entry lacks is lost")
    eq(lost_sentences("The alchemist can brew an elixir of life once per day at sixteenth level.", "An elixir of life: the alchemist can brew once. The alchemist has per day sixteenth level. At the level, brew life."), ["The alchemist can brew an elixir of life once per day at sixteenth level."],
       "a lost sentence whose words all stand elsewhere in the text is still lost (no allowance by the word set of the whole text)")
    eq(lost_sentences("The alchemist can brew an elixer of life once per day at sixteenth level.", "The alchemist can brew an elixir of life once per day at sixteenth level."), [],
       "a sentence that is nearly one written sentence (a letter differs) is there")
    eq(lost_sentences("The alchemist can brew an elixir of life once per day at sixteenth level.", "The alchemist can brew an elixir of life twice per day at sixteenth level."), ["The alchemist can brew an elixir of life once per day at sixteenth level."],
       "a changed word is not a misprint: the sentence is lost")
    eq(lost_sentences("This is the end (see the atonement spell), as appropriate to the case at hand.", "This is the end, as appropriate to the case at hand."), [], "a printed cross-reference is no difference")
    eq(pick_options([("Aid", [("ref/a/aid", "g1")]), ("Bar", [("ref/b/bar", "g2")]), ("Cat", [("ref/c/cat", "g1")])])[1], ["Bar"], "an item whose only entry is in another group than the list's is no link and no fallback")
    # the exact rules of the coverage check (review of #380): one character must not pass in a long sentence
    long_s = "While this dare is active, you gain a +2 dodge bonus to AC against attacks of opportunity made by any creature that you threaten in melee."
    eq(lost_sentences(long_s, long_s.replace("+2", "+3")), [long_s], "a changed digit is a loss (a ratio would pass it)")
    eq(lost_sentences("The creature can be affected by this spell if it fails the save against the effect.", "The creature cannot be affected by this spell if it fails the save against the effect."),
       ["The creature can be affected by this spell if it fails the save against the effect."], "a dropped or added negation is a loss")
    eq(lost_sentences("The creature can see the fiendish light that shines from the weapon of the antipaladin.", "The creature can hear the fiendish light that shines from the weapon of the antipaladin."),
       ["The creature can see the fiendish light that shines from the weapon of the antipaladin."], "one swapped word in a long sentence is a loss")
    eq(lost_sentences("An antipaladin who atones regains the abilities of his class (see the atonement spell).", "An antipaladin who atones regains the abilities of his class."), [], "a short cross-reference is no difference")
    eq(lost_sentences("An antipaladin who atones regains the abilities of his class (but not his weapon bond).", "An antipaladin who atones regains the abilities of his class."),
       ["An antipaladin who atones regains the abilities of his class (but not his weapon bond)."], "another parenthetical is text")
    eq(lost_sentences("An antipaladin who atones regains the abilities of his class (see page 41 of the book).", "An antipaladin who atones regains the abilities of his class."),
       ["An antipaladin who atones regains the abilities of his class (see page 41 of the book)."], "a reference with a number is text")
    table = "Base Attack Fort Ref Will Level Bonus Save Save Save Special 1st +0 +2 +0 +2 Aura 20th +15/+10/+5 +12 +6 +12 True judgment"
    eq(lost_sentences("The character gains a 6 bonus on checks " + table + " purpose of overcoming damage.", "The character gains a 3 bonus on checks. Purpose of overcoming damage."),
       ["The character gains a 6 bonus on checks " + table + " purpose of overcoming damage."], "a number before a class table in the sentence is compared too")
    eq(lost_sentences("The character gains a 3 bonus on checks " + table + " purpose of overcoming damage.", "The character gains a 3 bonus on checks. Purpose of overcoming damage.", {"aura", "true", "judgment"}), [],
       "the words before and after a class table stand in the text: the sentence is there")
    eq(lost_sentences("The character gains a 3 bonus on checks " + table + " purpose of overcoming damage.",
                      "The character gains a 3 bonus on checks against poison. Another sentence intervenes. Purpose of overcoming damage.", {"aura", "true", "judgment"}),
       ["The character gains a 3 bonus on checks " + table + " purpose of overcoming damage."],
       "table pieces in separate non-adjacent sentences do not pass (#384)")
    eq(lost_sentences("The character gains a 3 bonus on checks " + table + " purpose of overcoming damage.",
                      "Purpose of overcoming damage. The character gains a 3 bonus on checks.", {"aura", "true", "judgment"}),
       ["The character gains a 3 bonus on checks " + table + " purpose of overcoming damage."],
       "table pieces in reversed order do not pass (#384)")
    eq(lost_sentences("The character gains a bonus " + table + " the end.", "The character gains a bonus."), ["The character gains a bonus " + table + " the end."], "a short run after the table must stand too")
    # prose that says "base attack bonus" is no class table (review of #380)
    bab = "The bonus is equal to her base attack bonus plus half her class level, and it applies to all attacks made with the weapon she holds."
    eq(lost_sentences(bab, bab.replace("her base attack bonus", "her Wisdom modifier"), {"attack", "bonus", "level", "class"}), [bab], "a changed word after 'base attack bonus' in prose is a loss, not a table")
    eq(lost_sentences(bab, bab.replace("equal to her base attack bonus plus ", "equal to "), {"attack", "bonus", "level", "class"}), [bab], "a dropped 'base attack bonus' in prose is a loss")
    eq(lost_sentences(bab, bab, {"attack", "bonus", "level", "class"}), [], "the same prose is there")
    eq(real_header("Base Attack Fort Ref Will Level Bonus Save Save Save Special 1st +0 +2 +0 +2 Aura 2nd +1 +3 +0 +3".split(), 0), True, "the header of a class table is a header")
    eq(real_header("Base Attack Bonus plus half her class level and 5 more".split(), 0), False, "'Base Attack Bonus' in a sentence is no header")
    after = "Bonus feats equal to her level can be chosen. " + table
    eq(lost_sentences("The class gains a bonus " + table + " bonus feats equal to her level, chosen as normal.", "The class gains a bonus. Bonus feats equal to her level, chosen as normal.", {"aura", "true", "judgment"}), [],
       "after a real table the prose that starts with 'bonus' stays prose (a header word is not eaten as a cell word)")
    eq(lost_sentences("The class gains a bonus " + table + " bonus feats equal to her level, chosen as normal.", "The class gains a bonus. Bonus feats equal to her rank, chosen as normal.", {"aura", "true", "judgment"}),
       ["The class gains a bonus " + table + " bonus feats equal to her level, chosen as normal."], "a changed word after a real table is a loss")
    gb = [Pp("title", [("Class Features", True, False)], 1, 0, 18), Pp("para", [("Last feature text.", False, False)], 1, 0), Pp("para", [("1st +0 +2 +0 +2 2nd +1 +3 +0 +3", False, False)], 1, 0),
          Pp("para", [("Text of a section.", False, False)], 1, 0), Pp("title", [("Next Class", True, False)], 2, 0, 38), Pp("para", [("Next class text.", False, False)], 2, 0)]
    eq([b.plain() for b in gap_blocks(gb, gb[:2], set(), "")], ["Text of a section."], "the gap skips the paragraph of cells and stops at a large title")
    eq([b.plain() for b in gap_blocks(gb, gb[:2], set(), "")] == [b.plain() for b in gap_blocks(gb, gb[:2], set())], True, "an empty stop title stops nothing")
    # Ultimate Combat, Ultimate Magic, Ultimate Intrigue (the batch of the six classes): the title sizes, the table title without its drop cap, the header cells in paragraphs of their own
    eq(CLASS_TITLE_SIZE, 33, "a class title is 33 or larger (Ultimate Combat and Ultimate Magic set 33, Ultimate Intrigue 39)")
    eq([is_table_title(t) for t in ("Table 1\u20131: Magus", "able 1\u20131: Vigilante", "Optional Rule: Daring Act", "Table of Contents")], [True, True, False, False], "a table title may lack its first letter")
    eq([is_header_fragment(t) for t in (" Base", " Attack Fort Ref Will", "Level Bonus Save Save Save Special", "Special effect", "Base attack bonus.", "Spells per Day")],
       [True, True, True, False, False, True], "the header cells of a class table in paragraphs of their own are no text")
    eq(is_header_fragment("Weapon and Armor Proficiency: A magus is proficient"), False, "a paragraph of words is no header")
    pa = fp.Para("para", [("Vengeance Strike (Ex): At 20th level, a vigilante can study a target to strike", False, False)], 1, 0, 0)
    pb = fp.Para("para", [("more viciously. He can spend up to 5 standard actions.", False, False)], 1, 0, 0)
    pc = fp.Para("para", [("Next paragraph of another feature.", False, False)], 1, 0, 0)
    joined = fp.Para("para", list(pa.runs) + [(" ", False, False)] + list(pb.runs), 1, 0, 0)
    eq(end_index([pa, pb, pc], [joined]), 1, "the window's last block is two blocks that a table split: the end is the second")
    eq(end_index([pa, pb, pc], [pc]), 2, "the last block of the window is a block of the page")
    eq(end_index([pa, pb, pc], []), 0, "no window, no end")
    try:
        end_index([pa, pb], [fp.Para("para", [("A block that the page does not have at all.", False, False)], 1, 0, 0)])
        raised_ = False
    except ValueError:
        raised_ = True
    eq(raised_, True, "a window block that is in no block of the page is an error, not the start of the page")
    ft_ = fp.Para("title", [("Class Features", True, False)], 1, 0, 18)
    para_ = lambda t: fp.Para("para", [(t, False, False)], 1, 0, 0)
    ttl_ = lambda t, size: fp.Para("title", [(t, True, False)], 1, 0, size)
    got_ = [b.plain() for b in window([ft_, para_("One paragraph of the first feature."), ttl_("Optional Rule: Daring Act", 24), para_("A paragraph of the box."), ttl_("Table 1-1: Gunslinger", 24),
                                       para_("Text after the tables."), ttl_("Ninja", 33), para_("Text of the next class.")])]
    eq(got_, ["One paragraph of the first feature.", "Optional Rule: Daring Act", "A paragraph of the box.", "Text after the tables."],
       "a title of 24 (a box; a table title is dropped) does not end the window, a title of 33 does")
    eq([b.plain() for b in window([ft_, para_("Text."), ttl_("Another Title", 32), para_("After.")])], ["Text.", "Another Title", "After."], "a title of 32 is no class title: it does not end the window")
    geo = {"region": (0, 0, 20, 20), "rows": [5, 15], "columns": [[0, 10], [11, 20]], "expected_rows": 2, "expected_columns": 2, "tolerance": 1}
    positioned = [("A", 5, 5), ("B", 15, 5), ("C", 5, 15), ("D", 15, 15), ("Bonus", 25, 15), ("Feat:", 30, 15)]
    parsed_geo = geometry_table_spans(positioned, geo)
    eq(parsed_geo, ([["A", "B"], ["C", "D"]], {0, 1, 2, 3}), "geometry table is bounded and leaves attached neighboring prose outside its spans")
    near_miss = positioned[:3] + [("D", 15, 17)] + positioned[4:]
    eq(geometry_table(near_miss, geo), None, "a coordinate outside the row tolerance rejects the table")
    fragment_spec = {"region": [10, 10, 20, 20]}
    eq(table_fragment_indexes([(15, 15, 1, "inside", 6)], fragment_spec), {0}, "a whole fragment inside the table region is selected")
    eq(table_fragment_indexes([(15, 35, 1, "outside", 6), (15, 37, 1, "near miss", 6)], fragment_spec), set(), "fragments wholly beside the table remain prose")
    eq(table_fragment_indexes([(15, 27, 1, "straddler", 6)], fragment_spec), None, "a fragment that straddles a table edge rejects removal")
    eq(ordered_page_anchors("first\nmiddle\nlast", [r"^first$", r"^middle$", r"^last$"]), [0, 6, 13], "page boundary anchors keep their order")
    eq(ordered_page_anchors("first\nmiddle\nmiddle\nlast", [r"^first$", r"^middle$", r"^last$"]), None, "a duplicate boundary anchor fails closed")
    eq(ordered_page_anchors("last\nmiddle\nfirst", [r"^first$", r"^middle$", r"^last$"]), None, "reordered boundary anchors fail closed")
    plan_ = {"region": (5, 7), "items": [{"key": "grit", "head": "Grit (Ex)", "print": "Text.", "status": "print", "notes": []}], "opening": ("Class Features", "The following are class features.")}
    body_ = "Intro.\n\n### Class Features\n\n|Level|\n| --- |\n|1st|\n\n#### Grit (Ex) {#grit}\n\nOld.\n\n### Alternate Capstones\n"
    out_ = converted_body(body_, {**plan_, "region": (7, 11)}).split("\n")
    eq(out_.count("### Class Features"), 1, "the class table's heading `### Class Features` is not written a second time")
    eq("The following are class features." in out_ and not any(x.startswith("### Class Features {#") for x in out_), True, "the lead-in follows the table under its heading, with no second key (#397)")
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / "entries" / "arcana").mkdir(parents=True)
        (Path(td) / "entries" / "arcana" / "reflection.md").write_text('+++\nid = "ref/arcana/reflection"\ntitle = "Reflection"\n+++\n', encoding="utf-8")
        eq([repair_ligature(Path(td), n, "ref/arcana/reflection") for n in ("Ref lection (Su)", "Reflection (Su)", "Shield of Blades")],
           ["Reflection (Su)", "Reflection (Su)", "Shield of Blades"], "a gap at a ligature in the name of a link is repaired from the title of the entry; other names stay")
    eq(covered_loosely("The creature gains a +2 bonus on saving throws against poison.", "The creature gets a +2 bonus on saving throws against poison."), True, "unconverted option sentence with matching number tokens and negations passes covered_loosely")
    eq(covered_loosely("The creature gains a +2 bonus on saving throws against poison.", "The creature gets a -2 bonus on saving throws against poison."), False, "covered_loosely compares signed number tokens (+2 vs -2)")
    eq(covered_loosely("The creature gains a 1/2 bonus on saving throws against poison.", "The creature gets a 12 bonus on saving throws against poison."), False, "covered_loosely compares slash number tokens (1/2 vs 12)")
    sb_sect = "Paladins rarely fall from grace. This path is hard. It cannot be reversed easily."
    sb_tail = "Through 3rd level, an antipaladin has no caster level."
    eq(sidebar_tail_cut([s for s in SENTENCE_END.split(sb_sect + " " + sb_tail)], sb_sect), 3, "sidebar_tail_cut finds the exact cut before the host tail")
    eq(sidebar_tail_cut([s for s in SENTENCE_END.split(sb_sect.replace("rarely", "raerly") + " " + sb_tail)], sb_sect), 3, "sidebar_tail_cut allows one near_exact misprint in a >=6 letter word")
    eq(sidebar_tail_cut([s for s in SENTENCE_END.split(sb_sect.replace("It cannot be reversed easily.", "") + " " + sb_tail)], sb_sect), None, "sidebar_tail_cut rejects a dropped short sentence")
    eq(sidebar_tail_cut([s for s in SENTENCE_END.split(sb_sect.replace("rarely", "often") + " " + sb_tail)], sb_sect), None, "sidebar_tail_cut rejects a changed word (#384)")
    eq(sidebar_tail_cut([s for s in SENTENCE_END.split("Paladins rarely fall from grace for 2 days. This path is hard. " + sb_tail)], "Paladins rarely fall from grace for 3 days. This path is hard."), None, "sidebar_tail_cut rejects a changed digit (#384)")
    eq(("ref/class/gunslinger", "optional-rule-daring-act") in BOX_HEADS and ("ref/class/gunslinger", "optional-rule-daring-act") in NOT_CLASS_FEATURES, True, "a box head of the manifest is no class feature")
    for line in bad:
        print("FAIL", line)
    print(f"self-test: {ok} checks passed" if not bad else f"self-test: {len(bad)} failures")
    return 1 if bad else 0


def run_features(args) -> int:
    """The `features` of the base classes that are written already, read from their bodies (no print needed). Idempotent."""
    corpus = Path(args.corpus).resolve()
    wanted = set(args.classes.split(",")) if args.classes else None
    cache: dict = {}
    n = 0
    for e in co.load_entries(corpus, "class", args.book):
        if not e.id.startswith("ref/class/") or (wanted and e.id.rsplit("/", 1)[1] not in wanted):
            continue
        feats = class_features(e.id, e.body, fp.class_table_levels(corpus, e.id, cache))
        front2 = with_features(e.front, feats)
        if front2 != e.front.strip("\n") + "\n":
            co.write_atomic(e.path, "+++\n" + front2 + "+++\n" + e.body)
            n += 1
        print(f"{e.id}: {len(feats)} features, levels " + ", ".join(f"{k}={l}" for k, l in feats if l)[:300] + "; none: " + ", ".join(k for k, l in feats if not l))
    print(f"{n} entries changed")
    if n and args.checker:
        import subprocess
        subprocess.run([args.checker, "fmt", str(corpus)], check=True)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("corpus", nargs="?", default=str(HERE.parent))
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--compare", action="store_true")
    ap.add_argument("--geometry-audit", action="store_true", help="read-only compare of the Monk's checked Core Rulebook page regions")
    ap.add_argument("--unchained-monk-geometry-audit", action="store_true", help="read-only compare of the Pathfinder Unchained Monk page regions")
    ap.add_argument("--book")
    ap.add_argument("--classes")
    ap.add_argument("--books")
    ap.add_argument("--cache")
    ap.add_argument("--features", action="store_true", help="write the `features` of the written classes of --book from their bodies")
    ap.add_argument("--write", action="store_true", help="write the classes whose items are all settled (the others are reported)")
    ap.add_argument("--checker", help="the cast-iron-corpus binary: `fmt` runs after a write")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if args.features:
        return run_features(args)
    if args.compare:
        return run_compare(args)
    if args.geometry_audit:
        if not args.books:
            ap.error("--geometry-audit requires --books")
        return run_geometry_audit(args)
    if args.unchained_monk_geometry_audit:
        if not args.books:
            ap.error("--unchained-monk-geometry-audit requires --books")
        return run_unchained_monk_geometry_audit(args)
    ap.error("one of --self-test, --compare, --features, --geometry-audit")


if __name__ == "__main__":
    sys.exit(main())
