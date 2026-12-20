#!/usr/bin/env python3
"""Check written class-option sentences directly against the printed PDF text."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import re
import sys
import tomllib
import unicodedata
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


CLASS_OPTIONS = load("class_options_for_sentence_audit", HERE.parent / "feature-prose-540-class-options.py")


# Direct page-region transcriptions for heads whose PDF text layer splits titles or mixes neighboring
# tables into the prose. These are checked against print separately from the writer's corrections.
PRINT_REGION_TEXT = {
    ("elemental-masters-handbook", "ref/oraclecurse/elemental-imbalance"): (
        "You wield an element’s might, but you are vulnerable to its opposite. Choose air, earth, fire, or water. "
        "If you select air, you gain vulnerability to acid, cannot benefit from any acid resistance or immunity, and cannot cast spells with the acid or earth descriptors. "
        "If you select earth, you gain vulnerability to electricity, cannot benefit from any electricity resistance or immunity, and cannot cast spells with the air or electricity descriptors. "
        "If you select fire, you gain vulnerability to cold, cannot benefit from any cold resistance or immunity, and cannot cast spells with the cold or water descriptors. "
        "If you select water, you gain vulnerability to fire, cannot benefit from any fire resistance or immunity, and cannot cast spells with the fire descriptor. "
        "As you advance in level, add the following spells to your oracle spells known based on your chosen element. "
        "At 1st level, add burning hands (fire), grease (earth), hydraulic push (water), or shocking grasp (air) to your spells known. "
        "At 5th level, add frigid touch (water), glitterdust (earth), levitate (air), or scorching ray (fire) to your spells known. "
        "At 10th level, add ball lightning (air), calcific touch (earth), ice storm (water), or wall of fire (fire) to your spells known. "
        "At 15th level, add chain lightning (air), contagious flame (fire), flesh to stone (earth), or freezing sphere (water) to your spells known."
    ),
    ("occult-adventures", "ref/phrenicamp/mimic-metamagic"): (
        "When the psychic gains this amplification, she chooses two metamagic feats; she need not have these feats to select them. "
        "When she casts a spell, she can spend points from her phrenic pool to apply one of the chosen feats to the linked spell "
        "without increasing the spell's level or casting time. She must spend a number of points equal to double the number of levels "
        "by which the feat normally increases a spell's level (minimum 2 points). If the metamagic feat alters the spell's casting time "
        "in a different way than the standard rules for a spontaneous caster using a metamagic feat (as in the case of Quicken Spell), "
        "it changes the casting time accordingly. The psychic can still apply metamagic feats she knows to the spell while using this "
        "amplification, increasing the casting time and spell level as normal. This amplification can be applied only to a spell that the "
        "chosen metamagic feat could normally affect, and only if the spellcaster can cast spells of a high enough level that she would be "
        "able to apply the metamagic feat in question to the linked spell. For example, an 11th-level psychic could spend 8 points to "
        "quicken a 1st-level spell, but couldn't quicken a 2nd-level spell because she's unable to cast 6th-level spells. This ability "
        "doesn't require her to have any free spell slots in the relevant level, however, so the psychic in the example could quicken a "
        "1st-level spell even if she had cast all her 5th-level spells for the day. A psychic can select this amplification multiple times, "
        "adding two additional options to the list of metamagic feats she can apply using this amplification each time."
    ),
    ("occult-adventures", "ref/phrenicamp/ongoing-defense"): (
        "The psychic can increase the duration of spells that improve her psychic defenses. She can spend 1 point from her phrenic pool "
        "when she casts any intellect fortress, mental barrier, thought shield, or tower of iron will spell to extend the spell's duration "
        "by 1 round."
    ),
    ("occult-adventures", "ref/phrenicamp/undercast-surge"): (
        "When the psychic undercasts a spell (see page 144), she can spend points from her phrenic pool to increase the spell's effective "
        "level, essentially using up a lower-level spell slot to cast a higher-level version of the spell. This costs 2 points per spell "
        "level increased. She can't use this ability to cast a version higher than the version she knows. For instance, a psychic who knows "
        "mind thrust III but not mind thrust IV could cast mind thrust II and spend 2 points to treat it as mind thrust III, but couldn't "
        "spend 4 points to treat it as mind thrust IV. This amplification can be linked only to spells that can be undercast."
    ),
}


def printed_region_text(book: str, entry_id: str, extracted: str) -> str:
    """Return a direct transcription of the printed region when the PDF text layer interleaves tables."""
    if book == "elemental-masters-handbook":
        family_slug = entry_id.split("/", 2)[1:] if entry_id.count("/") >= 2 else []
        if len(family_slug) == 2 and family_slug[0] in {"invtalent", "slayertalent"} and family_slug[1] in {
            "castling", "extra-earthcraft", "fortified-position", "unbalancing-trick"
        }:
            # The Rogue Talents introduction on p. 9 explicitly licenses these class mappings.
            cls = "investigator" if family_slug[0] == "invtalent" else "slayer"
            extracted = re.sub(r"\brogue\b", cls, extracted, flags=re.I)
    if book == "elemental-masters-handbook" and entry_id in {
        "ref/talent/petrifying-strike", "ref/talent/resonating-rumbles"
    }:
        # The asterisked Rogue talents share this paragraph before the talent heads on p. 9.
        shared = (
            "Talents marked with an asterisk (*) add effects to a character’s sneak attack. "
            "Only one of these talents can be applied to an individual attack, and the decision "
            "must be made before the attack roll is made. A character lacking the sneak attack "
            "class feature cannot select talents that add effects to a sneak attack."
        )
        return shared + " " + extracted
    return PRINT_REGION_TEXT.get((book, entry_id), extracted)


LINKED_CITATION_DROPS = {
    ("spymasters-handbook", "ref/ninjatrick/breath-of-the-ancestors"): "; _Pathfinder RPG Bestiary 3_ 92–103",
    ("magic-tactics-toolbox", "ref/talent/superior-sniper"): " (_Dirty Tactics Toolbox_ 10)",
    ("chronicle-of-legends", "ref/ninjatrick/spiritual-companion"): " (Pathfinder Player Companion: Legacy of Dragons 26)",
}


def printed_head_names(book: str, ledger: list[dict], entries: dict, entry_id: str) -> list[str]:
    """Include titles of options outside the rewrite, so their printed heads still bound adjacent text."""
    return ([CLASS_OPTIONS.print_match_title(book, row["entry"], row["feature"]) for row in ledger]
            + [CLASS_OPTIONS.print_match_title(book, entry.id, entry.title) for entry in entries.values()]
            + CLASS_OPTIONS.fp.ITALIC_HEADS.get(entry_id, []))


def plain(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\\([*])", r"\1", text)
    return " ".join(text.replace("**", "").replace("_", "").split()).casefold()


def sentences(text: str) -> list[str]:
    text = plain(text)
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+(?=[a-z0-9])", text) if part.strip()]


DIGITS = re.compile(r"\d+")
WORD = re.compile(r"[a-z]+(?:['’][a-z]+)?|\d+", re.I)
LIGATURES = str.maketrans({"æ": "ae", "œ": "oe", "ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"})


def words(text: str) -> list[str]:
    normalized = unicodedata.normalize("NFKD", plain(text)).translate(LIGATURES).replace("’", "'")
    return [word.casefold() for word in WORD.findall(normalized)]


def sentences_match(left: str, right: str) -> bool:
    left, right = plain(left), plain(right)
    if DIGITS.findall(left) != DIGITS.findall(right):
        return False
    if len(CLASS_OPTIONS.NEGATIONS.findall(left)) != len(CLASS_OPTIONS.NEGATIONS.findall(right)):
        return False
    a, b = words(left), words(right)
    if len(a) != len(b):
        return False
    differences = [(x, y) for x, y in zip(a, b) if x != y]
    if not differences:
        return True
    return (len(differences) == 1 and min(map(len, differences[0])) >= 6
            and CLASS_OPTIONS.one_misprint(*differences[0]))


def is_covered(sentence: str, body: str, errata: tuple[str, str] | None = None) -> tuple[bool, bool]:
    candidates = sentences(body)
    if any(sentences_match(sentence, candidate) for candidate in candidates):
        return True, False
    if errata:
        printed, corrected = errata
        printed_plain, corrected_plain = plain(printed), plain(corrected)
        sentence_plain = plain(sentence)
        candidates_plain = [plain(candidate) for candidate in candidates]
        if printed_plain in sentence_plain and any(corrected_plain in candidate for candidate in candidates_plain):
            return True, True
        if corrected_plain in sentence_plain and any(printed_plain in candidate for candidate in candidates_plain):
            return True, True
    return False, False


def tags_match(printed: str, ledger: str, entry: str) -> bool:
    return printed == ledger == entry


def starts_with_printed_intro(body: str, intro: str) -> bool:
    return bool(intro) and plain(body).startswith(plain(intro))


def hash_bound_print(row: dict[str, str], proposals: dict[tuple[str, str], str]) -> str | None:
    text = proposals.get((row["entry"], row["anchor"]))
    if text is None or hashlib.sha256(text.encode()).hexdigest() != row["print_sha256"]:
        return None
    return text


def eldritch_aid_print(source) -> str:
    """Extract only Eldritch Aid's opening and arcanist-selection sentence from its printed feat."""
    fp = CLASS_OPTIONS.fp
    printed_pages = [pdf_page for pdf_page in source.pages
                     if source.printed.get(pdf_page, pdf_page - fp.PAGE_OFFSET[0]) == 26]
    if len(printed_pages) != 1:
        raise ValueError(f"Advanced Class Origins p. 26: expected one mapped PDF page, found {len(printed_pages)}")
    blocks = fp.read_blocks(source, printed_pages[0], printed_pages[0])
    headings = [i for i, block in enumerate(blocks)
                if block.kind == "title" and block.page == 26
                and fp.namekey(block.plain()) == fp.namekey("Eldritch Aid")]
    if len(headings) != 1:
        raise ValueError(f"Advanced Class Origins p. 26: expected one Eldritch Aid heading, found {len(headings)}")
    following = []
    for block in blocks[headings[0] + 1:]:
        if block.kind == "title":
            break
        if block.kind == "para":
            following.append(block)
    openings = [block for block in following if block.runs and not block.runs[0][1]
                and not re.match(r"^\s*(?:Prerequisites?|Benefit|Special)\s*:", block.plain(), re.I)]
    specials = [block for block in following
                if re.match(r"^\s*Special\s*:", block.plain(), re.I)
                and block.runs and block.runs[0][1]]
    if len(openings) != 1:
        raise ValueError(f"Advanced Class Origins p. 26 Eldritch Aid: expected one opening paragraph, found {len(openings)}")
    if len(specials) != 1:
        raise ValueError(f"Advanced Class Origins p. 26 Eldritch Aid: expected one Special paragraph, found {len(specials)}")
    opening = openings[0].plain().strip()
    special = re.sub(r"^\s*Special\s*:\s*", "", specials[0].plain(), count=1, flags=re.I)
    selections = [sentence for sentence in sentences(special)
                  if re.search(r"\barcanist can select this feat as an exploit\b", sentence, re.I)]
    if not opening or len(sentences(opening)) != 1:
        raise ValueError("Advanced Class Origins p. 26 Eldritch Aid: opening must be one sentence")
    if len(selections) != 1 or len(re.findall(r"\bthis feat\b", selections[0], re.I)) != 1:
        raise ValueError("Advanced Class Origins p. 26 Eldritch Aid: expected one arcanist selection sentence with one 'this feat'")
    linked = re.sub(r"\bthis feat\b", "[Eldritch Aid](ref/feat/eldritch-aid)", selections[0], count=1, flags=re.I)
    return opening + " " + linked


def source_page(front: str, book: str) -> str:
    match = re.search(rf'publication = "{re.escape(book)}"[^\n]*\npage = "([^"]+)"', front)
    return match.group(1) if match else ""


APG_GREATER_SPIRIT_TOTEM = "ref/ragepower/greater-spirit-totem"
APG_DISTRACTING_ATTACK = CLASS_OPTIONS.APG_DISTRACTING_ATTACK
APG_WRITTEN_OPTION_REGIONS = {
    APG_DISTRACTING_ATTACK: CLASS_OPTIONS.SingleOptionRegion(
        "advanced-players-guide", 130, "Distracting Attack** (Ex)", "Distracting Attack** (Ex):",
        ((468, 800, 294, 456),), "to distracting attack.",
        region_folios=(130,)),
    "ref/oraclecurse/clouded-vision": CLASS_OPTIONS.SingleOptionRegion(
        "advanced-players-guide", 43, "Clouded Vision", "Clouded Vision:",
        ((468, 800, 186, 276),), "blindsight out to a range of 15 feet.",
        region_folios=(43,)),
    "ref/oraclecurse/deaf": CLASS_OPTIONS.SingleOptionRegion(
        "advanced-players-guide", 44, "Deaf", "Deaf:",
        ((108, 445, 618, 780),), "range of 30 feet.",
        region_folios=(44,)),
    "ref/oraclecurse/lame": CLASS_OPTIONS.SingleOptionRegion(
        "advanced-players-guide", 44, "Lame", "Lame:",
        ((108, 445, 996, 1050), (468, 800, 618, 672)), "immune to the exhausted condition.",
        region_folios=(44, 44), continuations=(1,)),
    APG_GREATER_SPIRIT_TOTEM: CLASS_OPTIONS.SingleOptionRegion(
        "advanced-players-guide", 77, "Spirit Totem, Greater (Su)", "Spirit Totem, Greater (Su):",
        ((108, 445, 978, 1050), (468, 800, 708, 762)), "least 10th level to select this rage power.",
        region_folios=(77, 77), continuations=(1,)),
    "ref/hex/hags-eye": CLASS_OPTIONS.SingleOptionRegion(
        "advanced-players-guide", 67, "Hag’s Eye (Su)", "Hag’s Eye (Su):",
        ((468, 800, 1014, 1050), (108, 445, 780, 870)), "spent in 1-minute increments.",
        region_folios=(67, 68), continuations=(1,)),
    "ref/hex/slumber": CLASS_OPTIONS.SingleOptionRegion(
        "advanced-players-guide", 66, "Slumber (Su)", "Slumber (Su):",
        ((468, 800, 942, 1050), (108, 445, 600, 636)), "be the target of this hex again for 1 day.",
        region_folios=(66, 67), continuations=(1,)),
}


BALANCE_WRITTEN_OPTION_REGIONS = {
    "ref/arcanedisc/beyond-morality": CLASS_OPTIONS.SingleOptionRegion(
        "champions-of-balance", 21, "Beyond Morality (Su)", "Beyond Morality (Su):",
        ((107, 445, 80, 314),), "select this discovery.", physical_page=23),
    "ref/arcanedisc/defensive-feedback": CLASS_OPTIONS.SingleOptionRegion(
        "champions-of-balance", 21, "Defensive Feedback (Su)", "Defensive Feedback (Su):",
        ((107, 445, 458, 566),), "10 points of damage prevented.", physical_page=23),
    "ref/arcanedisc/idealize": CLASS_OPTIONS.SingleOptionRegion(
        "champions-of-balance", 21, "Idealize (Su)", "Idealize (Su):",
        ((107, 445, 584, 675),), "select this discovery.", physical_page=23),
    "ref/discovery/collective-memory": CLASS_OPTIONS.SingleOptionRegion(
        "champions-of-balance", 20, "Collective Memory (Su)", "Collective Memory (Su):",
        ((468, 800, 170, 296),), "discovery before selecting this discovery.", physical_page=22),
    "ref/discovery/intuitive-understanding": CLASS_OPTIONS.SingleOptionRegion(
        "champions-of-balance", 20, "Intuitive Understanding (Sp)", "Intuitive Understanding (Sp):",
        ((468, 800, 314, 458),), "cognatogen discovery before selecting this discovery.", physical_page=22),
    "ref/ragepower/impelling-disarm": CLASS_OPTIONS.SingleOptionRegion(
        "champions-of-balance", 23, "Impelling Disarm (Ex)", "Impellin9 Disarm (Ex):",
        ((108, 445, 170, 512),), "4th level to select this rage power.", physical_page=25),
    "ref/discovery/anarchic-bombs": CLASS_OPTIONS.SingleOptionRegion(
        "champions-of-balance", 20, "Anarchic Bombs*", "Anarchic Bombs*:",
        ((108, 445, 386, 530),), "least 8th level before selecting this discovery.", physical_page=22),
    "ref/discovery/axiomatic-bombs": CLASS_OPTIONS.SingleOptionRegion(
        "champions-of-balance", 20, "Axiomatic Bombs*", "Axiomatic Bombs*:",
        ((108, 445, 548, 783),), "this discovery.", physical_page=22),
}


# Local scan corrections and exact book citations represented by canonical links.
BALANCE_OPTION_TEXT_FIXES = {
    "ref/arcanedisc/beyond-morality": (("ma9ic circle a9ainst evil", "magic circle against evil"),
                                      ("unholy bli9ht", "unholy blight")),
    "ref/arcanedisc/defensive-feedback": (("some ofit", "some of it"),),
    "ref/discovery/collective-memory": ((" (Pathfinder RPG Ultimate Ma,gic is)", ""), ("halfhis", "half his")),
    "ref/discovery/intuitive-understanding": ((" (Ultimate Ma,gic is)", ""), ("au,gury", "augury")),
    "ref/ragepower/impelling-disarm": ((" (Pathfinder RPG Core Rulebook 141)", ""),),
}


def balance_bomb_rule(source):
    runs = CLASS_OPTIONS.region_runs(source, 22, (108, 445, 296, 332))
    text = CLASS_OPTIONS.clean_full_printed_head("".join(part for part, _, _ in runs))
    pattern = (r"Discoveries marked with an asterisk \(\*\) do not stack\. "
               r"Only one such discovery can be applied to an individual bomb\.")
    matches = re.findall(pattern, text)
    if len(matches) != 1:
        raise ValueError("Champions of Balance p. 20: could not verify the marked-bomb rule")
    return matches[0].replace("(*)", r"(\*)")


def apg_totem_restriction(source):
    page = CLASS_OPTIONS.unique_pdf_folio(source, 74, APG_GREATER_SPIRIT_TOTEM)
    runs = CLASS_OPTIONS.region_runs(source, page, (108, 445, 456, 546))
    text = CLASS_OPTIONS.clean_full_printed_head("".join(part for part, _, _ in runs))
    start = "Totem rage powers grant powers in a theme."
    _, marker, tail = text.partition(start)
    expected_tail = (
        " A barbarian cannot select from more than one group of totem rage powers."
        " For example, a barbarian that selects a beast totem rage power cannot later chose"
        " to gain any of the spirit totem rage powers."
    )
    if not marker or tail != expected_tail:
        raise ValueError("Advanced Player's Guide p. 74: the printed totem introduction changed")
    return marker + tail



def apg_double_asterisk_rogue_rule(source):
    page = CLASS_OPTIONS.unique_pdf_folio(source, 130, APG_DISTRACTING_ATTACK)
    runs = CLASS_OPTIONS.region_runs(source, page, (108, 445, 528, 600))
    text = CLASS_OPTIONS.clean_full_printed_head("".join(part for part, _, _ in runs))
    _, start, tail = text.partition("Note that rogue talents marked with a double asterisk (**) ")
    expected_tail = (
        "in this list add effects to a rogue's sneak attack. Only one of these talents can be applied "
        "to an individual attack, and the decision must be made before the attack roll is made."
    )
    if not start or tail != expected_tail:
        raise ValueError("Advanced Player's Guide p. 130: the printed double-asterisk rule changed")
    return (start + tail).replace("(**)", r"(\*\*)")


def extract_print(corpus: Path, book: str, books_dir: Path, cache_dir: Path, requested: list[str] | None = None) -> tuple[dict[tuple[str, str], tuple[str, str]], object, object]:
    """Return (entry, anchor) -> print text and head using the book's matching extraction path."""
    options = CLASS_OPTIONS
    fp = options.fp
    fp.configure_book(book)
    title = fp.publication_title(corpus, book)
    pdf = options.class_option_pdf(books_dir, title)
    if not pdf:
        raise SystemExit(f"no copy of {title!r} under {books_dir}")
    source = fp.load_book(fp.book_xml(pdf, cache_dir))
    ledger_path = options.tsv_file(corpus, book)
    with ledger_path.open(encoding="utf-8", newline="") as f:
        ledger = list(csv.DictReader(f, delimiter="\t"))
    written = select_written([row for row in ledger if row["status"] == "written" and row["shape"] == "single"], requested)
    entries = {entry.id: entry for entry in options.load_class_options(corpus, book)}
    class_option_names = options.reader_names_for_book(corpus, book)
    if book == "pathfinder-unchained":
        # The shared splitter cannot isolate this book's run-in heads in raw page
        # text. Its print-derived proposals are hash-bound to the compared spans.
        features = options.read_props(options.proposals_file(corpus, book))
        proposals = {}
        for eid in {r["entry"] for r in written}:
            proposals.update(options.unique_proposals(eid, [r for r in ledger if r["entry"] == eid], features.get(eid, [])))
        options.SENTENCE_AUDIT_SOURCE = source
        texts = {}
        for row in written:
            text = hash_bound_print(row, proposals)
            if text is None:
                continue
            if "opens with print's sentence about the mark" in row["note"]:
                intro = options.marked_head_intro(book, row["entry"])
                if intro and not text.startswith(intro):
                    text = intro + "\n\n" + text
            entry = entries.get(row["entry"])
            page_match = re.match(r"\d+", row["page"])
            if entry and entry.id.split("/")[1] == "unchevolution" and page_match:
                group = options.group_map(source).of(entry.title, int(page_match.group()))
                if group:
                    text = group[0] + "\n\n" + text
            texts[(row["entry"], row["anchor"])] = (text, row["feature"])
        return texts, entries, options
    printed_names = printed_head_names(book, ledger, entries, "")
    options.install_split(printed_names)

    intro_specs = options.INTRO_MARK_SPECS.get(book, {})
    for family, (marker, prefer) in intro_specs.items():
        intro = options.IntroMarkMap(source, marker, prefer)
        options.INTRO_MARK_TEXT[(book, family)] = (intro.text, intro.page)
    if book == "champions-of-purity":
        options.read_purity_bomb_mark(source)
    if book == "blood-of-the-moon":
        options.read_blood_moon_bomb_mark(source)

    texts: dict[tuple[str, str], tuple[str, str]] = {}
    for row in written:
        entry = entries.get(row["entry"])
        page_numbers = [int(n) for n in re.findall(r"\d+", row["page"])]
        if entry is None or not page_numbers:
            continue
        if book == "magical-marketplace":
            intro, head, body = options.marketplace_power(books_dir, entry)
            texts[(entry.id, row["anchor"])] = (options.prepend_intro(body, intro), head)
            continue
        if book == "blood-of-the-beast" and entry.id in options.GRACEFUL_ATHLETE_CLASS_OPTIONS:
            texts[(entry.id, row["anchor"])] = (options.graceful_athlete_special(source), "Graceful Athlete")
            continue
        if (book, entry.id) == ("elemental-masters-handbook", "ref/oraclecurse/elemental-imbalance"):
            # Elemental Imbalance’s heading wraps across two lines in the right column, so
            # the generic title splitter cannot bind that page region to this permanent entry.
            texts[(entry.id, row["anchor"])] = (PRINT_REGION_TEXT[(book, entry.id)], "Elemental Imbalance")
            continue
        page, last_page = page_numbers[0], page_numbers[-1]
        audit_region = APG_WRITTEN_OPTION_REGIONS.get(entry.id) if book == "advanced-players-guide" else None
        if book == "champions-of-balance":
            audit_region = BALANCE_WRITTEN_OPTION_REGIONS.get(entry.id)
        if audit_region or options.has_single_option_region(book, entry.id):
            # Render links from the entry so the same linked book references are omitted as on write.
            links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", entry.body)
            if book == "champions-of-balance" and audit_region:
                links = []  # The audit compares labels after the scoped OCR and citation fixes.
            printed, head = options.single_option_region_print(source, entry.id, page, links, region=audit_region)
            if audit_region and entry.id == APG_GREATER_SPIRIT_TOTEM:
                printed = options.prepend_intro(printed, apg_totem_restriction(source))
            elif audit_region and entry.id == APG_DISTRACTING_ATTACK:
                # The PDF text layer splits this printed ligature.
                printed = printed.replace("subtle f lourishes", "subtle flourishes")
                printed = options.prepend_intro(printed, apg_double_asterisk_rogue_rule(source))
            elif audit_region and book == "champions-of-balance":
                for old, new in BALANCE_OPTION_TEXT_FIXES.get(entry.id, ()):
                    printed = printed.replace(old, new)
                if entry.id in options.BALANCE_MARKED_BOMBS:
                    printed = options.prepend_intro(printed, balance_bomb_rule(source))
            texts[(entry.id, row["anchor"])] = printed, head
            continue
        if book == "plane-hoppers-handbook" and entry.id in options.PLANE_HOPPER_EXPLOITS:
            texts[(entry.id, row["anchor"])] = options.plane_hopper_printed_single(source, entry.id, last_page)
            continue
        if entry.id in options.PRINTED_CLASS_OPTION_TABLES and book == options.PRINTED_CLASS_OPTION_TABLES[entry.id][0]:
            texts[(entry.id, row["anchor"])] = options.printed_class_option_table(source, entry.id, entry.body, page)
            continue
        if book == "ultimate-combat" and entry.id == options.BLACK_MARKET_CONNECTIONS:
            texts[(entry.id, row["anchor"])] = options.black_market_print(source, entry.body, page)
            continue
        if book == "champions-of-purity" and entry.id in options.PURITY_OPTIONS:
            texts[(entry.id, row["anchor"])] = options.purity_printed_single(source, entry.id, page)
            continue
        if book == "ranged-tactics-toolbox" and entry.id in options.RANGED_SINGLE_OPTIONS:
            texts[(entry.id, row["anchor"])] = options.ranged_printed_single(source, entry.id, page)
            continue
        if book == "blood-of-the-moon" and entry.id in options.BLOOD_MOON_OPTIONS:
            texts[(entry.id, row["anchor"])] = options.blood_moon_printed_single(source, entry.id, page)
            continue
        if book == "blood-of-the-elements" and entry.id.startswith("ref/ragepower/"):
            texts[(entry.id, row["anchor"])] = options.elemental_totem_print(source, entry)
            continue
        if (book, entry.id) == ("advanced-class-origins", "ref/exploit/eldritch-aid"):
            texts[(entry.id, row["anchor"])] = (eldritch_aid_print(source), entry.title)
            continue
        blocks = fp.read_blocks(source, max(1, page + fp.PAGE_OFFSET[0] - 1),
                                min(last_page + 2 + fp.PAGE_OFFSET[0], max(source.pages)), class_option_names)
        if book == "demon-hunters-handbook" and entry.id.startswith("ref/ragepower/"):
            blocks = options.demon_hunter_rage_blocks(blocks)
        blocks = options.curse_blocks(source, book, entry, blocks)
        sidebar_intro = ""
        if options.has_option_sidebar(book, entry.id):
            sidebar_intro, blocks = options.discovery_sidebar(book, entry, source, books_dir)
        if book == "inner-sea-world-guide" and entry.id.startswith("ref/hkdiscipline/"):
            blocks = options.world_guide_discipline_blocks(blocks, entry.title, books_dir, source)
        if book == "inner-sea-combat" and entry.id.startswith("ref/talent/"):
            stunt_intro, blocks = options.inner_sea_stunt(blocks, entry.title)
        if book == "cohorts-and-companions":
            blocks = options.cohorts_blocks(source, entry.title, blocks)
        if book == "legacy-of-the-first-world" and entry.id in options.LEGACY_FIRST_WORLD_CURSES:
            blocks = options.legacy_first_world_curse_blocks(source, entry.id)
        if book == "villain-codex":
            blocks = options.villain_codex_single_blocks(blocks, entry.title)
        if book == "people-of-the-wastes" and entry.id == "ref/vigtalent/aquatic-action":
            blocks = options.people_of_the_wastes_aquatic_action_blocks(blocks)
        section = [fp.Para("title", [(entry.title, True, False)], page, 0, 20)] + blocks
        _, printed = fp.split_print(section, printed_head_names(book, ledger, entries, entry.id))
        wanted = fp.import_name(entry.id, row["feature"])
        wanted = options.print_match_title(book, entry.id, wanted)
        wanted_key = fp.namekey(fp.ABILITY_TAG.sub("", wanted))
        matches = [feature for feature in printed
                   if fp.namekey(fp.ABILITY_TAG.sub("", fp.head_text(feature.head))) == wanted_key]
        if len(matches) != 1:
            continue
        feature = matches[0]
        links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", entry.body)
        vocab = source.vocab | {w.lower() for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", entry.body)}
        text, _, _ = fp.print_md(feature, links, vocab, entry.id)
        if (book, entry.id) == ("dirty-tactics-toolbox", "ref/slayertalent/catfolk-rogue-talent"):
            # The region includes the parenthetical source citation after “catfolk rogue talents”.
            text = options.curse_region(source, 24, 1, 348, 438)
        if (book, entry.id) == ("monster-codex", "ref/discovery/void-bomb"):
            text = text.replace("Ifit", "If it")
        if (book, entry.id) == ("monster-codex", "ref/oraclecurse/infested"):
            text = text.replace("ofinsect", "of insect")
        if book == "chronicle-of-legends":
            text = options.chronicle_group_boundary(entry.id, text)
        if book == "path-of-the-hellknight" and entry.id.startswith("ref/hkdiscipline/"):
            text = options.hellknight_eligibility(source) + "\n\n" + text
        if book == "the-harrow-handbook" and entry.id == "ref/hex/soothsayer":
            later = "heroes-of-the-high-court"
            pdf = fp.find_pdf(books_dir, fp.publication_title(corpus, later))
            if not pdf:
                raise SystemExit("missing Heroes of the High Court")
            fp.configure_book(later)
            try:
                later_source = fp.load_book(fp.book_xml(pdf, cache_dir))
                page_number, = (number for number, folio in later_source.printed.items() if folio == 9)
                page_text = plain(window_text(fp.read_blocks(later_source, page_number, page_number)))
                for target in ("distraction", "protective luck"):
                    inherited = re.findall(r"hexes that affect the [^.]+? also affect " + target + r"\.", page_text)
                    if len(inherited) != 1:
                        raise SystemExit(f"Heroes of the High Court p. 9: no unique inheritance sentence for {target}")
                    text += " " + inherited[0]
            finally:
                fp.configure_book(book)
        if book == "distant-realms":
            intro = options.distant_realms_talent_intro(source, entry.id, feature.marked)
            if intro:
                text = intro + "\n\n" + text
        text = options.prepend_intro(printed_region_text(book, entry.id, text), sidebar_intro)
        if book == "inner-sea-combat" and entry.id.startswith("ref/talent/"):
            text = options.prepend_intro(text, stunt_intro)
        if (book, entry.id.split("/")[1]) in options.COURT_EVIL_INTROS:
            text = options.prepend_intro(text, options.court_evil_intro(book, entry.id, blocks))
        text = options.prepend_intro(text, options.rage_power_intro(book, entry.id, blocks))
        if book in {"heroes-from-the-fringe", "monster-hunters-handbook", "heroes-of-the-wild", "heroes-of-the-streets", "qadira-jewel-of-the-east"}:
            text = options.prepend_intro(text, options.single_option_intro(book, entry.id, page, blocks, feature.marked))
        if book == "adventurers-guide":
            text = options.prepend_intro(text, options.adventurers_guide_intro(entry.id, page, blocks))
        if book == "blood-of-the-coven" and entry.id.startswith("ref/patron/"):
            text = options.coven_patron_eligibility(source) + "\n\n" + text
        if book == "advanced-race-guide":
            for intro_page, (_column, discovery_entries) in options.ADVANCED_RACE_GUIDE_DISCOVERY_PAGES.items():
                if entry.id in discovery_entries and page == intro_page:
                    intro, _ = options.advanced_race_guide_discovery_intro(source, intro_page)
                    text = intro + "\n\n" + text
                    break
        linked_citation = LINKED_CITATION_DROPS.get((book, entry.id))
        if linked_citation and linked_citation in text:
            text = text.replace(linked_citation, "", 1)
        print_head = fp.head_text(feature.head)
        if book == "ultimate-wilderness":
            text, split_tag = options.strip_ultimate_wilderness_head_fragment(entry.id, text)
            if split_tag:
                print_head = f"{entry.title}† ({split_tag})"
        family = entry.id.split("/")[1]
        if family in options.HEADING_FAMILIES or options.has_printed_group_line(book, entry.id):
            group = (options.legacy_first_world_unchevolution_group(source, entry.id)
                     if book == "legacy-of-the-first-world" and entry.id in options.LEGACY_FIRST_WORLD_UNCHEVOLUTIONS
                     else options.advanced_race_guide_evolution_group(source)
                     if book == "advanced-race-guide" and entry.id in options.ADVANCED_RACE_GUIDE_EVOLUTIONS
                     else options.group_map(source).of(entry.title, page))
            if group:
                text = group[0] + "\n\n" + text
        if book == "cohorts-and-companions":
            text = options.prepend_intro(text, options.cohorts_eligibility(source, entry.id))
        if row["note"] and "opens with print's sentence about the mark" in row["note"]:
            intro = options.marked_head_intro(book, entry.id)
            if intro and not text.startswith(intro):
                text = intro + "\n\n" + text
        text = options.prepend_intro(text, options.curse_intro(source, book, entry.id))
        texts[(entry.id, row["anchor"])] = (text, print_head)
    return texts, entries, options



SPLIT = re.compile(r"(?<=[.!?])\s+(?=\S)|\n\n+")


def cased(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\\([*])", r"\1", text)
    return " ".join(text.replace("**", "").replace("_", "").split())


def entry_text(body: str) -> str:
    """An entry body as one text: the heading of a power or section is a sentence of its own, without its key."""
    return re.sub(r"\s*\{#[^}]+\}", "", re.sub(r"(?m)^#{1,6}\s+", "", body))


def window_text(blocks: list) -> str:
    """The paragraphs of a printed window as one stream: a column that the text layer sets line by line (Divine Anthology) breaks sentences between
    blocks. A title stands in its own paragraph (a spell list with no full stop must not run into the title below it)."""
    out = ""
    for block in blocks:
        if block.kind == "title":
            out += "\n\n" + block.plain() + "\n\n"
        else:
            out += " " + block.plain()
    return out


def split_stream(text: str) -> list[str]:
    return [x for x in (plain(part) for part in SPLIT.split(cased(text))) if x]


def squashed(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFKD", text).translate(LIGATURES).casefold())


def multi_match(left: str, right: str) -> bool:
    """The strict rule of the single-power audit (one printed misprint at most), or the same letters and digits with other blanks and marks: the text
    layer breaks a word at a ligature ("def lection") and keeps a hyphen at a line end."""
    return sentences_match(left, right) or squashed(left) == squashed(right)


def select_written(rows: list[dict], requested: list[str] | None) -> list[dict]:
    if not requested:
        return rows
    missing = set(requested) - {row["entry"] for row in rows}
    if missing:
        raise SystemExit("entries outside this book's written audit scope: " + ", ".join(sorted(missing)))
    return [row for row in rows if row["entry"] in requested]


ELEMENTAL_SCHOOL_WINDOWS = {
    ("elemental-masters-handbook", "ref/arcaneschool/aether"): (
        "Aether", 20, (108, 445, 198, 198),
        ((20, (108, 445, 222, 402)), (20, (468, 800, 150, 1086)), (21, (108, 445, 96, 151))),
        (21, (108, 445, 180, 180), "Focused Arcane Schools"), "etherealness, telekinetic storm.",
    ),
    ("dragon-empires-primer", "ref/arcaneschool/void"): (
        "Void", 29, (108, 445, 125, 131),
        ((29, (108, 445, 150, 1050)), (29, (468, 800, 132, 510))),
        (29, (468, 800, 539, 545), "New Spell"), "foresight, mage's disjunction, time stop.",
    ),
}


def elemental_school_window(source, book, entry):
    """Read the complete school and its ordered spell list from verified print regions."""
    name, page, heading, regions, (next_page, next_box, next_title), end = ELEMENTAL_SCHOOL_WINDOWS[book, entry.id]
    if source is None:
        raise ValueError(f"{entry.id}: missing the source PDF")
    last = regions[-1][0]
    expected_folios = [page] if last == page else [page, last]
    if [int(folio) for folio in re.findall(r"\d+", entry.page)] != expected_folios:
        raise ValueError(f"{entry.id}: the entry does not cite the verified school folios {expected_folios}")

    def text(folio, box):
        physical = CLASS_OPTIONS.unique_pdf_folio(source, folio, entry.id)
        runs = CLASS_OPTIONS.region_runs(source, physical, box)
        return CLASS_OPTIONS.clean_full_printed_head("".join(part for part, _, _ in runs))

    def title_text(folio, box):
        # Small caps in decorative titles have different top coordinates on the same line.
        physical = CLASS_OPTIONS.unique_pdf_folio(source, folio, entry.id)
        x0, x1, y0, y1 = box
        runs = sorted((left, raw) for top, left, _, raw, _ in source.pages[physical]
                      if x0 <= left <= x1 and y0 <= top <= y1)
        return "".join(part for _, raw in runs for part, _, _ in CLASS_OPTIONS.fp.runs_of(raw))

    title = f"{name} Elemental School"
    if squashed(title_text(page, heading)) != squashed(title) or squashed(title_text(next_page, next_box)) != squashed(next_title):
        raise ValueError(f"{entry.id}: its printed school or following heading changed")
    printed = " ".join(text(folio, box) for folio, box in regions)
    if not squashed(printed).endswith(squashed(end)):
        raise ValueError(f"{entry.id}: the final printed spells changed")
    printed, separator, spells = printed.partition(f"{name} Elementalist Wizard Spells:")
    written, count = re.subn(rf"(?m)^### {name} (?:Elementalist Wizard Spells|Spell List|Spells)\s*$", "", entry.body)
    if not separator or count != 1:
        raise ValueError(f"{entry.id}: its ordered school spell list has no unique heading")
    head = CLASS_OPTIONS.fp.Para("title", [(title, True, False)], page, 0)
    return head, [CLASS_OPTIONS.fp.Para("para", [(printed + spells, False, False)], page, 0)], written


WILDERNESS_BLESSING_WINDOWS = {
    "ref/blessing/earthquake": ("Earthquake", (108, 445, 614, 614),
                               ((108, 445, 636, 816),), "immune to this ability for 24 hours."),
    "ref/blessing/flood": ("Flood", (108, 445, 848, 848),
                          ((108, 445, 870, 1086), (466, 800, 96, 114)), "instead of your Strength modifier."),
    "ref/blessing/tornado": ("Tornado", (466, 800, 146, 146),
                            ((466, 800, 168, 330),), "to move adjacent to you."),
    "ref/blessing/wildfire": ("Wildfire", (466, 800, 362, 362),
                             ((466, 800, 384, 564),), "2d6 points of fire damage."),
}


def wilderness_option_window(source, entry_id):
    if source is None:
        raise ValueError(f"{entry_id}: missing Ultimate Wilderness PDF")
    erosion = entry_id == "ref/druiddomain/erosion"
    folio = 46 if erosion else 97
    physical = CLASS_OPTIONS.unique_pdf_folio(source, folio, entry_id)

    def text(bounds):
        runs = CLASS_OPTIONS.region_runs(source, physical, bounds)
        return CLASS_OPTIONS.clean_full_printed_head("".join(part for part, _, _ in runs))

    if erosion:
        title = "Erosion Domain"
        heading = (466, 800, 164, 164)
        intro = text((466, 800, 114, 132))
        tail = text((466, 800, 186, 690))
        if (intro != "The following domains are available to druids with suitable archetypes or divine patrons."
                or not tail.endswith("9th—implosion.") or text((466, 800, 722, 722)) != "Vermin Domain"):
            raise ValueError(f"{entry_id}: its verified eligibility or spell-list boundary changed")
        passages = [intro, title, tail]
    else:
        name, heading, regions, end = WILDERNESS_BLESSING_WINDOWS[entry_id]
        title = f"{name} Blessing"
        intro = text((108, 445, 546, 582))
        tail = " ".join(text(box) for box in regions)
        if (text((108, 445, 506, 524)) != "DISASTER BLESSINGS (WARPRIEST BLESSINGS)"
                or not intro.endswith("offer these disaster blessings as options for their warpriests.")
                or not tail.endswith(end)):
            raise ValueError(f"{entry_id}: its shared introduction or power boundary changed")
        passages = [intro, tail]
    if text(heading) != title:
        raise ValueError(f"{entry_id}: its printed title boundary changed")
    head = CLASS_OPTIONS.fp.Para("title", [(title, True, False)], folio, 0)
    return head, [CLASS_OPTIONS.fp.Para("para", [(passage, False, False)], folio, 0) for passage in passages]


def multi_audit(args) -> int:
    """The two-way sentence audit of the written multi-power entries (ruling 66): the sentences of the printed window of the entry (the title of the
    entry to the next title) and of each variant section that another book prints, read from the pages again, against the sentences of the entry."""
    options = CLASS_OPTIONS
    fp = options.fp
    corpus, book = args.corpus.resolve(), args.book
    options.VARIANTS_ON = True
    fp.configure_book(book)
    class_option_names = options.reader_names_for_book(corpus, book)
    rows = list(csv.DictReader((corpus / "scripts/class-options" / f"540-{book}.tsv").open(encoding="utf-8"), delimiter="\t"))
    entries = {e.id: e for e in options.load_class_options(corpus, book)}
    options.STOP_TITLES.clear()
    options.STOP_TITLES.update(fp.squash(re.sub(r"\s*\((?:[A-Z]{2,4}|HotW)\)\s*$", "", x.title)) for x in options.load_class_options(corpus))
    if book == "core-rulebook":
        options.STOP_TITLES.update(fp.squash(x) for x in ("Barbarian", "Bard", "Cleric", "Druid", "Fighter", "Monk", "Paladin", "Ranger", "Rogue", "Sorcerer", "Wizard", "Familiars", "Class Skills", "Class Features"))
    cache: dict[str, object] = {}

    def load_pub(pub: str):
        if pub not in cache:
            fp.configure_book(pub)
            pdf = fp.find_pdf(args.books, fp.publication_title(corpus, pub))
            cache[pub] = fp.load_book(fp.book_xml(pdf, args.cache)) if pdf else None
            fp.configure_book(book)
        return cache[pub]

    def read(pub: str, page: int, last: int):
        source = load_pub(pub)
        fp.configure_book(pub)
        try:
            blocks = fp.read_blocks(source, max(1, page + fp.PAGE_OFFSET[0] - 1), min(last + fp.PAGE_OFFSET[0], max(source.pages)),
                                    class_option_names if pub == book else None)
            if pub == "core-rulebook":
                blocks = options.core_rulebook_table_heads(blocks)
            if pub in options.TABLE_ENDS:
                blocks = options.core_rulebook_class_tables(blocks, pub)
            return blocks
        finally:
            fp.configure_book(book)

    candidates = [r for r in rows if r["status"] == "written"
                  and (r["shape"] in ("multi", "variant")
                       or book == "ultimate-combat" and r["entry"] in options.ULTIMATE_COMBAT_INQUISITIONS)]
    written = sorted({r["entry"] for r in select_written(candidates, args.entry)})
    print_found = print_total = entry_found = entry_total = page_ok = domain_spells = 0
    exceptions = []
    for eid in written:
        entry = entries.get(eid)
        mine = [r for r in rows if r["entry"] == eid]
        page = int(re.match(r"\d+", entry.page).group())
        body_for_audit = entry.body
        if book == "advanced-class-guide" and eid == options.ALCHEMIST_DISCOVERY:
            sources = [(s["publication"], s["page"]) for s in entry.data["sources"]]
            if sources != [("advanced-class-guide", "32"), ("arcane-anthology", "23")]:
                exceptions.append(f"{eid}: expected both verified printed source folios in order")
                continue
            try:
                _, primary, secondary = options.alchemist_discovery_sections(load_pub(book), load_pub("arcane-anthology"))
            except ValueError as error:
                exceptions.append(f"{eid}: {error}")
                continue
            heading = "## Alchemist Discovery (Ex) {#alchemist-discovery}"
            section = "### Anointings"
            if not entry.body.lstrip().startswith(heading + "\n\n") or entry.body.count("\n" + section + "\n") != 1:
                exceptions.append(f"{eid}: the primary ability and Anointings must keep their heading keys")
                continue
            body_for_audit = entry.body.lstrip().removeprefix(heading + "\n\n").replace("\n" + section + "\n", "\n")
            head, window = None, [fp.Para("para", [(text, False, False)], folio, 0)
                                  for text, folio in ((primary, 32), (secondary, 23))]
        elif book == "champions-of-purity" and eid in options.PURITY_INQUISITIONS:
            try:
                head, *window = options.purity_inquisition_section(load_pub(book), eid)
            except ValueError as error:
                exceptions.append(f"{eid}: {error}")
                continue
        elif book == "ultimate-wilderness" and (eid in WILDERNESS_BLESSING_WINDOWS or eid == "ref/druiddomain/erosion"):
            try:
                head, window = wilderness_option_window(load_pub(book), eid)
            except ValueError as error:
                exceptions.append(f"{eid}: {error}")
                continue
        elif (book, eid) in ELEMENTAL_SCHOOL_WINDOWS:
            try:
                head, window, body_for_audit = elemental_school_window(load_pub(book), book, entry)
            except ValueError as error:
                exceptions.append(f"{eid}: {error}")
                continue
        elif options.bounded_named_option(book, eid):
            try:
                head, *window = options.bounded_option_section(load_pub(book), eid, book)
            except ValueError as error:
                exceptions.append(f"{eid}: {error}")
                continue
        elif book == "ultimate-combat" and eid in options.ULTIMATE_COMBAT_INQUISITIONS:
            try:
                head, *window = options.ultimate_combat_inquisition_section(load_pub(book), eid)
            except ValueError as error:
                exceptions.append(f"{eid}: {error}")
                continue
        else:
            blocks = read(book, page, page + 3)
            anchored = options.anchor_section(blocks, entry.title, set(), options.group_kind(entry))
            if anchored is None:
                exceptions.append(f"{eid}: its printed title is not on p. {page}")
                continue
            window = anchored[0]
            head = blocks[blocks.index(window[0]) - 1] if window and window[0] in blocks else None
        body_text = entry_text(body_for_audit)
        if book == "blood-of-shadows" and eid == "ref/blrgbloodline/shadow":
            opening, _, remainder = entry.body.lstrip().partition("\n\n")
            if opening != "## Shadow Bloodline":
                exceptions.append(f"{eid}: the original Shadow Bloodline heading changed")
                continue
            body_text = entry_text(remainder)
        if book == "ultimate-magic" and eid.startswith("ref/druiddomain/"):
            listed = options.domain_spell_list(entry.body)
            expected = options.linked_ultimate_magic_domain_spells(
                eid, entry.body, window[-1].plain(), options.spell_targets_by_title(corpus))
            if listed is None or expected is None or listed[1] != [line[3:] for line in expected.splitlines()]:
                exceptions.append(f"{eid}: ordered domain spell names, qualifiers or links differ from print")
                continue
            domain_spells += len(listed[1])
            body_text = entry_text(listed[0])
            window = [head, *window[:-1]]
        printed_text = options.apply_fixes(window_text(window), options.errata_fixes(corpus, eid))
        if head is not None and head.kind == "title" and head.page != page:
            exceptions.append(f"PAGE {eid}: the entry cites p. {page}, its title is printed on p. {head.page}")
        else:
            page_ok += 1
        for r in mine:
            if r["shape"] != "variant":
                continue
            vp = int(re.match(r"\d+", r["page"]).group())
            vblocks = read(r["book"], vp, vp + 3)
            titles = [i for i, b in enumerate(vblocks) if b.kind == "title"]
            found = None
            for n, i in enumerate(titles):
                t = fp.squash(re.sub(r"\s*\(.*$", "", vblocks[i].plain()))
                if t and t in (fp.squash(re.sub(r"\s*\(.*$", "", r["feature"])),):
                    j = titles[n + 1] if n + 1 < len(titles) else len(vblocks)
                    found = vblocks[i:j]
                    break
            if found is None:
                exceptions.append(f"{eid}#{r['anchor']}: the printed title {r['feature']!r} is not on {r['book']} p. {vp}")
                continue
            printed_text += " " + window_text(found)
        printed, have = split_stream(printed_text), split_stream(body_text)
        printed_stream, have_stream = squashed(printed_text), squashed(body_text)
        for sentence in printed:
            print_total += 1
            if squashed(sentence) in have_stream or any(multi_match(sentence, c) for c in have):
                print_found += 1
            else:
                exceptions.append(f"PRINT -> ENTRY {eid}: not found: {sentence}")
        for sentence in have:
            entry_total += 1
            if squashed(sentence) in printed_stream or any(multi_match(sentence, c) for c in printed):
                entry_found += 1
            else:
                exceptions.append(f"ENTRY -> PRINT {eid}: extra: {sentence}")
    print(f"Print -> entry: {print_found} of {print_total} sentences found in {len(written)} written multi-power entries")
    print(f"Entry -> print: {entry_found} of {entry_total} sentences found in printed page text")
    print(f"Page rows: {page_ok} of {len(written)} written multi-power entries cite the printed page of their title")
    if domain_spells:
        print(f"Domain spell rows: {domain_spells} match print in order and link to the canonical spells")
    for exc in exceptions:
        print(f"EXCEPTION: {exc}")
    return 1 if exceptions else 0


def self_test() -> int:
    checks = 0

    def eq(actual, expected, label):
        nonlocal checks
        checks += 1
        if actual != expected:
            print(f"FAIL: {label}: {actual!r} != {expected!r}")
            return False
        return True

    school_source = CLASS_OPTIONS.fp.Book({"1": 12}, {
        22: [(198, 108, 1, "AETHER ELEMENTAL SCHOOL", 200),
             (222, 108, 1, "The wizard gains a power.", 200),
             (942, 552, 1, "Aether Elementalist Wizard Spells: 9th—", 200)],
        23: [(96, 108, 1, "etherealness, telekinetic storm.", 200),
             (180, 108, 1, "FOCUSED ARCANE SCHOOLS", 200),
             (204, 108, 1, "A separate section starts here.", 200)],
    }, {22: 20, 23: 21}, set())
    school_entry = argparse.Namespace(id="ref/arcaneschool/aether", page="20-21",
                                      body="The wizard gains a power.\n\n### Aether Spell List\n\n- 9th—etherealness, telekinetic storm")
    _, school_window, _ = elemental_school_window(school_source, "elemental-masters-handbook", school_entry)
    if not eq(squashed(window_text(school_window)),
              squashed("The wizard gains a power. 9th—etherealness, telekinetic storm."),
              "elemental school includes the last spell row and stops before the next section"):
        return 1

    flood_source = CLASS_OPTIONS.fp.Book({"1": 12}, {98: [
        (506, 108, 1, "DISASTER BLESSINGS", 200),
        (524, 108, 1, "(WARPRIEST BLESSINGS)", 200),
        (546, 108, 1, "Deities may offer these disaster blessings as options for their warpriests.", 200),
        (848, 108, 1, "Flood Blessing", 200),
        (1086, 108, 1, "Use your Wisdom modifier", 200),
        (114, 466, 1, "instead of your Strength modifier.", 200),
        (146, 466, 1, "Tornado Blessing", 200),
    ]}, {98: 97}, set())
    _, flood_window = wilderness_option_window(flood_source, "ref/blessing/flood")
    if not eq(window_text(flood_window).strip(),
              "Deities may offer these disaster blessings as options for their warpriests. "
              "Use your Wisdom modifier instead of your Strength modifier.",
              "Flood includes the shared intro and right-column continuation before Tornado"):
        return 1

    totem = CLASS_OPTIONS.fp.Book({"1": 12}, {75: [
        (456, 108, 1, "taken by any barbarian that meets the prerequisites. Totem", 332),
        (474, 108, 1, "rage powers grant powers in a theme. A barbarian cannot", 332),
        (492, 108, 1, "select from more than one group of totem rage powers.", 332),
        (510, 108, 1, "For example, a barbarian that selects a beast totem rage", 332),
        (528, 108, 1, "power cannot later chose to gain any of the spirit totem", 332),
        (546, 108, 1, "rage powers.", 71),
    ]}, {75: 74}, set())
    if not eq(apg_totem_restriction(totem),
              "Totem rage powers grant powers in a theme. "
              "A barbarian cannot select from more than one group of totem rage powers. "
              "For example, a barbarian that selects a beast totem rage power cannot later chose "
              "to gain any of the spirit totem rage powers.",
              "Greater Spirit Totem includes only the three marked totem introduction sentences"):
        return 1

    good = [
        ("A linked [rule](ref/rule) applies.", ["a linked rule applies."]),
        ("A first sentence. A second sentence!", ["a first sentence.", "a second sentence!"]),
        ("The ﬁrst-level effect deals +2 damage.", "The first-level effect deals +2 damage."),
    ]
    for source, expected in good:
        if isinstance(expected, list):
            if not eq(sentences(source), expected, "sentence split"):
                return 1
        else:
            if not eq(sentences_match(source, expected), True, "ligature equivalence"):
                return 1
    for left, right, label, expected in [
        ("The effect deals +2 damage.", "The effect deals +3 damage.", "changed number", False),
        ("The effect does not apply.", "The effect does apply.", "dropped negation", False),
        ("His ability is useful.", "Her ability is useful.", "pronoun substitution", False),
        ("The familiar can attack.", "The familar can attack.", "one omitted letter", True),
        ("The familiar can attack.", "The familiarS can attack.", "one suffix letter", True),
        ("The creature can attack.", "The creature can attacked.", "two-letter suffix near miss", False),
        ("Neither creature can attack.", "The creature can attack.", "dropped neither", False),
    ]:
        if not eq(sentences_match(left, right), expected, label):
            return 1
    if not eq(LINKED_CITATION_DROPS[("spymasters-handbook", "ref/ninjatrick/breath-of-the-ancestors")],
              "; _Pathfinder RPG Bestiary 3_ 92–103", "ruling 26 drops only the linked Bestiary citation"):
        return 1

    class Entry:
        def __init__(self, title):
            self.title = title
            self.id = "x"

    if not eq(printed_head_names("core-rulebook", [{"entry": "ref/talent/free-in-body", "feature": "Free in Body"}], {"x": Entry("Greater Mask Misery")}, "x"),
              ["Free in Body", "Greater Mask Misery"], "printed heads include the title of an out-of-scope no-import option"):
        return 1
    if not eq("Breath of the Ancestor (Su)" in printed_head_names("spymasters-handbook",
              [{"entry": "ref/ninjatrick/breath-of-the-ancestors", "feature": "Breath of the Ancestors (Su)"}],
              {"ref/ninjatrick/breath-of-the-ancestors": Entry("Breath of the Ancestors")}, ""), True,
              "Spymaster's Handbook p. 22: the audit matches the singular printed head to its permanent plural entry"):
        return 1
    if not eq(printed_region_text("occult-adventures", "ref/phrenicamp/mimic-metamagic", "a deliberately wrong proposal"),
              PRINT_REGION_TEXT[("occult-adventures", "ref/phrenicamp/mimic-metamagic")],
              "the sentence audit uses its own Occult Adventures p. 63 print transcription"):
        return 1
    if not eq(printed_region_text("elemental-masters-handbook", "ref/invtalent/castling", "The rogue acts."),
              "The investigator acts.", "the four named Investigator talent slugs receive the printed class mapping"):
        return 1
    if not eq(printed_region_text("elemental-masters-handbook", "ref/invtalent/other-power", "The rogue acts."),
              "The rogue acts.", "the Investigator mapping does not apply to other talent slugs"):
        return 1
    if not eq(printed_region_text("elemental-masters-handbook", "ref/talent/castling", "The rogue acts."),
              "The rogue acts.", "the class mapping does not apply outside Investigator and Slayer families"):
        return 1
    if not eq("You wield an element’s might" in printed_region_text(
            "elemental-masters-handbook", "ref/oraclecurse/elemental-imbalance", "wrong extracted region"), True,
              "Elemental Masters p. 29 split-heading region is transcribed directly"):
        return 1
    if not eq("quicken" in words(printed_region_text("occult-adventures", "ref/phrenicamp/mimic-metamagic", "")), True,
              "the direct print transcription includes roman quicken, independent of the writer's override"):
        return 1
    if not eq(tags_match("", "Ex", ""), False, "imported tag absent from print" ):
        return 1
    if not eq(tags_match("Su", "Su", "Su"), True, "printed tag agrees across print, ledger, and entry"):
        return 1
    if not eq(starts_with_printed_intro("Intro.\n\nPower.", "Intro."), True, "entry opens with a claimed printed intro"):
        return 1
    if not eq(starts_with_printed_intro("Power.", "Intro."), False, "missing claimed printed intro is rejected"):
        return 1
    if not eq(CLASS_OPTIONS.leaked_head_fragment("†(Su): Power."), True, "a dagger and ability-tag head fragment is caught at body start"):
        return 1
    if not eq(CLASS_OPTIONS.leaked_head_fragment("Intro.\n\n(Ex): Power.", "Intro."), True, "a tag fragment after the intro is caught"):
        return 1
    if not eq(CLASS_OPTIONS.leaked_head_fragment("Intro.\n\nA complete sentence.", "Intro."), False, "ordinary prose after the intro is accepted"):
        return 1
    if not eq(starts_with_printed_intro("1-Point Evolutions: The following evolutions cost 1 point from the eidolon's evolution pool.\n\nPower.",
                                      "1-Point Evolutions: The following evolutions cost 1 point from the eidolon's evolution pool."),
              True, "evolution opens with its printed group sentence"):
        return 1
    if not eq(starts_with_printed_intro("Power.", "1-Point Evolutions: The following evolutions cost 1 point from the eidolon's evolution pool."),
              False, "evolution missing its printed group sentence is rejected"):
        return 1
    bound_row = {"entry": "ref/test/option", "anchor": "option", "print_sha256": hashlib.sha256(b"Printed text.").hexdigest()}
    if not eq(hash_bound_print(bound_row, {("ref/test/option", "option"): "Printed text."}), "Printed text.",
              "print-derived text is accepted when its ledger hash matches"):
        return 1
    if not eq(hash_bound_print(bound_row, {("ref/test/option", "option"): "Altered text."}), None,
              "edited proposal text is rejected when its ledger hash differs"):
        return 1
    if not eq(is_covered("an entry-only sentence.", "a printed sentence."), (False, False), "entry-only sentence is absent from print"):
        return 1
    if not eq(is_covered("The text has an extra word.", "The text has a word.", ("extra word", "word")),
              (True, True), "a recorded erratum explains a certain print correction"):
        return 1
    if not eq(multi_match("You receive a +1 def lection bonus.", "You receive a +1 deflection bonus."), True, "a word broken at a ligature is the word"):
        return 1
    if not eq(multi_match("You receive a +1 deflection bonus.", "You receive a +2 deflection bonus."), False, "a changed number is a difference"):
        return 1
    if not eq(split_stream("Lightning Arc (Sp): As a standard action, you can. You can twice."), ["lightning arc (sp): as a standard action, you can.", "you can twice."], "a printed stream reads as its sentences"):
        return 1
    if not eq(entry_text("## Lightning Arc (Sp) {#lightning-arc}\n\nAs a standard action."), "Lightning Arc (Sp)\n\nAs a standard action.", "a heading of the entry is text, its key is not"):
        return 1
    if not eq(squashed("def lection, 3rd\u2014 f ly") , squashed("deflection 3rd\u2014fly"), "the squashed text ignores blanks and marks"):
        return 1
    CLASS_OPTIONS.fp.configure_book("advanced-class-origins")
    class PrintBlock:
        def __init__(self, kind, value, bold=False):
            self.kind, self.page, self.runs = kind, 26, [(value, bold, False)]

        def plain(self):
            return self.runs[0][0]

    class PrintSource:
        pages = [28]
        printed = {28: 26}

        def __init__(self, blocks):
            self.blocks = blocks

    blocks = [PrintBlock("title", "Eldritch Aid"),
              PrintBlock("para", "You have been trained to expend your own spell energy."),
              PrintBlock("para", "Prerequisite: Caster level 1st.", True),
              PrintBlock("para", "Special: An arcanist can select this feat as an exploit. A wizard can select this feat as a bonus feat.", True),
              PrintBlock("title", "Expanded Spell Kenning")]
    original_read_blocks = CLASS_OPTIONS.fp.read_blocks
    CLASS_OPTIONS.fp.read_blocks = lambda source, _first, _last: source.blocks
    try:
        fixture = PrintSource(blocks)
        if not eq(eldritch_aid_print(fixture),
                  "You have been trained to expend your own spell energy. an arcanist can select [Eldritch Aid](ref/feat/eldritch-aid) as an exploit.",
                  "Eldritch Aid extraction keeps only the opening and arcanist selection sentence"):
            return 1
        try:
            fixture.blocks = [PrintBlock("title", "Other Feat")]
            eldritch_aid_print(fixture)
            if not eq("accepted", "rejected", "Eldritch Aid extraction rejects an absent heading"):
                return 1
            return 1
        except ValueError:
            checks += 1
        fixture.blocks = [PrintBlock("title", "Eldritch Aid"), PrintBlock("title", "Eldritch Aid")]
        try:
            eldritch_aid_print(fixture)
            if not eq("accepted", "rejected", "Eldritch Aid extraction rejects ambiguous headings"):
                return 1
            return 1
        except ValueError:
            checks += 1
    finally:
        CLASS_OPTIONS.fp.read_blocks = original_read_blocks
    print(f"self-test: {checks} checks passed")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("corpus", type=Path, nargs="?", default=Path("."))
    ap.add_argument("book", nargs="?", default="")
    ap.add_argument("--books", type=Path, help="directory containing the source PDFs")
    ap.add_argument("--cache", type=Path, help="PDF text cache directory")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--entry", action="append", help="audit this exact written entry ID (repeatable)")
    ap.add_argument("--multi", action="store_true", help="audit the written multi-power entries (their own window and the variant sections of other books)")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not (args.book and args.books and args.cache):
        ap.error("book, --books, and --cache are required")
    if args.multi:
        return multi_audit(args)

    rows = list(csv.DictReader((args.corpus / "scripts/class-options" / f"540-{args.book}.tsv").open(encoding="utf-8"), delimiter="\t"))
    CLASS_OPTIONS.fp.configure_book(args.book)
    entries = {}
    pages = {}
    fronts = {}
    for path in (args.corpus / "entries").rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        parts = text.split("+++\n", 2)
        if len(parts) != 3:
            continue
        match = re.search(r'^id = "([^"]+)"$', parts[1], re.M)
        if match:
            entries[match.group(1)] = plain(parts[2])
            pages[match.group(1)] = source_page(parts[1], args.book)
            fronts[match.group(1)] = parts[1]

    written = select_written([row for row in rows if row["status"] == "written" and row["shape"] == "single"], args.entry)
    printed, entries_raw, options = extract_print(args.corpus, args.book, args.books, args.cache, args.entry)
    errata_by_entry = {}
    errata_path = args.corpus / "scripts/errata.tsv"
    if errata_path.exists():
        with errata_path.open(encoding="utf-8", newline="") as f:
            for erratum in csv.DictReader(f, delimiter="\t"):
                if erratum["book"] == args.book and erratum["decision"] in {"misprint-fix", "keep"}:
                    errata_by_entry[erratum["entry"]] = (erratum["printed_value"], erratum["kept_value"])
    print_found = print_total = entry_found = entry_total = 0
    page_matches = tag_matches = 0
    exceptions = []
    corrections = []
    for row in written:
        key = (row["entry"], row["anchor"])
        source = printed.get(key)
        body = entries.get(row["entry"])
        if source is None or body is None:
            exceptions.append(f"{row['entry']}#{row['anchor']}: no unique printed head or entry body")
            continue
        print_text, print_head = source
        entry_page = pages.get(row["entry"], "")
        if args.book == "pathfinder-unchained" and row["entry"].split("/")[1] == "unchevolution":
            entry_pages = re.findall(r"\d+", entry_page)
            page_ok = bool(row["page"] and entry_pages and entry_pages[-1] == row["page"])
        else:
            page_ok = entry_page == row["page"] and bool(row["page"])
        if page_ok:
            page_matches += 1
        else:
            exceptions.append(f"PAGE {row['entry']}: ledger page {row['page']!r}, entry page {entry_page!r}")

        front = fronts[row["entry"]]
        fields = re.search(r"(?ms)^\[fields\]\n(.*?)(?:\n\[|\Z)", front)
        ability = re.search(r'^ability_type = "([^"]+)"$', fields.group(1), re.M) if fields else None
        printed_tag = options.ability_tag_of_printed_head(print_head)
        entry_tag = ability.group(1) if ability else ""
        if tags_match(printed_tag, row["ability_tag"], entry_tag):
            tag_matches += 1
        else:
            exceptions.append(f"TAG {row['entry']}: print {printed_tag!r}, ledger {row['ability_tag']!r}, entry {entry_tag!r}")

        apg_distracting = args.book == "advanced-players-guide" and row["entry"] == APG_DISTRACTING_ATTACK
        balance_bomb = args.book == "champions-of-balance" and row["entry"] in options.BALANCE_MARKED_BOMBS
        requires_intro = apg_distracting or balance_bomb
        intro = print_text.partition("\n\n")[0] if requires_intro else options.marked_head_intro(args.book, row["entry"])
        if requires_intro or "opens with print's sentence about the mark" in row["note"]:
            if not intro or not starts_with_printed_intro(body, intro):
                exceptions.append(f"INTRO {row['entry']}: entry lacks its printed keyed introduction")
        if options.leaked_head_fragment(body, intro):
            exceptions.append(f"HEAD FRAGMENT {row['entry']}: body starts with a leaked key mark or ability-tag fragment")
        if args.book == "pathfinder-unchained" and row["entry"].split("/")[1] == "unchevolution":
            source_book = getattr(options, "SENTENCE_AUDIT_SOURCE", None)
            page_start = re.match(r"\d+", row["page"])
            group = options.group_map(source_book).of(entries_raw[row["entry"]].title, int(page_start.group())) if source_book and page_start else None
            if not group or not starts_with_printed_intro(body, group[0]):
                exceptions.append(f"GROUP INTRO {row['entry']}: missing printed evolution group sentence")
        if args.book == "heroes-of-the-streets" and row["entry"] in {
            "ref/arcana/distant-spellstrike", "ref/arcana/reach-spellstrike"
        }:
            # The imported prerequisite names both archetypes. Audit this gloss outside print's sentences.
            clarification = "([Eldritch Archer](ref/arc-magus/eldritch-archer#ranged-spellstrike) or [Myrmidarch](ref/arc-magus/myrmidarch#ranged-spellstrike))"
            raw = " ".join(entries_raw[row["entry"]].body.split())
            if not raw.endswith("must have ranged spellstrike " + clarification + " to select this arcana.") or raw.count(clarification) != 1:
                exceptions.append(f"CLARIFICATION {row['entry']}: expected the two linked archetype names")
            else:
                body = plain(raw.replace(" " + clarification, ""))
            for target in ("eldritch-archer", "myrmidarch"):
                path = args.corpus / "entries/arc-magus" / f"{target}.md"
                if not path.is_file() or not re.search(r"^## .+ \{#ranged-spellstrike\}$", path.read_text(), re.M):
                    exceptions.append(f"CLARIFICATION {row['entry']}: missing {target} ranged spellstrike heading")
        source_sentences = sentences(print_text)
        entry_sentences = sentences(body)
        errata = errata_by_entry.get(row["entry"])
        for sentence in source_sentences:
            print_total += 1
            covered, corrected = is_covered(sentence, body, errata)
            if covered:
                print_found += 1
                if corrected:
                    corrections.append(f"ERRATA {row['entry']}: printed wording corrected by the errata ledger")
            else:
                exceptions.append(f"PRINT -> ENTRY {row['entry']}#{row['anchor']}: not found: {sentence}")
        for sentence in entry_sentences:
            entry_total += 1
            covered, corrected = is_covered(sentence, print_text, errata)
            if covered:
                entry_found += 1
                if corrected:
                    corrections.append(f"ERRATA {row['entry']}: corrected wording maps to print through the errata ledger")
            else:
                exceptions.append(f"ENTRY -> PRINT {row['entry']}#{row['anchor']}: extra: {sentence}")
    print(f"Print -> entry: {print_found} of {print_total} sentences found in {len(written)} written entries")
    print(f"Entry -> print: {entry_found} of {entry_total} sentences found in printed page text")
    print(f"Page metadata: {page_matches} of {len(written)} written entries match the ledger")
    print(f"Printed ability tags: {tag_matches} of {len(written)} match the print head, ledger, and entry field")
    for correction in corrections:
        print(f"CORRECTION: {correction}")
    for exc in exceptions:
        print(f"EXCEPTION: {exc}")
    return 1 if exceptions else 0


if __name__ == "__main__":
    sys.exit(main())
