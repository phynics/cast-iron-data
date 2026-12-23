#!/usr/bin/env python3
"""Write trap, affliction and haunt statistics as stat blocks (cast-iron-data #601).

The same form as `scripts/stat-blocks-166.py`: a paragraph of bold-label rows becomes rows of
an untitled `::: statblock`, and rows of neighbouring paragraphs join one block. Everything
else (prose, headings, bold titles) stays where it is, so the blocks end at it.

Rows: `**Label:** value`, `**Label** value`, and several rows of one paragraph, each after a
line break (`\\`) or after `;`. A haunt's `**XP** n` paragraph also holds the alignment and
area line, which print gives no label; it gets `Alignment and area`, the name the GameMastery
Guide uses for that line.

Values do not change. Labels change only to the printed ones that the blocks of the same kind
already use: `Challenge rating` to `CR`, `Perception DC: n` to `Perception: DC n`,
`Disable Device DC: n` to `Disable Device: DC n` (traps and haunts), and `Hit points` to `hp`
(haunts). Afflictions keep their labels.

    python3 scripts/stat-blocks-601.py [DIR]            survey, writes nothing
    python3 scripts/stat-blocks-601.py [DIR] --write    convert, and write the review TSV
    python3 scripts/stat-blocks-601.py [DIR] --check    exit 1 when a rerun would change a file
                                                        or the review TSV is stale
    python3 scripts/stat-blocks-601.py --self-test
"""
import pathlib
import re
import sys

TSV = "scripts/stat-blocks-review-601.tsv"
KINDS = ("trap", "affliction", "haunt")
LABELS = {
    "trap": {"Type", "Challenge rating", "Perception DC", "Disable Device DC", "Trigger",
             "Effect", "Reset", "Terrain", "Duration"},
    "affliction": {"Type", "Save", "Save DC", "Fortitude DC", "Onset", "Frequency", "Effect",
                   "Cure", "Initial effect", "Secondary effect", "Dormancy Effect", "Addiction",
                   "Price", "Damage", "Track"},
    "haunt": {"Challenge rating", "XP", "Aura", "Caster Level", "Notice", "Hit points",
              "Weakness", "Trigger", "Reset", "Type", "Save", "Frequency", "Track", "Effect", "Deity",
              "Cure"},
}
ROW = re.compile(r"\*\*([^*\n]+?)\*\*(?:[ \n]+|$)")
# A row starts the paragraph, or follows a line break or a semicolon.
NEXT = re.compile(r"(?:;[ \n]+|\\\n)(?=\*\*)")


def label_of(raw):
    return raw.rstrip().removesuffix(":")


def split_paragraph(kind, text):
    """The rows of a paragraph as (label, value), or None when it is not all rows."""
    first = ROW.match(text)
    if not first or label_of(first[1]) not in LABELS[kind]:
        return None
    rows = []
    for part in NEXT.split(text):
        m = ROW.match(part)
        if not m or label_of(m[1]) not in LABELS[kind]:
            return None
        label, value = label_of(m[1]), part[m.end():]
        if kind == "haunt" and label == "XP":
            pieces = value.split("\\\n")
            if len(pieces) > 2:
                return None
            rows.append((label, pieces[0]))
            if len(pieces) == 2:
                rows.append(("Alignment and area", pieces[1]))
            continue
        rows.append((label, value))
    out = []
    for label, value in rows:
        value = value.removesuffix("\\").rstrip()
        # A wrapped line joins with one space; a break inside a value stays.
        value = re.sub(r"(?<!\\)\n", " ", value)
        if "**" in value:
            return None
        if kind != "affliction":
            if label in ("Perception DC", "Disable Device DC"):
                label, value = label.removesuffix(" DC"), "DC " + value
            label = {"Challenge rating": "CR", "Hit points": "hp"}.get(label, label)
        out.append((label, value))
    return out


def convert(kind, body):
    """The new body, and the labels of the paragraphs that open with a bold label and stay."""
    out, block, left, fenced = [], [], [], False

    def flush():
        if block:
            out.append("::: statblock\n" + "\n".join(f"{l}: {v}" for l, v in block) + "\n:::")
            block.clear()

    for para in body.strip("\n").split("\n\n"):
        if para.startswith(":::"):
            fenced = True
        rows = None if fenced else split_paragraph(kind, para)
        if fenced and para.endswith(":::"):
            fenced = False
        if rows:
            block.extend(rows)
            continue
        flush()
        m = ROW.match(para)
        if m and (m[1].rstrip().endswith(":") or label_of(m[1]) in LABELS[kind]):
            left.append(label_of(m[1]))
        out.append(para)
    flush()
    return "\n" + "\n\n".join(out) + "\n", left


def parts(text):
    end = text.index("\n+++\n", 4) + 5
    return text[:end], text[end:]


def words(body, kind):
    """The words of a body without the markup of rows, for the before and after comparison."""
    body = re.sub(r"^::: ?statblock$|^:::$", " ", body, flags=re.M)
    if kind != "affliction":
        body = body.replace("**Challenge rating:**", "CR").replace("**Hit points:**", "hp")
    body = body.replace("Alignment and area:", " ")
    body = body.replace("**", " ")
    return [w for w in (t.strip(":;\\") for t in body.split()) if w]


def run(root, write):
    changed, review, problems = [], [], []
    counts = {k: [0, 0] for k in KINDS}
    for path in sorted((root / "entries").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        head, body = parts(text)
        m = re.search(r'^kind = "(\w+)"$', head, re.M)
        if not m or m[1] not in KINDS:
            continue
        kind = m[1]
        new, left = convert(kind, body)
        rel = path.relative_to(root).as_posix()
        for label in left:
            reason = "citation-line" if label == "Sources" else "not-a-statistics-row"
            review.append((rel, reason, label))
        counts[kind][0] += 1
        if "\n::: statblock" not in new:
            review.append((rel, "no-printed-statistics", ""))
        if new != body:
            if words(body, kind) != words(new, kind):
                problems.append(rel)
                continue
            counts[kind][1] += 1
            changed.append(rel)
            if write:
                path.write_text(head + new, encoding="utf-8")
    tsv = "path\treason\tdetail\n" + "".join("\t".join(r) + "\n" for r in sorted(review))
    return counts, changed, tsv, problems


def self_test():
    body = "\n**Type:** Magic\n\n**Challenge rating:** 3\n\n**Perception DC:** 27\n\nText.\n"
    new, left = convert("trap", body)
    assert new == "\n::: statblock\nType: Magic\nCR: 3\nPerception: DC 27\n:::\n\nText.\n", new
    assert not left and words(body, "trap") == words(new, "trap")
    body = "\n**Type** greater madness; **Save DC** 22\\\n**Onset** immediate\\\n**Effect** -4\npenalty\n"
    new, _ = convert("affliction", body)
    assert new == ("\n::: statblock\nType: greater madness\nSave DC: 22\nOnset: immediate\n"
                   "Effect: -4 penalty\n:::\n"), new
    assert words(body, "affliction") == words(new, "affliction")
    body = "\n**XP** 100\\\nNE haunt (5-ft. square)\\\n**Caster Level** 1st\n"
    new, _ = convert("haunt", body)
    assert new == ("\n::: statblock\nXP: 100\nAlignment and area: NE haunt (5-ft. square)\n"
                   "Caster Level: 1st\n:::\n"), new
    assert words(body, "haunt") == words(new, "haunt")
    assert convert("haunt", new)[0] == new
    assert convert("haunt", "\n**Sources:** Horror Adventures pg 1\n")[1] == ["Sources"]
    print("self-test ok")


def main(argv):
    if "--self-test" in argv:
        self_test()
        return 0
    paths = [a for a in argv if not a.startswith("--")]
    root = pathlib.Path(paths[0] if paths else pathlib.Path(__file__).parent.parent)
    counts, changed, tsv, problems = run(root, "--write" in argv)
    for kind, (total, n) in counts.items():
        print(f"{kind}: {total} entries, {n} {'converted' if '--write' in argv else 'to convert'}")
    print(f"word differences: {len(problems)}")
    for rel in problems:
        print("  differs:", rel)
    review = root / TSV
    if "--write" in argv:
        review.write_text(tsv, encoding="utf-8")
    if "--check" in argv:
        stale = not review.exists() or review.read_text(encoding="utf-8") != tsv
        if changed or stale or problems:
            print(f"check failed: {len(changed)} files would change, TSV stale: {stale}")
            return 1
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
