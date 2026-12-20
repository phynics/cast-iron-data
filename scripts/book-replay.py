#!/usr/bin/env python3
"""Reproduce an exact reviewed class-option batch in disposable Git exports."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import tomllib
from collections import defaultdict


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def tsv(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def publication(book):
    return [f"scripts/class-options/540-{book}.{suffix}"
            for suffix in ("tsv", "proposals.toml", "decisions.tsv")]


def entry_path(eid):
    return f"entries/{eid.removeprefix('ref/')}.md"


def table(header, rows):
    return "".join("\t".join(map(str, row)) + "\n" for row in [header, *rows])


def compare(actual, expected, label):
    require(actual == expected, f"{label}: differs from reviewed evidence")


def snapshot(root):
    files = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            files[path.relative_to(root)] = ("link", os.readlink(path))
        elif path.is_file():
            files[path.relative_to(root)] = (path.stat().st_mode & stat.S_IXUSR, sha(path.read_bytes()))
    return files


def compare_trees(actual, expected, label):
    before, after = snapshot(expected), snapshot(actual)
    differences = sorted(path for path in before.keys() | after.keys()
                         if before.get(path) != after.get(path))
    require(not differences, f"{label}: {len(differences)} differing paths: {differences[:5]}")


def records(text, suffix, owners):
    if suffix.endswith(".toml"):
        return [raw.rstrip("\n") for raw in re.findall(
            r"^\[\[entry\]\]\n.*?(?=^\[\[entry\]\]\n|\Z)", text, re.M | re.S
        ) if tomllib.loads(raw)["entry"][0]["id"] not in owners]
    return [line for line in text.splitlines(keepends=True)[1:]
            if line.split("\t", 1)[0] not in owners]


def source_key(text, allow_period):
    text = re.sub(r"\[([^\]\n]+)\]\(ref/[^)]+\)", r"\1", text)
    text = re.sub(r"\((APG|ACG|UM|UC|OA|HA)\)", r"\1", text)
    text = text.replace("_", "").replace("**", "").replace("\u00ad", "")
    text = " ".join(text.translate(str.maketrans({"’": "'", "−": "-", "–": "-", "‘": "'"})).split())
    return text.removesuffix(".") if allow_period else text


class Replay:
    def __init__(self, config, tools, repo, out):
        self.config = tomllib.loads(config.read_text())
        self.packet = (config.parent / self.config["packet"]).resolve()
        self.tools = {key: (tools.parent / value).resolve()
                      for key, value in tomllib.loads(tools.read_text()).items()}
        self.repo = repo
        self.out = out
        self.env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        self.env.pop("PYTHONOPTIMIZE", None)  # The reviewed adapters use assertions.
        self.groups = defaultdict(list)
        self.base = self.config["base"]
        self.frozen = self.config["frozen"]
        self.integrated = self.config.get("integrated")
        revisions = [self.base, self.frozen]
        if self.integrated is not None:
            revisions.append(self.integrated)
        for rev in revisions:
            require(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", rev), f"expected full commit SHA: {rev}")
            compare(self.git("rev-parse", f"{rev}^{{commit}}").decode().strip(), rev, "commit")
        compare(self.git("rev-parse", f"{self.frozen}^^{{tree}}"),
                self.git("rev-parse", f"{self.base}^{{tree}}"), "frozen parent tree")
        ids = set()
        for entry in self.config["entries"]:
            eid, book = entry["id"], entry["book"]
            require(re.fullmatch(r"ref/[a-z0-9-]+/[a-z0-9-]+", eid) and
                    re.fullmatch(r"[a-z0-9-]+", book) and eid not in ids, (eid, book))
            ids.add(eid)
            self.groups[book].append(eid)
        require(ids, "no configured entries")
        self.changed = {entry_path(eid) for eid in ids}
        self.changed.update(path for book in self.groups for path in publication(book))
        self.protected = set(self.config["protected"])
        require(not self.changed & self.protected, "changed and protected paths overlap")
        self.cleanup = tsv(self.packet / "root-only-cleanup.tsv")
        self.cleanup_paths = {row["path"] for row in self.cleanup}
        compare(len(self.cleanup), self.config["cleanup_count"], "cleanup count")
        compare(len({row["raw_sha256"] for row in self.cleanup}), len(self.cleanup), "unique cleanup records")
        owners = ids
        if "cleanup_owners" in self.config:
            declared = self.config["cleanup_owners"]
            require(isinstance(declared, list) and all(isinstance(owner, str) for owner in declared),
                    "cleanup_owners must be an array of entry IDs")
            owners = set(declared)
            compare(len(owners), len(declared), "unique declared cleanup owners")
            require(owners <= ids, f"declared cleanup owners outside batch: {sorted(owners - ids)}")
        compare({row["entry"] for row in self.cleanup}, owners, "cleanup ownership")
        require(self.cleanup_paths <= self.protected, "cleanup outside protected paths")
        self.cleanup_hashes = dict(
            line.split("\t")[::-1] for line in
            (self.packet / "checks/root-cleanup-preview-sha256.tsv").read_text().splitlines()
        )
        compare(set(self.cleanup_hashes), self.cleanup_paths, "cleanup hash paths")
        self.archive = {}

    def git(self, *args):
        return subprocess.check_output(["git", "-C", self.repo, *args], env=self.env)

    def blob(self, rev, path):
        return self.git("cat-file", "blob", f"{rev}:{path}")

    def log(self, label, cwd, *args):
        with (self.out / f"{label}.log").open("wb") as stream:
            subprocess.run(args, cwd=cwd, env=self.env, stdout=stream,
                           stderr=subprocess.STDOUT, check=True)

    def export(self, rev, root):
        root.mkdir()
        with tempfile.TemporaryFile() as archive:
            subprocess.run(["git", "-C", self.repo, "archive", rev], stdout=archive,
                           env=self.env, check=True)
            archive.seek(0)
            subprocess.run(["tar", "-xf", "-", "-C", root], stdin=archive, check=True)

    def prepare(self, work):
        self.log("source-witnesses", self.packet, "sha256sum", "-c", "source-witnesses.sha256")
        self.log("source-pdfs", self.packet, "sha256sum", "-c", "source-pdfs.sha256")
        copied = work / "source-packet"
        copied.mkdir()
        for path in {Path(row.split(maxsplit=1)[1]) for row in
                     (self.packet / "source-witnesses.sha256").read_text().splitlines()}:
            require(not path.is_absolute() and ".." not in path.parts, path)
            (copied / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(self.packet / path, copied / path)
        for name in ("project-source.py", "build.py"):
            shutil.copyfile(self.packet / name, copied / name)
        self.log("extract", work, sys.executable, copied / "project-source.py")
        for entry in self.config["entries"]:
            path = Path("source") / f"{entry['id'].split('/')[-1]}-spans.json"
            compare((copied / path).read_bytes(), (self.packet / path).read_bytes(), path)
        for line in (self.packet / "archived-raw.jsonl").read_text().splitlines():
            row = json.loads(line)
            raw = row["raw"].encode()
            key = row["path"], row["sha256"]
            compare(sha(raw), row["sha256"], key)
            compare(self.blob(self.base, row["path"]).count(raw), 1, key)
            self.archive[key] = raw
        return copied

    def verify_scope(self, rev, root, integrated):
        changed = self.changed | self.cleanup_paths if integrated else self.changed
        compare(set(self.git("diff", "--name-only", self.base, rev).decode().splitlines()),
                changed, "scope")
        self.git("diff", "--check", self.base, rev)
        scopes = self.git("diff", "--name-status", self.base, rev)
        if not integrated:
            compare(scopes, (self.packet / "checks/scope.tsv").read_bytes(), "scope status")
        header = ["path", "git_blob", "sha256", "bytes", "status"]
        rows = []
        for path in sorted(changed | self.protected):
            raw = self.blob(rev, path)
            compare((root / path).read_bytes(), raw, path)
            if path not in changed:
                compare(raw, self.blob(self.base, path), path)
            if integrated:
                if path in self.cleanup_paths:
                    compare(sha(raw), self.cleanup_hashes[path], path)
                else:
                    compare(raw, self.blob(self.frozen, path), path)
            oid = self.git("rev-parse", f"{rev}:{path}").decode().strip()
            rows.append([path, oid, sha(raw), len(raw), "changed" if path in changed else "preserved"])
        manifest = table(header, rows)
        if not integrated:
            compare(manifest.encode(), (self.packet / "checks/exact-sha-blob-manifest.tsv").read_bytes(),
                    "frozen blob manifest")
        stage = "integrated" if integrated else "frozen"
        (self.out / f"{stage}-manifest.tsv").write_text(manifest)
        (self.out / f"{stage}-scope.tsv").write_bytes(scopes)

    def audit(self, root, source, stage):
        baseline_paths = set(self.git("ls-tree", "-r", "--name-only", self.base).decode().splitlines())
        for book, ids in self.groups.items():
            for path in publication(book):
                baseline = self.blob(self.base, path).decode() if path in baseline_paths else ""
                current = (root / path).read_text()
                compare(records(current, path, ids), records(baseline, path, ids), f"unrelated records in {path}")
        audit = []
        for entry in self.config["entries"]:
            eid = entry["id"]
            ledger, proposal, decisions = [root / path for path in publication(entry["book"])]
            rows = [row for row in tsv(ledger) if row["entry"] == eid]
            notes = [row for row in tsv(decisions) if row["entry"] == eid]
            proposals = [row for row in tomllib.loads(proposal.read_text())["entry"]
                         if row["id"] == eid]
            prints = {row["anchor"]: row["print"] for row in proposals}
            compare(len(prints), len(proposals), eid)
            spans = json.loads((source / "source" / f"{eid.split('/')[-1]}-spans.json").read_text())
            anchors = [span["anchor"] for span in spans]
            compare(len(anchors), len(set(anchors)), eid)
            compare(set(prints), set(anchors), eid)
            if entry["ordered_proposals"]:
                compare(list(prints), anchors, eid)
            compare([row["anchor"] for row in rows], anchors, eid)
            compare([row["anchor"] for row in notes], anchors, eid)
            for span, row, note in zip(spans, rows, notes, strict=True):
                anchor = span["anchor"]
                printed = prints[anchor]
                allow_period = anchor in entry["terminal_periods"]
                compare(source_key(span["text"], allow_period), source_key(printed, allow_period), (eid, anchor))
                compare(row["print_sha256"], sha(printed.encode()), (eid, anchor))
                compare(row["page"], span.get("page", entry["page"]), (eid, anchor))
                tag = re.search(r"\((Ex|Sp|Su)\)$", span["heading"])
                compare((row["status"], row["note"], note["decision"], row["ability_tag"]),
                        ("written", note["note"], "print", tag[1] if tag else ""), (eid, anchor))
                audit.append([eid, anchor, row["page"], sha(span["text"].encode()), sha(printed.encode())])
        (self.out / f"{stage}-source.tsv").write_text(
            table(["entry", "anchor", "folio", "source_sha256", "proposal_sha256"], audit))

    def apply_cleanup(self, root):
        updated = {path: (root / path).read_bytes() for path in self.cleanup_paths}
        for row in self.cleanup:
            path = row["path"]
            raw = self.archive[path, row["raw_sha256"]]
            compare(updated[path].count(raw), 1, (path, row["name"]))
            section = "exception" if Path(path).name == "power-exceptions.toml" else "resolution"
            item, = tomllib.loads(raw.decode())[section]
            compare((item["id"], item["name"], str(item["occurrence"]), item["span_sha256"]),
                    (row["entry"], row["name"], row["occurrence"], row["span_sha256"]), path)
            updated[path] = updated[path].replace(raw, b"", 1)
        for path, raw in updated.items():
            compare(sha(raw), self.cleanup_hashes[path], path)
            if self.integrated is not None:
                compare(raw, self.blob(self.integrated, path), path)
        for path, raw in updated.items():
            (root / path).write_bytes(raw)
        (self.out / "cleanup.tsv").write_text(
            "".join(f"{self.cleanup_hashes[path]}\t{path}\n" for path in sorted(updated)))

    def run_writer(self, root, tree, label, book, ids):
        args = [arg for eid in ids for arg in ("--entry", eid)]
        self.log(label, root, sys.executable, root / "scripts/feature-prose-540-class-options.py",
                 tree, "--write", "--book", book, *args)

    def rebuild(self, root, frozen, source):
        # The reviewed packet owns source-specific extraction and retirement policy.
        git_dir = self.git("rev-parse", "--path-format=absolute", "--git-common-dir").decode().strip()
        with (self.out / "prepare-reviewed.log").open("wb") as stream:
            subprocess.run([sys.executable, source / "build.py",
                            *(entry["id"].split("/")[-1] for entry in self.config["entries"])],
                           cwd=root, env={**self.env, "GIT_DIR": git_dir, "GIT_WORK_TREE": str(root)},
                           stdout=stream, stderr=subprocess.STDOUT, check=True)
        for book, ids in self.groups.items():
            self.run_writer(root, root, f"apply-{book}", book, ids)
        self.log("apply-fmt", root, self.tools["checker"], "fmt", root)
        compare_trees(root, frozen, "reviewed writer output")
        for path in ("archived-raw.jsonl", "root-only-cleanup.tsv", "checks/source-to-proposal.tsv",
                     "checks/historical-resolution-spans.tsv", "checks/permanent-coverage.tsv"):
            compare((source / path).read_bytes(), (self.packet / path).read_bytes(), path)

    def per_book(self, root, work, stage):
        for book, ids in self.groups.items():
            args = [arg for eid in ids for arg in ("--entry", eid)]
            self.log(f"{stage}-ledger-{book}", root, sys.executable,
                     "scripts/feature-prose-540-class-options.py", ".", "--check", "--book", book)
            label = f"{stage}-sentences-{book}"
            self.log(label, root, sys.executable, "scripts/check-class-option-sentences.py",
                     ".", "--book", book, *args)
            compare((self.out / f"{label}.log").read_bytes(),
                    (self.packet / "checks" / f"sentences-{book}.log").read_bytes(), label)
            with tempfile.TemporaryDirectory(dir=work) as scratch:
                tree = Path(scratch)
                shutil.copytree(root / "books", tree / "books")
                for path in ["corpus.toml", "publications.toml", "legal.toml", "exclusions.toml",
                             *publication(book), *(entry_path(eid) for eid in ids)]:
                    dest = tree / path
                    dest.parent.mkdir(exist_ok=True, parents=True)
                    shutil.copyfile(root / path, dest)

                before = snapshot(tree)
                self.run_writer(root, tree, f"{stage}-replay-{book}", book, ids)
                self.log(f"{stage}-replay-fmt-{book}", root, self.tools["checker"], "fmt", tree)
                compare(snapshot(tree), before, f"{stage} writer and formatter replay for {book}")
                (self.out / f"{stage}-replay-{book}.tsv").write_text(
                    table(["path", "sha256"], [[path, value[1]] for path, value in sorted(before.items())])
                )

    def verify(self, root, source, work, stage):
        self.audit(root, source, stage)
        self.per_book(root, work, stage)
        self.log(f"{stage}-full-ledger", root, sys.executable, self.tools["full_ledger"])
        self.log(f"{stage}-fmt", root, self.tools["checker"], "fmt", "--check", root)
        self.log(f"{stage}-corpus", root, self.tools["checker"], "check", root)
        self.log(f"{stage}-power-queue", root, sys.executable, "scripts/rewrite-class-option-powers.py", ".", "--check")
        self.log(f"{stage}-errata", root, sys.executable, "scripts/errata.py", ".", "--check")

    def compile(self, root, work, stage):
        mutex = self.tools["mutex"]
        require(mutex.is_file(), f"shared mutex missing: {mutex}")
        guards = self.tools["guards"]
        content = work / f"{stage}-content"
        self.log(f"{stage}-guarded-compile", root, "flock", mutex, self.tools["compiler"],
                 "--corpus", root, "--out", content, "--reports", work / f"{stage}-reports",
                 "--published", guards / "published-ids.txt", "--book-slots", guards / "published-books.txt")
        manifest = (content / "manifest.json").read_bytes()
        compare(manifest, (self.packet / "checks/content/manifest.json").read_bytes(),
                f"{stage} compiled manifest")
        (self.out / f"{stage}-compiled-manifest.json").write_bytes(manifest)

    def run(self, work):
        source = self.prepare(work)
        base, frozen, integrated = (work / stage for stage in ("base", "frozen", "integrated"))
        self.export(self.base, base)
        (source / "checks").mkdir()
        self.export(self.frozen, frozen)
        self.rebuild(base, frozen, source)
        self.verify_scope(self.frozen, frozen, False)
        self.verify(frozen, source, work, "frozen")
        self.apply_cleanup(frozen)
        self.log("cleanup-corpus", frozen, self.tools["checker"], "check", frozen)
        self.compile(frozen, work, "cleanup")
        if self.integrated is not None:
            self.export(self.integrated, integrated)
            self.verify_scope(self.integrated, integrated, True)
            compare_trees(frozen, integrated, "cleanup export versus integrated tree")
            self.verify(integrated, source, work, "integrated")
            self.compile(integrated, work, "integrated")
        (self.out / "pass.tsv").write_text(table(
            ["batch", "base", "frozen", "integrated"],
            [[self.config["batch"], self.base, self.frozen, self.integrated or "-"]],
        ))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("--tools", type=Path, required=True)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--out", type=Path, required=True, help="new directory for logs and parity evidence")
    args = parser.parse_args()
    out = args.out.resolve()
    try:
        config = args.config.resolve()
        packet = (config.parent / tomllib.loads(config.read_text())["packet"]).resolve()
        require(not out.is_relative_to(packet), "output directory must be outside the reviewed packet")
        out.mkdir()
        with tempfile.TemporaryDirectory(prefix="book-replay-") as work:
            Replay(config, args.tools.resolve(), args.repo.resolve(), out).run(Path(work))
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"book replay failed: {exc}\nlogs: {out}\n")


if __name__ == "__main__":
    main()
