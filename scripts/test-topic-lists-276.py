#!/usr/bin/env python3
"""Test scripts/topic-lists-276.py on a small synthetic corpus and dataset (no real data).

    python3 scripts/test-topic-lists-276.py

Cases: an entry with real text gets blocks after it, in dataset order; a record name that two
entries share resolves to the one whose record names the parent; a topic whose record names no
parent goes to the review file unless `aliases.toml` holds its retired id; a linked target, the
entry itself, a repeat, a child in `books/` and a heading of the body are not linked; a second run
changes nothing; `--check` is 1 before, 0 after, and 2 for a stray or misordered block.
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "topic-lists-276.py"
TOPICS = ["weather", "twin", "linked", "child", "role", "parent", "moved", "lost", "weather", "guest", "tail"]


def entry(eid, title, path, record, body):
    return (f'+++\nid = "{eid}"\nkind = "rule"\ntitle = {json.dumps(title)}\nsource_ids = ["a"]\n'
            f'provenance = [\n  {{ dataset = "pathfinder-data-1-e", record = "{record}", path = "{path}" }},\n]\n'
            f'\n[fields]\nkind = "none"\n+++\n{body}\n')


class TopicLists(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        self.root, self.ds, self.review = t / "corpus", t / "dataset", t / "review.tsv"
        for d in (self.root / "entries" / "rule", self.root / "books", self.ds / "json"):
            d.mkdir(parents=True)
        body = "word " * 60 + "\nSee [Linked](ref/rule/linked).\n\n### Table 1-1: Odds\n\n|a|\n| --- |\n|1|\n\n## Role {#role}\n\nText."
        files = [
            ("parent", "Parent", "rules_x", "parent", body),
            ("weather", "Weather", "rules_x", "weather", "Rain."),
            ("twin", "Twin", "rules_x", "twin", "One."),
            ("twin-two", "Twin", "other", "twin", "Two."),
            ("linked", "Linked", "rules_x", "linked", "L."),
            ("child", "Child", "rules_x", "child", "C."),
            ("role", "Role", "rules_x", "role", "R."),
            ("moved-here", "Moved", "other", "moved_here", "M."),
            ("tail", 'The "Tail"', "rules_x", "tail", "T."),
        ]
        files.append(("guest", "Guest", "rules_x", "guest", "G."))
        (self.root / "publications.toml").write_text(
            '[[publication]]\nid = "a"\n\n[[publication]]\nid = "guest-book"\nthird_party = true\n', encoding="utf-8")
        for name, title, path, record, text in files:
            (self.root / "entries" / "rule" / f"{name}.md").write_text(
                entry(f"ref/rule/{name}", title, f"json/{path}.json", record, text), encoding="utf-8")
        guest = self.root / "entries" / "rule" / "guest.md"
        guest.write_text(guest.read_text(encoding="utf-8").replace('["a"]', '["guest-book"]'), encoding="utf-8")
        child = {"parent_topics": ["parent"]}
        data = {name: child for name in ("weather", "twin", "linked", "child", "role", "guest", "tail")}
        data["parent"] = {"subtopics": TOPICS}
        (self.ds / "json" / "rules_x.json").write_text(json.dumps(data), encoding="utf-8")
        (self.ds / "json" / "other.json").write_text(
            json.dumps({"twin": {}, "moved_here": {}}), encoding="utf-8")
        (self.root / "aliases.toml").write_text(
            '[[entries]]\nold = "ref/rule/moved"\ntarget = "ref/rule/moved-here"\n', encoding="utf-8")
        (self.root / "books" / "a.toml").write_text(
            '[[books]]\nsource = "a"\n[[books.chapters]]\ntitle = "Parent"\nentry = "ref/rule/parent"\n'
            '[[books.chapters.children]]\ntitle = "Child"\nentry = "ref/rule/child"\n', encoding="utf-8")
        self.parent = self.root / "entries" / "rule" / "parent.md"

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self, *args):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.root), "--dataset", str(self.ds),
                               "--review", str(self.review), *args], capture_output=True, text=True)

    def targets(self):
        return [l.split('"')[1] for l in self.parent.read_text(encoding="utf-8").split("\n")
                if l.startswith("target = ")]

    def test_apply_and_check(self):
        self.assertEqual(self.run_script("--apply").returncode, 0)
        self.assertEqual(self.targets(), ["ref/rule/weather", "ref/rule/twin", "ref/rule/child", "ref/rule/moved-here", "ref/rule/tail"])
        text = self.parent.read_text(encoding="utf-8")
        self.assertIn('title = "The \\"Tail\\""', text)
        # after the introduction and before the entry's own first section
        self.assertLess(text.index("|1|"), text.index("::: entry-link"))
        self.assertLess(text.rindex("::: entry-link"), text.index("## Role"))
        rows = {r.split("\t")[1]: r.split("\t")[2:5] for r in self.review.read_text(encoding="utf-8").splitlines()[1:]}
        self.assertEqual(rows["twin"], ["collision", "ref/rule/twin ref/rule/twin-two", "ref/rule/twin"])
        self.assertEqual(rows["moved"][0::2], ["no-record", "ref/rule/moved-here"])
        self.assertEqual(rows["lost"], ["no-entry", "", ""])
        before = self.parent.read_text(encoding="utf-8")
        self.assertEqual(self.run_script("--apply").returncode, 0)
        self.assertEqual(self.parent.read_text(encoding="utf-8"), before)

    def test_check_exit_codes(self):
        self.run_script()
        self.assertEqual(self.run_script("--check").returncode, 1)
        self.run_script("--apply")
        r = self.run_script("--check")
        self.assertEqual(r.returncode, 0, r.stdout)
        good = self.parent.read_text(encoding="utf-8")
        self.parent.write_text(good + '\n::: entry-link\ntarget = "ref/rule/nowhere"\ntitle = "X"\n:::\n', encoding="utf-8")
        self.assertEqual(self.run_script("--check").returncode, 2)
        swapped = good.replace("ref/rule/weather", "@@").replace("ref/rule/twin\"", "ref/rule/weather\"").replace("@@", "ref/rule/twin")
        self.parent.write_text(swapped, encoding="utf-8")
        r = self.run_script("--check")
        self.assertEqual(r.returncode, 2, r.stdout)
        self.assertIn("another order", r.stdout)


if __name__ == "__main__":
    unittest.main()
