#!/usr/bin/env python3
"""Check written class-option sentences against the reviewed print proposals in both directions."""
from __future__ import annotations

import argparse
from dataclasses import replace
import hashlib
import importlib.util
import re
import sys
from pathlib import Path


RULES_PATH = Path(__file__).with_name("feature-prose-540-class-options.py")
RULES_SPEC = importlib.util.spec_from_file_location("class_option_sentence_rules", RULES_PATH)
if RULES_SPEC is None or RULES_SPEC.loader is None:
    raise RuntimeError(f"cannot load shared class-option sentence rules: {RULES_PATH}")
RULES = importlib.util.module_from_spec(RULES_SPEC)
sys.modules[RULES_SPEC.name] = RULES
RULES_SPEC.loader.exec_module(RULES)

DIGITS = re.compile(r"\d+")
WORDS = re.compile(r"[a-z]+(?:['’][a-z]+)?|\d+", re.I)
HEADING = re.compile(r"^#{1,6}\s+(.*?)(?:\s*\{#([^}]+)\})?\s*$")
SENTENCES = re.compile(r"(?<=[.!?])[\"’”)]*\s+|\n+\s*\n+")


def plain(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^\s*#{1,6}\s+.*$", "", text, flags=re.M)
    text = re.sub(r"[*_`~]", "", text)
    text = re.sub(r"\\([\\`*_{}\[\]()#+.!-])", r"\1", text)
    return " ".join(text.split())


def sentences(text: str) -> list[str]:
    text = re.sub(r"^[ \t]*#{1,6}[ \t]+[^\n]*$", "", text, flags=re.M)
    return [normalized for part in SENTENCES.split(text)
            if len(re.findall(r"[A-Za-z]", normalized := plain(part))) >= 8]


def near_match(a: str, b: str) -> bool:
    if DIGITS.findall(a) != DIGITS.findall(b) or len(RULES.NEGATIONS.findall(a)) != len(RULES.NEGATIONS.findall(b)):
        return False
    words_a = WORDS.findall(a.casefold())
    words_b = WORDS.findall(b.casefold())
    if len(words_a) != len(words_b):
        return False
    changed = [(x, y) for x, y in zip(words_a, words_b) if x != y]
    return (len(changed) == 1 and min(len(changed[0][0]), len(changed[0][1])) >= 6
            and RULES.one_misprint(*changed[0]))


def match_count(source: list[str], target: list[str]) -> int:
    remaining = list(target)
    found = 0
    for sentence in source:
        exact = next((i for i, candidate in enumerate(remaining) if plain(sentence).casefold() == plain(candidate).casefold()), None)
        candidate = exact if exact is not None else next((i for i, item in enumerate(remaining) if near_match(sentence, item)), None)
        if candidate is not None:
            remaining.pop(candidate)
            found += 1
    return found


def self_test() -> int:
    fixture = argparse.Namespace(id="ref/mystery/example", body="### Revelations\n\nThe example speaks.")
    rows = [
        dict(anchor="deities", feature="Deities", shape="section"),
        dict(anchor="revelations", feature="Revelations", shape="section"),
    ]
    proposals = [
        dict(anchor="deities", print="Deities: Milani and Pharasma."),
        dict(anchor="revelations", print="The example speaks."),
    ]
    alpha = "The first printed power grants bright sight."
    beta = "The second printed power grants swift flight."
    intro = "The opening describes the option."
    run_in = "**Deities:** The gods grant their favor."
    template = f"{intro}\n\n{run_in}\n\n## Alpha {{#alpha}}\n\n%s\n\n## Beta {{#beta}}\n\n%s"
    expected = template % (alpha, beta)
    swapped = template % (beta, alpha)
    misplaced = expected.replace(intro, "The gods grant their favor.").replace(run_in, f"**Deities:** {intro}")
    alias_entry = argparse.Namespace(id="ref/domain/example", body="### Deity {#sec-deities}\n\nMilani and Pharasma.")
    alias_rows = [dict(anchor="deity", feature="Deity", shape="section")]
    alias_proposals = [dict(anchor="deity", print="Milani and Pharasma.")]
    repeated = "## Alpha {#alpha}\n\n**Granted Powers:** %s\n\n## Beta {#beta}\n\n**Granted Powers:** %s"
    checks = [
        (reviewed_body(alias_entry, alias_rows, alias_proposals, "core-rulebook"), "\n" + alias_entry.body + "\n"),
        (compare_spans(repeated % (alpha, beta), repeated % (alpha, beta), {"Granted Powers"}),
         ((2, 2, 2, 2), [])),
        (compare_spans(repeated % (alpha, beta), repeated % (beta, alpha), {"Granted Powers"}),
         ((0, 2, 0, 2), ["alpha/Granted Powers", "beta/Granted Powers"])),
        (compare_spans(expected, expected, {"Deities"})[0], (4, 4, 4, 4)),
        (compare_spans(expected, expected.replace("**Deities:**", "Deities:"), {"Deities"})[0], (4, 4, 4, 4)),
        (compare_spans(expected, swapped, {"Deities"}), ((2, 4, 2, 4), ["alpha", "beta"])),
        (compare_spans(expected, misplaced, {"Deities"}), ((2, 4, 2, 4), ["preamble", "Deities"])),
        (compare_spans(expected, expected + "\n\n" + beta, {"Deities"}),
         ((4, 4, 4, 5), ["beta"])),
        (reviewed_body(fixture, rows, proposals, "fixture"),
         "\n**Deities:** Milani and Pharasma.\n\n### Revelations\n\nThe example speaks.\n"),
        (near_match("The target is affected.", "The target is affectd."), True),
        (near_match("The target is affected.", "The target is aff ected."), False),
        (near_match("The effect may work.", "The effect can work."), False),
        (near_match("At 2nd level, the power lasts.", "At 3rd level, the power lasts."), False),
        (near_match("The target is not immune.", "The target is immune."), False),
        (near_match("The target isn’t immune.", "The target is immune."), False),
        (near_match("The creature will increase its speed.", "The creature will decrease its speed."), False),
        (near_match("The target is either visible or audible.", "The target is neither visible or audible."), False),
        (near_match("The target is able to see the bard.", "The target is unable to see the bard."), False),
        (near_match("The effect lasts longer than one round.", "The effect lasts longer then one round."), False),
        (near_match("The swift action begins the effect.", "The shift action begins the effect."), False),
        (near_match("The creature can move freely.", "The creature can more freely."), False),
        (near_match("The creature gains a free action.", "The creature gains a fire action."), False),
        (near_match("The target is neither visible nor audible.", "The target is visible nor audible."), False),
        (near_match("The target is visible nor audible.", "The target is visible audible."), False),
        (match_count(["A sentence.", "A sentence."], ["A sentence."]), 1),
        (sentences("A wrapped phrase\ncontinues here\n\n**Next label:** A separate paragraph."),
         ["A wrapped phrase continues here", "Next label: A separate paragraph."]),
        (sentences("### Revelations\n\nThe first option.\n\n#### Final Revelation {#sec-final-revelation}\n\nThe last option."),
         ["The first option.", "The last option."]),
    ]
    book = "core-rulebook"
    eid = "ref/sorcbloodline/draconic"
    anchor = "sec-linnorm-wildblooded-mutation"
    proposal = "This variant replaces claws.\n\n#### Bloodline Powers\n\nThe power deals damage."
    body = ("**Claws (Su)**\n\n**Ability:** You gain claws.\n\n"
            f"### Linnorm (Wildblooded Mutation) {{#{anchor}}}\n\n{proposal}\n\n"
            "### Editorial note\n\nThis lies outside the variant.")
    entry = argparse.Namespace(id=eid, body=body)
    _, span = RULES.powers_of(entry)[0]
    variant = dict(anchor=anchor, shape="variant", status="written", span_sha256="", book="ultimate-magic", page="71",
                   print_sha256=hashlib.sha256(proposal.encode()).hexdigest())
    held = dict(anchor="claws", shape="multi", status="hold", span_sha256=span)
    props = [{"anchor": anchor, "print": proposal}]
    checks.append((RULES.partial_variant_body(entry, book, [variant, held], props, anchor), (proposal, proposal)))
    for invalid_entry, invalid_rows, invalid_props in (
        (argparse.Namespace(id=eid, body=body.replace(f"{{#{anchor}}}", "{#wrong}")), [variant, held], props),
        (argparse.Namespace(id=eid, body=body + f"\n\n### Again {{#{anchor}}}"), [variant, held], props),
        (argparse.Namespace(id=eid, body=body.replace("The power deals damage.", "**Effect:** Extra import.")), [variant, held], props),
        (entry, [variant, {**held, "status": "written"}], props),
        (entry, [variant, {**held, "span_sha256": "foreign span"}], props),
        (entry, [variant, held], [{"anchor": anchor, "print": "Unbound text."}]),
    ):
        try:
            RULES.partial_variant_body(invalid_entry, book, invalid_rows, invalid_props, anchor)
        except ValueError:
            checks.append((True, True))
        else:
            checks.append((False, True))
    for actual, expected in checks:
        if actual != expected:
            raise AssertionError(f"sentence-check self-test: got {actual!r}, expected {expected!r}")
    print(f"self-test: {len(checks)} checks passed")
    return 0


def reviewed_body(entry, rows, proposals, book: str) -> str:
    printed = RULES.unique_proposals(entry.id, rows, proposals)
    if len(rows) == 1 and rows[0]["shape"] == "single":
        return printed[(entry.id, rows[0]["anchor"])]
    levels = RULES.old_heading_levels(entry.body)
    for row in rows:
        key = (entry.id, row["anchor"])
        if row["shape"] != "section" or key not in printed:
            continue
        slug = RULES.fp.slugify(RULES.fp.ABILITY_TAG.sub("", row["feature"]))
        label = re.escape(row["feature"])
        alias = RULES.SECTION_ALIASES.get(slug)
        heading = re.search(rf"^(#{{1,6}}) .+ \{{#sec-{re.escape(row['anchor'])}\}}$", entry.body, re.M)
        if heading:
            levels[slug] = len(heading[1])
        if alias:
            retained = re.search(rf"^(#{{1,6}}) .+ \{{#sec-{re.escape(alias)}\}}$", entry.body, re.M)
            if retained:
                levels.pop(slug, None)
                levels[alias] = len(retained[1])
        printed[key] = re.sub(rf"^\*{{0,2}}{label}:\*{{0,2}}\s*", "", printed[key], flags=re.I)
    body, _ = RULES.convert_multi(entry.id, rows, printed, RULES.heading_keys(entry.body), levels, book)
    return body


def sentence_spans(body: str, run_ins: set[str]) -> dict[tuple[str, str], list[str]]:
    """Assign every prose line once to the preamble, a heading key or a reviewed run-in."""
    key = ("preamble", "", "")
    parent = ""
    spans: dict[tuple[str, str, str], list[str]] = {key: []}
    for line in body.splitlines():
        heading = HEADING.fullmatch(line)
        prefix, colon, _ = line.partition(":")
        label = plain(prefix) if colon else ""
        if heading:
            parent = heading[2] or "sec-" + RULES.fp.slugify(heading[1])
            key = ("heading", parent, "")
        elif label in run_ins:
            key = ("run-in", label, parent)
        else:
            spans[key].append(line)
            continue
        if key in spans:
            location = f" under {key[2]!r}" if key[2] else ""
            raise ValueError(f"duplicate {key[0]} {key[1]!r}{location}")
        spans[key] = [] if heading else [line]
    return {key: sentences("\n".join(lines)) for key, lines in spans.items()}


def compare_spans(expected: str, body: str, run_ins: set[str] | None) -> tuple[tuple[int, int, int, int], list[str]]:
    if run_ins is None:
        # A single-power ledger row owns the entire entry body.
        printed = {("single", "", ""): sentences(expected)}
        actual = {("single", "", ""): sentences(body)}
    else:
        printed = sentence_spans(expected, run_ins)
        actual = sentence_spans(body, run_ins)
    print_found = print_total = entry_found = entry_total = 0
    mismatched = []
    for key in dict.fromkeys((*printed, *actual)):
        source, target = printed.get(key, []), actual.get(key, [])
        p_to_e, e_to_p = match_count(source, target), match_count(target, source)
        print_found += p_to_e
        print_total += len(source)
        entry_found += e_to_p
        entry_total += len(target)
        if key not in printed or key not in actual or p_to_e != len(source) or e_to_p != len(target):
            name = key[1] or key[0]
            mismatched.append(f"{key[2]}/{name}" if key[2] else name)
    return (print_found, print_total, entry_found, entry_total), mismatched


# Already reviewed and published in the E-06 representation at 887b99209.
# Digests bind the exact rendered spans and their independent source proposals.
PROTECTED_BLOODLINE_VARIANTS = {
    "ref/sorcbloodline/draconic": (
        "sec-linnorm-wildblooded-mutation",
        "18900bdd6373a67dc1b39925674f591ad4ab815365188a0cfc23264a34952e83",
        "faffe342de0b4c7723f7eb79497938fc88392a1fabacea9a1fde79db735e4536",
    ),
    "ref/sorcbloodline/fey": (
        "sec-sylvan-wildblooded-mutation",
        "2e9888e83d24c3d3035619e510fdeac824e8478dda3ced6e51e8cd7ba67b402e",
        "5057bcb3e4858f31d083d61ef61e742f6b3434243b5334164bdd4fd0654d2076",
    ),
}
COMPILED_LINNORM_SHA256 = "ae8c0b38b277e9c6977ee93c50d0eea627175b5119d6389b1a95f7600c86ea0c"


def split_protected_bloodline(entry, rows, proposals):
    anchor, span_hash, proposal_hash = PROTECTED_BLOODLINE_VARIANTS[entry.id]
    headings = list(RULES.VARIANT_HEADING.finditer(entry.body))
    keys = [m[1] for heading in headings if (m := re.search(r"\{#([^}]+)\}\s*$", heading[2]))]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate explicit heading key")

    def bounded_span(key, digest):
        found = [heading for heading in headings if RULES.heading_keys(heading[0]) == {key}]
        if len(found) != 1 or found[0][1] != "###":
            raise ValueError(f"{key}: expected one preserved level-3 heading")
        heading, = found
        end = next((other.start() for other in headings
                    if other.start() > heading.start() and len(other[1]) <= 3), len(entry.body))
        span = entry.body[heading.start():end]
        if hashlib.sha256(span.encode()).hexdigest() != digest:
            raise ValueError(f"{key}: preserved span differs from the reviewed baseline")
        return heading.start(), end, entry.body[heading.end():end].strip()

    row, = [row for row in rows if row["anchor"] == anchor]
    proposal, = [p["print"] for p in proposals if p["anchor"] == anchor]
    expected_source = RULES.PARTIAL_VARIANTS[("core-rulebook", entry.id, anchor)]
    if (row["shape"] != "variant" or row["status"] != RULES.LEDGER or row["span_sha256"]
            or (row["book"], row["page"]) != expected_source or row["print_sha256"] != proposal_hash or hashlib.sha256(proposal.encode()).hexdigest() != proposal_hash):
        raise ValueError(f"{anchor}: source proposal or ledger differs from the reviewed baseline")
    start, end, variant = bounded_span(anchor, span_hash)
    totals, mismatched = compare_spans(proposal, variant, set())
    if mismatched or RULES.norm(proposal) != RULES.norm(variant):
        raise ValueError(f"{anchor}: preserved prose differs from its reviewed source")
    ranges = [(start, end)]
    if entry.id == "ref/sorcbloodline/draconic":
        start, end, _ = bounded_span("sec-compiled-linnorm-table", COMPILED_LINNORM_SHA256)
        ranges.append((start, end))
    remainder = entry.body
    for start, end in sorted(ranges, reverse=True):
        remainder = remainder[:start] + remainder[end:]
    return replace(entry, body=remainder), [r for r in rows if r is not row], totals


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus", nargs="?", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--book", default="advanced-class-guide")
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--entry", action="append", help="check this exact written entry ID (repeatable)")
    scope.add_argument("--variant", action="append", metavar="ENTRY#ANCHOR",
                       help="check an approved written variant within a held parent (repeatable)")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    corpus = Path(args.corpus)
    ledger = RULES.read_tsv(RULES.tsv_file(corpus, args.book))
    proposals = RULES.read_props(RULES.proposals_file(corpus, args.book))
    by_entry = {}
    for row in ledger:
        by_entry.setdefault(row["entry"], []).append(row)
    written = {eid: rows for eid, rows in by_entry.items() if any(r["status"] == "written" for r in rows)}
    entries = {e.id: e for e in RULES.load_class_options(corpus, args.book)}
    if args.variant:
        failed = False
        for selector in dict.fromkeys(args.variant):
            eid, sep, anchor = selector.partition("#")
            if not sep or eid not in entries:
                parser.error(f"invalid variant selector {selector!r}; expected a known ENTRY#ANCHOR")
            try:
                printed, body = RULES.partial_variant_body(entries[eid], args.book, by_entry.get(eid, []),
                                                           proposals.get(eid, []), anchor)
            except ValueError as error:
                print(f"error: {error}")
                failed = True
                continue
            totals, mismatched = compare_spans(printed, body, set())
            p_to_e, n_printed, e_to_p, n_actual = totals
            same = bool(n_printed) and not mismatched and RULES.norm(printed) == RULES.norm(body)
            failed |= not same
            result = "verified" if same else "mismatch"
            print(f"{selector}: {result}, proposal → entry {p_to_e}/{n_printed}, "
                  f"entry → proposal {e_to_p}/{n_actual}; parent held")
        return int(failed)
    if args.entry:
        missing = set(args.entry) - written.keys()
        if missing:
            parser.error("entries outside this book's written ledger: " + ", ".join(sorted(missing)))
        written = {eid: rows for eid, rows in written.items() if eid in args.entry}

    print_found = print_total = entry_found = entry_total = 0
    failed = False
    for eid, rows in written.items():
        if eid not in entries or any(row["status"] != "written" for row in rows):
            print(f"error: {eid}: entry missing or ledger only partially written")
            failed = True
            continue
        entry = entries[eid]
        try:
            owned = proposals.get(eid, [])
            protected = (0, 0, 0, 0)
            if args.book == "core-rulebook" and eid in PROTECTED_BLOODLINE_VARIANTS:
                entry, rows, protected = split_protected_bloodline(entry, rows, owned)
                owned = [p for p in owned if p["anchor"] != PROTECTED_BLOODLINE_VARIANTS[eid][0]]
            rendered = reviewed_body(entry, rows, owned, args.book)
            run_ins = None
            if len(rows) != 1 or rows[0]["shape"] != "single":
                section_labels = {plain(row["feature"]) for row in rows if row["shape"] == "section"}
                run_ins = section_labels & {plain(label) for label in RULES.LABEL_ROW.findall(rendered)}
            (p_to_e, n_printed, e_to_p, n_actual), mismatched = compare_spans(rendered, entry.body, run_ins)
        except (KeyError, ValueError) as error:
            print(f"error: {eid}: {error}")
            failed = True
            continue
        print_found += p_to_e + protected[0]
        print_total += n_printed + protected[1]
        entry_found += e_to_p + protected[2]
        entry_total += n_actual + protected[3]
        if not n_printed or mismatched:
            failed = True
            spans = ", ".join(mismatched) or "no printed prose"
            print(f"error: {eid}: proposal → entry {p_to_e}/{n_printed}, entry → proposal {e_to_p}/{n_actual} ({spans})")
    print(f"proposal → entry: {print_found} of {print_total} sentences across {len(written)} written entries")
    print(f"entry → proposal: {entry_found} of {entry_total} sentences")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
