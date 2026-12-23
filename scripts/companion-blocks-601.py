#!/usr/bin/env python3
"""Write animal companion statistics as stat blocks (cast-iron-data #601).

The import wrote a companion row as a bold label paragraph followed by a `**Details:** value`
paragraph. Each such pair becomes a row `Label: value` of an untitled `::: statblock`, and
neighbouring rows share one block: one block for the opening rows, one under each statistics
heading. A `**Prerequisites** text` paragraph is a row too. The rows of an affliction
(`**Type:** Poison`, `**Save:** ...`) get their own block where they stand. Headings, prose and
the bold title above an affliction stay where they are.

Values, labels and row order do not change; a wrapped value joins with one space. The only word
that goes is the import's `Details:`. Entries the owner or another change already wrote with
stat blocks stay as they are, so a rerun is safe.

A paragraph of another shape is listed for review and stays unchanged.

    python3 scripts/companion-blocks-601.py [DIR]            survey, writes nothing
    python3 scripts/companion-blocks-601.py [DIR] --write    convert
    python3 scripts/companion-blocks-601.py [DIR] --check    exit 1 when a rerun would change a
                                                             file or a paragraph needs review
    python3 scripts/companion-blocks-601.py --self-test
"""
import pathlib
import re
import sys

SHEET = {"Companion Type", "Monster Entry", "Size", "Speed", "AC", "Attack", "Ability Scores",
         "Special Attacks", "Special Qualities", "CMD", "Bonus Feat(s)",
         "Racial Skill Modifiers", "Languages"}
AFFLICTION = {"Type", "Save", "Onset", "Frequency", "Effect", "Cure"}
# Bold paragraphs that are a title and no row.
TITLES = {"Poison (based on monster entry)"}

TITLE = re.compile(r"\*\*([^*\n]+)\*\*")
DETAILS = re.compile(r"\*\*Details:\*\*[ \n]+(.+)", re.S)
COLON_ROW = re.compile(r"\*\*([^*\n]+):\*\*[ \n]+(.+)", re.S)
PREREQUISITES = re.compile(r"\*\*(Prerequisites)\*\*[ \n]+(.+)", re.S)


def value_of(raw):
    """The value on one line, or None when it holds a break, a list or a second row."""
    if re.search(r"\\\n|\*\*|\n\s*(?:[-+*] |\d+\. |[|>#:])", raw):
        return None
    return raw.replace("\n", " ")


def convert(body):
    """The new body, and the paragraphs that need review."""
    paras = body.strip("\n").split("\n\n")
    out, block, kind, review, fenced = [], [], None, [], False

    def flush():
        if block:
            out.append("::: statblock\n" + "\n".join(f"{l}: {v}" for l, v in block) + "\n:::")
            block.clear()

    def add(row_kind, label, value):
        nonlocal kind
        if row_kind != kind:
            flush()
            kind = row_kind
        block.append((label, value))

    i = 0
    while i < len(paras):
        para = paras[i]
        i += 1
        if fenced or para.startswith(":::"):
            fenced = not para.endswith("\n:::")
            flush()
            out.append(para)
            continue
        title = TITLE.fullmatch(para)
        if title and title[1] in SHEET and i < len(paras):
            details = DETAILS.fullmatch(paras[i])
            value = details and value_of(details[1])
            if value:
                add("sheet", title[1], value)
                i += 1
                continue
        m = PREREQUISITES.fullmatch(para)
        row_kind = "sheet"
        if not m:
            m = COLON_ROW.fullmatch(para)
            row_kind = "affliction"
            if m and m[1] not in AFFLICTION:
                m = None
        value = m and value_of(m[2])
        if value:
            add(row_kind, m[1], value)
            continue
        flush()
        if para.startswith("**") and not (title and title[1] in TITLES):
            review.append(para)
        out.append(para)
    flush()
    return "\n" + "\n\n".join(out) + "\n", review


def run(root, write):
    changed, review, total = [], [], 0
    for path in sorted((root / "entries" / "companion").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        end = text.index("\n+++\n", 4) + 5
        head, body = text[:end], text[end:]
        total += 1
        new, left = convert(body)
        rel = path.relative_to(root).as_posix()
        review += [(rel, p) for p in left]
        if new != body:
            changed.append(rel)
            if write:
                path.write_text(head + new, encoding="utf-8")
    return total, changed, review


def self_test():
    body = ("\n**Companion Type**\n\n**Details:** Animal\n\nText.\n\n### Starting Statistics\n\n"
            "**Size**\n\n**Details:** Small\n\n**Special Qualities**\n\n**Details:** a,\n[b](ref/x)\n\n"
            "**Type:** Poison\n\n**Cure:** 1 save\n")
    new, left = convert(body)
    assert new == ("\n::: statblock\nCompanion Type: Animal\n:::\n\nText.\n\n### Starting Statistics\n\n"
                   "::: statblock\nSize: Small\nSpecial Qualities: a, [b](ref/x)\n:::\n\n"
                   "::: statblock\nType: Poison\nCure: 1 save\n:::\n"), new
    assert not left
    assert convert(new) == (new, [])
    assert convert("\n**Prerequisites** Ride 5 ranks\n")[0] == (
        "\n::: statblock\nPrerequisites: Ride 5 ranks\n:::\n")
    for odd in ("**Size**\n\nSmall", "**Details:** Small", "**Unknown:** x",
                "**Size**\n\n**Details:** a\\\nb", "**Size**\n\n**Details:** a\n- b"):
        new, left = convert(f"\n{odd}\n")
        assert new == f"\n{odd}\n" and left, odd
    assert convert("\n**Poison (based on monster entry)**\n")[1] == []
    print("self-test ok")


def main(argv):
    if "--self-test" in argv:
        self_test()
        return 0
    paths = [a for a in argv if not a.startswith("--")]
    root = pathlib.Path(paths[0] if paths else pathlib.Path(__file__).parent.parent)
    total, changed, review = run(root, "--write" in argv)
    print(f"companion: {total} entries, {len(changed)} "
          f"{'converted' if '--write' in argv else 'to convert'}, {len(review)} to review")
    for rel, para in review:
        print(f"  review: {rel}: {para!r}")
    if "--check" in argv and (changed or review):
        print("check failed")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
