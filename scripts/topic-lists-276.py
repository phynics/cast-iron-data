#!/usr/bin/env python3
"""Restore the topic links of the rule entries whose `subtopics` list the import dropped
(phynics/cast-iron-data#276).

    python3 scripts/topic-lists-276.py <corpus-dir> --dataset <dir> [--list | --apply | --check]
        [--review scripts/topic-review-276.tsv]

`<dataset>` is a checkout of the dataset that the corpus pins (`legal.toml`), read only. This
extends `scripts/hub-topic-lists-461.py`, which did the same for the 14 navigation hubs, and uses
its functions. It covers every entry whose dataset record has a `subtopics` list. Each topic that
the entry does not link gets an `::: entry-link` block, in dataset order, with the title of the
target. The blocks stand after the entry's text; when the entry has sections of its own, they stand
before the first section heading, so they do not read as a part of the last section. A table caption
is no section: the text before it introduces the table. The entries of `AT_END` keep the links last.

How a topic name resolves to one entry. The first rule that applies wins:

  1. the hub script's rule (same upstream file, then a `json/rules_*.json` file, then the only entry
     with that record name), when the dataset record of the chosen entry names this entry's record
     in its `parent_topics`,
  2. the retired id `ref/rule/<name>` in `aliases.toml`, whose target is the entry that holds it now,
  3. a row of `HAND` below, with its reason.

A name that none of these settles gets no link and goes to the review file.

Not linked, and counted: the entry itself, a repeated topic, a target that the body links already,
a target whose title is a heading of the entry's body, and a target that only third-party books
print, when the entry is not one of them (a book setting can hide it). A child of the entry in `books/` is linked
too, because an entry page does not show the children that the book's Contents lists.
No `source_ids`, `[[sources]]` or `books/` change. A second run changes nothing.

`--check` writes nothing. It exits 1 when a link is missing, and 2 when a block does not match the
dataset (a block that no topic resolves to, or blocks in another order) or the review file is stale.
"""
from __future__ import annotations

import argparse
import importlib.util
import re
import sys
import tomllib
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("hub461", Path(__file__).with_name("hub-topic-lists-461.py"))
hub = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hub)

HAND = {
    ("ref/rule/advanced-topics", "hazards"): (
        "ref/carried/game-mastery-guide/rules/hazards",
        "the record is the Game Mastery Guide section Hazards, with the topic sample_hazards; "
        "this entry has that title and book and links Sample Hazards",
    ),
}
# the introduction of these entries announces the section that follows it
AT_END = {"ref/rule/alternate-crafting-rules", "ref/rule/alternate-profession-rules"}
# like the hub script's BLOCK, but a title may hold a quote (escaped, or a literal string)
BLOCK = re.compile(r'^::: entry-link\ntarget = "([^"]+)"\ntitle = .*\n:::$', re.M)
HEADING = re.compile(r"^#{1,6} +(.*?)(?: \{#[^}]*\})?$", re.M)
CAPTION = re.compile(r"Tables? \d")
HEADER = "entry\ttopic\tproblem\tcandidates\tchosen\tsettled_by\n"


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


class Corpus:
    def __init__(self, root: Path, ds):
        self.root, self.ds = root, ds
        self.ents = hub.load_corpus(root)
        self.by_rec = hub.index_records(self.ents)
        aliases = root / "aliases.toml"
        rows = tomllib.loads(aliases.read_text(encoding="utf-8")).get("entries", []) if aliases.exists() else []
        self.aliases = {r["old"]: r["target"] for r in rows if "target" in r}
        self.other: dict[str, tuple] = {}
        pubs = root / "publications.toml"
        rows = tomllib.loads(pubs.read_text(encoding="utf-8")).get("publication", []) if pubs.exists() else []
        self.third = {r["id"] for r in rows if r.get("third_party")}

    def entry(self, eid: str):
        """(front matter, body), also for an entry without a provenance record of the dataset."""
        if eid in self.ents:
            return self.ents[eid][:2]
        if eid not in self.other:
            path = self.root / "entries" / (eid.removeprefix("ref/") + ".md")
            self.other[eid] = hub.read_entry(path) if path.exists() else None
        return self.other[eid]

    def third_party(self, eid: str) -> bool:
        books = set(self.entry(eid)[0].get("source_ids", []))
        return bool(books) and books <= self.third

    def confirmed(self, target: str, topic: str, record: str) -> bool:
        for pv in self.ents[target][0]["provenance"]:
            if pv.get("dataset") != hub.DATASET_ID or pv["record"] != topic:
                continue
            rec = self.ds.file(pv["path"]).get(topic)
            if isinstance(rec, dict) and record in (rec.get("parent_topics") or []):
                return True
        return False

    def resolve(self, eid: str, path: str, record: str, topic: str):
        """(target or None, candidates, what settled it)."""
        tid, ids = hub.resolve(topic, path, self.by_rec)
        rivals = sorted({e for e, _p in self.by_rec.get(topic, [])})
        if tid and self.confirmed(tid, topic, record):
            return tid, rivals, "the dataset record of the chosen entry names this entry's record as a parent topic"
        alias = self.aliases.get("ref/rule/" + topic.replace("_", "-"))
        if alias and self.entry(alias):
            return alias, rivals, "aliases.toml: the retired id ref/rule/" + topic.replace("_", "-") + " points to the chosen entry"
        if (eid, topic) in HAND:
            tid, why = HAND[(eid, topic)]
            return (tid, rivals, why) if self.entry(tid) else (None, rivals, "")
        return None, ids or rivals, ""

    def topic_lists(self):
        """(entry id, upstream path, record, topics) of every entry with a `subtopics` record."""
        for eid, (fm, _b, _p) in sorted(self.ents.items()):
            for pv in fm["provenance"]:
                if pv.get("dataset") != hub.DATASET_ID or not (self.ds.root / pv["path"]).exists():
                    continue
                rec = self.ds.file(pv["path"]).get(pv["record"])
                if isinstance(rec, dict) and rec.get("subtopics"):
                    yield eid, pv["path"], pv["record"], rec["subtopics"]
                    break


def plan(c: Corpus):
    """Per entry with a topic list: the blocks still to write and the mismatches of the blocks it
    has. Also the review rows and the counts of skipped topics."""
    out, review, skipped = [], [], Counter()
    for eid, path, record, topics in c.topic_lists():
        _fm, body, file = c.ents[eid]
        inline = set(hub.LINK.findall(BLOCK.sub("", body)))
        have = BLOCK.findall(body)
        headings = {norm(h) for h in HEADING.findall(body)}
        want, add, allowed, seen = [], [], [], set()
        for topic in topics:
            tid, candidates, why = c.resolve(eid, path, record, topic)
            if tid is None:
                problem = "ambiguous" if candidates else "no-entry"
                review.append((eid, topic, problem, " ".join(candidates), "", ""))
                skipped["unresolved"] += 1
                continue
            if len(candidates) > 1 or candidates != [tid]:
                problem = "collision" if len(candidates) > 1 else "no-record"
                review.append((eid, topic, problem, " ".join(candidates), tid, why))
            title = c.entry(tid)[0]["title"]
            if tid == eid:
                skipped["the entry itself"] += 1
            elif c.third_party(tid) and not c.third_party(eid):
                skipped["third-party only"] += 1
            elif tid in seen:
                skipped["repeated topic"] += 1
            else:
                seen.add(tid)
                allowed.append(tid)
                if tid in inline:
                    skipped["linked in the text"] += 1
                elif tid in have:
                    skipped["already a block"] += 1
                    want.append(tid)
                elif norm(title) in headings:
                    skipped["heading of the entry"] += 1
                else:
                    add.append((tid, title, topic))
                    want.append(tid)
        bad = [f"{eid} has a block for {t} that no topic resolves to" for t in have if t not in allowed]
        if [t for t in have if t in allowed] != [t for t in allowed if t in have]:
            bad.append(f"{eid} lists its blocks in another order than the dataset")
        out.append((eid, file, body, add, bad))
    return out, list(dict.fromkeys(review)), skipped


def render(body: str, blocks, at_end: bool = False) -> str:
    escaped = [(t, title.replace("\\", "\\\\").replace('"', '\\"'), r) for t, title, r in blocks]
    # a heading that opens the body is the entry's own title, not a section
    section = next((m for m in HEADING.finditer(body)
                    if "{#footnote" not in m.group(0) and not CAPTION.match(m.group(1))
                    and body[:m.start()].strip()), None)
    if at_end or section is None or BLOCK.search(body):
        return hub.render(body, escaped)
    return hub.render(body[:section.start()], escaped) + "\n" + body[section.start():]


def review_text(rows) -> str:
    return HEADER + "".join("\t".join(r) + "\n" for r in rows)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("corpus", type=Path)
    ap.add_argument("--dataset", type=Path, required=True)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true")
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    ap.add_argument("--review", type=Path, help="the review file (TSV): written, or compared by --check")
    a = ap.parse_args()

    entries, review, skipped = plan(Corpus(a.corpus, hub.Dataset(a.dataset)))
    changed = [e for e in entries if e[3]]
    links = sum(len(e[3]) for e in changed)

    if a.check:
        for e in changed:
            print(f"pending: {e[0]}")
        bad = [m for e in entries for m in e[4]]
        if a.review and (not a.review.exists() or a.review.read_text(encoding="utf-8") != review_text(review)):
            bad.append(f"{a.review} is stale")
        for m in bad:
            print(f"mismatch: {m}")
        print(f"{len(changed)} entries pending, {len(bad)} mismatches")
        return 2 if bad else (1 if changed else 0)

    if a.review:
        a.review.write_text(review_text(review), encoding="utf-8")
    for eid, file, body, add, _bad in changed:
        if a.apply:
            m = hub.FRONT.match(file.read_text(encoding="utf-8"))
            file.write_text("+++\n" + m.group(1) + "\n+++\n" + render(m.group(2), add, eid in AT_END), encoding="utf-8")
        else:
            print(f"{eid}\t{len(add)} blocks")
    print(f"{len(entries)} entries with a topic list; {len(changed)} entries, {links} links"
          f"{' written' if a.apply else ''}; {len(review)} review rows")
    for reason, n in sorted(skipped.items()):
        print(f"skipped, {reason}: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
