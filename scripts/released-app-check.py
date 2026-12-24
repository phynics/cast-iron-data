#!/usr/bin/env python3
"""Reads a compiled library with the code of the released app (phynics/cast-iron, branch `release`).

A reader whose app has not updated itself yet can still download the newest library, when both have
the same `SCHEMA_VERSION`. The other checks use the app's `main`, so they do not see that case.

    released-app-check.py <content dir> <xtask of the release> <source of the release>
    released-app-check.py --self-test

- The released reader refuses an entry: the check fails. The change needs a higher `SCHEMA_VERSION`
  in the app, so that the older app refuses the library as a whole and asks for an app update.
- The library has a higher schema than the released app: nothing to read. That app refuses it.
- The released app reads every entry but lays out a statistic wrongly: a warning, because the app can
  have the fix on `main` already.

It reads the entries only. The search index has a version of its own, and the catalog and the other
files of the library are not read here.
"""
import json
import pathlib
import re
import stat
import subprocess
import sys
import tempfile

LAYOUT = "the layout of the stat blocks"


def released_schema(source):
    text = (pathlib.Path(source) / "crates/schema/src/lib.rs").read_text(encoding="utf8")
    found = re.search(r"^pub const SCHEMA_VERSION: u32 = (\d+);", text, re.M)
    if not found:
        sys.exit("the source of the release names no SCHEMA_VERSION")
    return int(found[1])


def check(content, xtask, source):
    """Returns the exit code and one line that says why."""
    manifest = json.loads((pathlib.Path(content) / "manifest.json").read_text(encoding="utf8"))
    library, app = manifest["schema_version"], released_schema(source)
    if library > app:
        return 0, f"::notice::The library has schema {library}, the released app reads up to {app} and refuses it."
    run = subprocess.run(
        [str(pathlib.Path(xtask).resolve()), "stat-blocks", str(pathlib.Path(content).resolve())],
        capture_output=True, text=True, stdin=subprocess.DEVNULL,
    )
    if run.returncode == 0:
        return 0, "The released app reads every entry: " + (run.stdout.strip().splitlines() or [""])[-1]
    error = (run.stderr + run.stdout).strip()
    if LAYOUT in error:
        sys.stdout.write(error + "\n")
        return 0, "::warning::The released app reads every entry, but lays out some statistics wrongly (listed above)."
    return 1, "::error::The released app cannot read this library. " + error.replace("\n", " ")[:600]


def self_test():
    cases = [
        ("reads all", 11, 11, 0, "stat blocks: fine", 0, "reads every entry: stat blocks: fine"),
        ("older schema", 10, 11, 0, "stat blocks: fine", 0, "reads every entry"),
        ("refused entry", 11, 11, 1, "error: entries/item-000.json: unknown variant", 1, "::error::"),
        ("layout fault", 11, 11, 1, f"error: {LAYOUT} loses values", 0, "::warning::"),
        ("newer schema", 12, 11, 1, "must not run", 0, "::notice::"),
    ]
    for name, library, app, code, output, want, words in cases:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "crates/schema/src").mkdir(parents=True)
            (root / "crates/schema/src/lib.rs").write_text(f"pub const SCHEMA_VERSION: u32 = {app};\n")
            (root / "manifest.json").write_text(json.dumps({"schema_version": library}))
            tool = root / "xtask"
            tool.write_text(f"#!/bin/sh\necho '{output}'\nexit {code}\n")
            tool.chmod(tool.stat().st_mode | stat.S_IXUSR)
            got, line = check(root, tool, root)
            assert (got, words in line) == (want, True), (name, got, line)
    print(f"released-app-check: {len(cases)} cases pass")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif len(sys.argv) == 4:
        code, line = check(*sys.argv[1:])
        print(line)
        sys.exit(code)
    else:
        sys.exit(__doc__)
