#!/usr/bin/env python3
"""Compare each archetype's stored trades with its "Modifies or Replaces" row
(phynics/cast-iron-data#599).

    python3 scripts/archetype-matrix-599.py [<corpus-dir>] [--list | --check | --write-settled]
    python3 scripts/archetype-matrix-599.py --self-test

The row is the `**Modifies or Replaces:**` line that a class entry (`entries/class/`) prints for
each of its archetypes under `### Archetypes`. It comes from the dataset, not from a book, so a
difference is a lead for a print check, not a proof of an error. The script changes no trade.

Each name of a row is compared with the trades of the archetype, by the printed name and by the
feature anchor (and the heading of that anchor in the class entry), ignoring case, ability tags and
plurals. A name inside a longer trade name ("Startling Shot" in "Startling shot deed") counts, so
the comparison can miss a gap. Two cases do not count: a trade of a part of the bloodline ("bloodline
feat") for "Bloodline", and an "Improved", "Greater" or "Mighty" feature for the plain one. Differences:

  missing   the row names a feature that no trade covers
  levels    the trades of the feature state levels, and a level of the row is not among them
  extra     a trade names a feature that the row does not name
  no-row    the archetype stores trades and its class entry prints no row for it

Not differences: proficiencies, class skills, skill ranks, spells and spellcasting, alignment, base
attack bonus, saving throws, Hit Dice and deity in a row (no trade is needed for them).

`scripts/archetype-matrix-settled-599.tsv` holds the differences that are settled, with a reason
each. `--check` exits 1 on a difference that is not in it, and on a row of it that is no longer a
difference. `--write-settled` adds the new differences with the reason `not reviewed` and
drops the stale rows; rows with another reason are kept.
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
import tomllib
from collections import Counter
from pathlib import Path

SETTLED = "archetype-matrix-settled-599.tsv"
HEADER = "entry\tkind\tname\treason\n"
UNREVIEWED = "not reviewed"
NEEDS_FORMAT = "no trade sentence; needs the format change"
ROW = re.compile(
    r"^\*\*(?P<title>[^*\n]+?)\*\*\n\n\*\*Class:\*\*[^\n]*\n\n\*\*Modifies or Replaces:\*\*"
    r"(?P<row>(?:[^\n]+\n?)+)", re.M)
MATRIX_LINK = re.compile(r"^\|\[([^\]]+)\]\((ref/arc-[^)#]+)\)\|", re.M)
# a row that names one of these is not covered by a trade of one of its parts ("bloodline feat")
WHOLE = {"bloodline"}
# "Improved Uncanny Dodge" is another feature than "Uncanny Dodge"
STRONGER = ("improved", "greater", "mighty")
HEADING = re.compile(r"^#{2,6} +(.*?) \{#([^}]+)\}$", re.M)
ORDINAL = r"\d+-?(?:st|nd|rd|th)?"
LEVELS = re.compile(
    rf"\b((?:{ORDINAL}(?:-level)?(?:\s*[,/]\s*|\s+)(?:(?:and|or)\s+)?-?\s*)*{ORDINAL})[\s-]*[Ll]evel\b")
NOT_A_TRADE = re.compile(
    r"proficienc|class skill|bonus skill|key ability|^skill (rank|point)|^skill$|^spell(s|casting)?( per day| known)?$|"
    r"spell list|^none$|^spellcasting|^alignment|^base attack|saving throw|^hit di|^deity")


def not_a_trade(name: str) -> bool:
    return bool(NOT_A_TRADE.search(name.lower()) or NOT_A_TRADE.search(key(name)))


def read(path: Path):
    text = path.read_text(encoding="utf-8")
    head, body = text[4:].split("\n+++\n", 1)
    return tomllib.loads(head), body


def key(name: str) -> str:
    """A feature name reduced to what two spellings of it share."""
    name = re.sub(r"\]\([^)]*\)", "]", name)
    s = re.sub(r"\((?:ex|su|sp)(?:, ?(?:ex|su|sp))*\)", "", name.lower().replace("’", "'"))
    s = re.sub(r"[*_\[\]]|\bclass (feature|ability|abilities)\b|\bfeatures?\b", " ", s)
    words = []
    for w in re.findall(r"[a-z']+", s):
        w = w.replace("'s", "").replace("'", "")
        if w in ("the", "a", "an", "s"):
            continue
        if w.endswith("ies") and len(w) > 4:
            w = w[:-3] + "y"
        elif w.endswith("xes"):
            w = w[:-2]
        elif w.endswith("s") and not w.endswith("ss") and len(w) > 3:
            w = w[:-1]
        words.append(w)
    if len(words) > 1:  # "spirit ability" and "spirit abilities" are "spirit"
        words = [w for w in words if w != "ability"]
    return " ".join(words)


def parse_row(row: str):
    """[(name as printed, levels)] of a row. A level list belongs to the name after it."""
    row = " ".join(row.split()).rstrip(". ")
    lists = []

    def keep(m):
        lists.append([int(n) for n in re.findall(r"\d+", m[1])])
        return f"@{len(lists) - 1}@ "

    row = LEVELS.sub(keep, re.sub(r"\(N/A[^)]*\)", " ", row))
    out, pending = [], []
    for part in re.split(r"\s*(?:;|,(?![^()]*\)))\s*", row):
        part = re.sub(r"^(?:and|or)\s+", "", part)
        levels = pending + [n for i in re.findall(r"@(\d+)@", part) for n in lists[int(i)]]
        name = " ".join(re.sub(r"@\d+@", " ", part).split()).strip("-–. ")
        if not name or name in ("and", "or"):
            pending = levels
            continue
        pending = []
        out.append((name, sorted(set(levels))))
    return out


def compare(row, trades, headings):
    """The differences of one archetype: (kind, name). `headings` maps anchor to heading text."""
    def names(t):
        printed = t.get("replaces") or t.get("alters")
        found = {key(printed)}
        found |= {key(n) for n, _l in parse_row(printed)}
        own = set(found)
        if t.get("feature"):
            found.add(key(t["feature"].replace("-", " ")))
            found.add(key(headings.get(t["feature"], "")))
            found -= WHOLE - own
        found |= {n.replace(" ", "") for n in found}
        found.discard("")
        return printed, found

    named = [(t, *names(t)) for t in trades]
    out, used = [], set()
    for name, levels in row:
        # a remark in brackets is not part of the name, and neither is "Weapon Training 1-4"
        bare = " ".join(re.sub(r"\([^)]*\)", " ", name).split()) if "](" not in name else name
        k = key(re.sub(r"\s+\d+(\s*[-–]\s*\d+)?$", "", bare))
        if not k:
            continue
        hits = [i for i, (_t, _p, n) in enumerate(named) if k in n or k.replace(" ", "") in n]
        loose = [i for i, (_t, _p, n) in enumerate(named) if k not in WHOLE and any(
            f" {k} " in f" {x} " and not any(f" {s} {k} " in f" {x} " for s in STRONGER) for x in n)]
        # a longer name ("advanced slayer talent") covers only when no name is exact, or when it
        # states the levels that the exact ones do not
        if not hits:
            hits = loose
        elif levels:
            have = {n for i in hits for n in named[i][0].get("levels", levels)}
            hits += [i for i in loose if i not in hits and set(named[i][0].get("levels", [])) & (set(levels) - have)]
        used.update(hits)
        if not hits:
            if not not_a_trade(name):
                out.append(("missing", name))
            continue
        stated = [named[i][0].get("levels") for i in hits]
        if levels and all(stated):
            lost = sorted(set(levels) - {n for ls in stated for n in ls})
            if lost:
                out.append(("levels", f"{name} {','.join(map(str, lost))}"))
    out += [("extra", printed) for i, (_t, printed, _n) in enumerate(named)
            if i not in used and not not_a_trade(printed)]
    return out


def differences(root: Path):
    arcs = {}
    for p in sorted((root / "entries").glob("arc-*/*.md")):
        fm, _ = read(p)
        if fm["kind"] == "archetype":
            arcs[fm["id"]] = fm
    classes = {}
    for p in sorted((root / "entries" / "class").glob("*.md")):
        fm, body = read(p)
        classes[fm["id"]] = body

    def bare(s):
        return re.sub(r"[^a-z0-9]", "", s.lower())

    rows, headings = {}, {}
    for cid, body in classes.items():
        headings[cid] = {a: t for t, a in HEADING.findall(body)}
        linked = {bare(t): i for t, i in MATRIX_LINK.findall(body)}
        own = {bare(f["title"]): i for i, f in arcs.items()
               if any(r["target"] == cid for r in f.get("relations", []) if r["kind"] == "archetype")}
        for m in ROW.finditer(body):
            eid = own.get(bare(m["title"])) or linked.get(bare(m["title"]))
            if eid in arcs:
                rows.setdefault(eid, (cid, parse_row(m["row"])))
    out, stats = [], Counter()
    for eid, fm in sorted(arcs.items()):
        trades = fm["fields"].get("trades", [])
        stats["archetypes"] += 1
        if eid not in rows:
            stats["without a row"] += 1
            if trades:
                out.append((eid, "no-row", "-"))
            continue
        cid, row = rows[eid]
        out += [(eid, k, n) for k, n in compare(row, trades, headings[cid])]
    return list(dict.fromkeys(out)), stats


def read_settled(path: Path) -> dict:
    if not path.exists():
        return {}
    lines = path.read_text(encoding="utf-8").splitlines()[1:]
    return {tuple(f[:3]): f[3] for f in (line.split("\t") for line in lines)}


def self_test() -> None:
    assert parse_row("Class Skills; 2nd and 4th-level Discoveries") == [
        ("Class Skills", []), ("Discoveries", [2, 4])]
    assert parse_row("1st, 5th, 11th-level Arcanist Exploit") == [("Arcanist Exploit", [1, 5, 11])]
    assert parse_row("3rd and 9th level Hexes, Grand Hex") == [("Hexes", [3, 9]), ("Grand Hex", [])]
    assert parse_row("9th-level and 15th-level Bloodline Feats") == [("Bloodline Feats", [9, 15])]
    assert key("Spirit Abilities") == key("Spirit Ability")
    assert compare(parse_row("Bloodline (Shadow Only); None"), [{"alters": "bloodline"}], {}) == []
    feat = [{"replaces": "the bloodline feat gained at 9th level", "feature": "bloodline"}]
    assert ("missing", "Bloodline") in compare(parse_row("Bloodline"), feat, {"bloodline": "Bloodline"})
    dodge = [{"replaces": "Improved uncanny dodge", "feature": "improved-uncanny-dodge"}]
    assert ("missing", "Uncanny Dodge") in compare(parse_row("Uncanny Dodge"), dodge, {})
    assert key("[Damage Reduction](ref/rule/damage-reduction)") == key("damage reduction")
    assert not_a_trade("Key Ability Score") and not_a_trade("Spells") and not not_a_trade("Bonus Spells")
    assert key("Bombs (Su)") == key("bomb") and key("Hexes") == key("hex")
    headings = {"bonus-feats": "Bonus Feats"}
    trades = [{"replaces": "bonus feat at 1st level", "feature": "bonus-feats", "levels": [1]},
              {"alters": "ki pool"}]
    row = parse_row("Class Skills; 1st, 2nd-level Bonus Feat; Evasion")
    assert compare(row, trades, headings) == [
        ("levels", "Bonus Feat 2"), ("missing", "Evasion"), ("extra", "ki pool")]
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for d in ("entries/arc-x", "entries/class", "scripts"):
            (root / d).mkdir(parents=True)
        (root / "entries/class/x.md").write_text(
            '+++\nid = "ref/class/x"\n+++\n**Foe**\n\n**Class:** x\n\n'
            '**Modifies or Replaces:** Evasion;\nTrack\n\n', encoding="utf-8")
        (root / "entries/arc-x/foe.md").write_text(
            '+++\nid = "ref/arc-x/foe"\nkind = "archetype"\ntitle = "Foe"\n'
            'relations = [{ kind = "archetype", target = "ref/class/x" }]\n'
            '[fields]\ntrades = [{ replaces = "Track" }]\n+++\nText.\n', encoding="utf-8")
        assert differences(root)[0] == [("ref/arc-x/foe", "missing", "Evasion")]
        settled = root / "scripts" / SETTLED
        assert run(root, "check") == 1
        assert run(root, "write-settled") == 0 and run(root, "check") == 0
        settled.write_text(settled.read_text(encoding="utf-8") + "ref/arc-x/foe\textra\tgone\twhy\n", encoding="utf-8")
        assert run(root, "check") == 1
    print("self-test ok")


def run(root: Path, mode: str) -> int:
    found, stats = differences(root)
    path = root / "scripts" / SETTLED
    settled = read_settled(path)
    new = [d for d in found if d not in settled]
    # a row that waits for the format change stays, whether or not the comparison can see it
    stale = [d for d, why in settled.items() if d not in found and why != NEEDS_FORMAT]
    if mode == "write-settled":
        rows = {d: why for d, why in settled.items() if d not in stale}
        rows.update({d: UNREVIEWED for d in new})
        path.write_text(HEADER + "".join("\t".join((*d, why)) + "\n" for d, why in sorted(rows.items())),
                        encoding="utf-8")
        return 0
    if mode == "list":
        for d in found:
            print("\t".join((*d, settled.get(d, "NEW"))))
    else:
        for d in new:
            print("new difference: " + "\t".join(d))
        for d in stale:
            print("settled row that is no longer a difference: " + "\t".join(d))
        if new or stale:
            print(f"Check each new difference against the book. When the trade is wrong or missing, correct the "
                  f"archetype. When it is right, add `entry<TAB>kind<TAB>name<TAB>reason` to {path}, in sorted "
                  f"order. Remove the rows that are no longer a difference.")
    kinds = Counter(d[1] for d in found)
    print(f"{stats['archetypes']} archetypes, {stats['without a row']} without a row; "
          f"{len(found)} differences ({', '.join(f'{k} {n}' for k, n in sorted(kinds.items()))}), "
          f"{len(new)} not settled, {len(stale)} stale settled rows")
    return 1 if mode == "check" and (new or stale) else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("corpus", type=Path, nargs="?", default=Path(__file__).resolve().parent.parent)
    mode = ap.add_mutually_exclusive_group()
    for flag in ("--list", "--check", "--write-settled", "--self-test"):
        mode.add_argument(flag, action="store_const", const=flag[2:], dest="mode")
    a = ap.parse_args()
    if a.mode == "self-test":
        self_test()
        return 0
    return run(a.corpus, a.mode or "list")


if __name__ == "__main__":
    sys.exit(main())
