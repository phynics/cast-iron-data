#!/usr/bin/env python3
"""Class options as printed prose (phynics/cast-iron#540, the class-options phase).

A companion of `feature-prose-540.py`, which it loads as a library: the print reader (`read_blocks`, `compare_entry`, `print_md`,
the OCR and layout switches of a book) is the one of the archetype pass, so the two never read print differently. The archetype
rules of #540 (rulings 1 to 58) apply to class options as far as they fit; what is new is the shape of the entry.

Shapes (owner rulings of 2026-11-24 on the data plan)
-----------------------------------------------------
- **single** (1,597 entries): one power whose name repeats the entry title. The converted body is the printed paragraphs, with no
  head that repeats the title and no `features` (ruling Q1).
- **multi** (about 465): several powers, 360 of them under section headings ("### Revelations"). Each power becomes a head one level
  below its section heading (`####`), or `##` with no section, with an explicit `{#anchor}`; the entry gets `features`, in print order,
  with a `level` only when print gives it (the archetype rule, Q4). The blocks that are no power (Deities, Bonus Spells, ...) stay.
- **none** (705 entries): no import row. They are out of the rewrite; `--compare` and `--check` only report them (ruling Q2).

The automatic writer converts whole entries. Explicitly supported second-source variants may be recorded
as reviewed sections within a held parent and checked without rewriting the rest of the entry.
A fully converted entry has no import rows, which retires it from the power rewrite checks.

Files (per book, in `scripts/class-options/`, which the archetype scripts' `scripts/feature-prose-540-*` glob does not reach)
-------------------------------------------------------------------------------------------------------------------------
`540-<book>.tsv`
    One row per power (the ledger): entry, feature, anchor, shape, section, book, page, level_import, level, by, ability_tag, verdict,
    reviewed_537, status, links_lost, print_sha256, span_sha256, note. `verdict`: `agree` (the rule draft equals print), `differ` (wording
    only), `hold`, `missing-head`, `nopage`, `nobook`; `reviewed_537` is `yes` when a resolution of #537 reaches the power (the verdict stays
    the print compare's). `status`: `draft` or `print` (settled), `hold`, `written` (settled and written into the entry; the row stays, and
    `--check` reads the entry against it). `ability_tag` is the printed (Ex)/(Su)/(Sp) of a single-power option (ruling 63).
`540-<book>.proposals.toml`
    The printed text of each power, written ones included (a TSV cannot hold it).
`540-<book>.decisions.tsv`
    entry, anchor, decision, note. `print` settles a held power as print has it (an errata check done, an owner ruling); a hold settles by a
    row here, not by a change of the script.

What holds an entry (every power of it): import rows outside the powers (Details, Spells, Gained class skills: not transcribed from print
yet), a trade row (Replaces/Alters), an anchor that collides, a single power whose name is not the title.

Usage
-----
    feature-prose-540-class-options.py --self-test
    feature-prose-540-class-options.py [CORPUS] --compare --book ID [--families a,b] [--books DIR --cache DIR]
    feature-prose-540-class-options.py [CORPUS] --write --book ID [--families a,b] [--checker BIN]   writes, marks `written`, runs `fmt`
    feature-prose-540-class-options.py [CORPUS] --check [--book ID]      no PDF needed; exit 1 on a stale row, a settled entry that is not
                                                                         written, a written entry that holds an import label or lacks its text
    feature-prose-540-class-options.py [CORPUS] --headings --book ID ...  ruling 61 for the evolutions that are written
    feature-prose-540-class-options.py [CORPUS] --neighbours --book ID ...  before a book batch: the printed titles and heads each multi-power window holds that are not its own, and whether it ends
    feature-prose-540-class-options.py [CORPUS] --compare ... --variants   ruling 65: settle variant sections (held by default)
    feature-prose-540-class-options.py [CORPUS] --ability-type --book ID  ruling 63: off until the app reads `ability_type`
"""

from __future__ import annotations

import argparse
import csv
import dataclasses
import difflib
import hashlib
from functools import lru_cache
import importlib.util
import re
import sys
import subprocess
import tempfile
import tomllib
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


fp = _load("feature_prose_540", "feature-prose-540.py")
rw = _load("rewrite_class_option_powers", "rewrite-class-option-powers.py")
fp.LOOSE_ITEMS["on"] = True      # ruling 60: the loose reading of a prerequisite item (every word, any order, a sentence with "must" or "only available")
fp.IMPORT_HEAD_FIXES[("ref/hex/mothers-eye", "Mother's Eye (Su)")] = "Mother's Eyes (Su)"  # Legacy of the First World p. 17
fp.IMPORT_HEAD_FIXES[("ref/vigtalent/expose-weaknesses", "Expose Weaknesses (Ex)")] = "Expose Weakness (Ex)"  # print p. 14; the entry title agrees with print
fp.IMPORT_HEAD_FIXES[("ref/vigtalent/environmental-weapon", "Environmental Weapon (Ex)")] = "Environment Weapon (Ex)"  # print p. 14; the import head has an extra syllable
fp.IMPORT_HEAD_FIXES[("ref/phrenicamp/complex-countermeasures", "Complex Countermeasures (Ex)")] = "Complex Countermeasure (Ex)"  # Occult Adventures p. 60; the import head has a plural s absent from print
fp.IMPORT_HEAD_FIXES[("ref/invtalent/iconclastic-strike", "Iconclastic Strike (Ex)")] = "Iconoclastic Strike (Ex)"  # Inner Sea Intrigue p. 31; preserve the public id while matching print's corrected title
fp.IMPORT_HEAD_FIXES[("ref/talent/expert-cypher", "Expert Cypher (Ex)")] = "Expert Cipher (Ex)"  # Divine Anthology p. 7
fp.IMPORT_HEAD_FIXES[("ref/soctalent/seemless-shapechanger", "Seemless Shapechanger (Ex)")] = "Seamless Shapechanger (Ex)"  # Blood of the Beast p. 15; preserve the public id and historical anchor
fp.IMPORT_HEAD_FIXES[("ref/phrenicamp/dragons-breath", "Dragon's Breath (Su)")] = "Dragon's Breath Focus (Su)"  # Occult Origins p. 16; preserve the public id and historical anchor
fp.IMPORT_HEAD_FIXES[("ref/trick/life-revier", "Life Revier")] = "Life Review"  # Blood of the Beast p. 19; preserve the public id and historical anchor
fp.IMPORT_HEAD_FIXES[("ref/stylestrike/dirty-strikes", "Dirty Strikes")] = "Dirty Strike"  # Blood of the Beast p. 31; preserve the public id and historical anchor
fp.IMPORT_HEAD_FIXES[("ref/kipower/improvised-weapon-proficiency", "Improvised Weapon Proficiency (Ex, Su)")] = "Improvised Weapon Affinity (Ex, Su)"  # Blood of the Beast p. 31; retain both ability types and the historical identifier

# The PDF text layer interleaves these paragraphs with the adjacent psychic tables on pp. 61–63.
# These print-checked transcriptions keep the table out of the single-power text.
PRINT_TEXT_OVERRIDES = {
    ("spymasters-handbook", "ref/ninjatrick/breath-of-the-ancestors"): (
        "The ninja chooses one [imperial dragon](ref/family/dragon-imperial) type (forest, sea, sky, sovereign, or underworld) "
        "when she gains this trick, and the choice can't be changed. She can use supplies similar to those used for ninja "
        "[smoke bombs](ref/ninjatrick/smoke-bomb) to produce an alchemical breath weapon that deals the same kind of damage "
        "as the selected dragon (piercing damage for forest dragons, fire for sea dragons, and so on). The breath weapon deals "
        "the same amount of damage as the ninja's sneak attack, with a Reflex save allowed for half damage. The breath weapon "
        "is a 15-foot cone (or a 30-foot line if the underworld dragon is selected). The save DC is equal to 10 + 1/2 the ninja's "
        "class level + the ninja's Intelligence modifier. Using this ability is a standard action that expends up 2 ki points, "
        "and once used it cannot be used again for 1d4 rounds."
    ),
    ("spymasters-handbook", "ref/soctalent/guise-of-life"): (
        "An undead vigilante with this talent gains an additional social identity in the form of one living creature identical "
        "to the vigilante's appearance in life. Successful Knowledge checks reveal information about the vigilante as if he were "
        "a living creature, and he counts as living for the purpose of divination spells and effects. He gains no other benefit "
        "from appearing to be a living creature, and remains vulnerable to positive energy and spells that effect undead. The "
        "vigilante must be a corporeal undead creature to select this talent. Humanoid vigilantes with the [negative energy "
        "affinity](ref/umr/negative-energy-affinity) racial trait can also select this talent, gaining a human social identity."
    ),
    ("spymasters-handbook", "ref/vigtalent/minor-magic"): (
        "A vigilante with this talent selects one of the following spells lists: bard, cleric, druid, psychic, shaman, "
        "sorcerer/wizard, or witch. Once this decision is made, the selection cannot be changed. The vigilante gains the ability "
        "to cast a 0-level spell from the selected spell list. This spell can be cast two times per day as a spell-like ability. "
        "The caster level for this ability is equal to the vigilante's level.\n\nThe save DC for this spell is equal to 10 + the "
        "vigilante's Intelligence modifier (for psychic, sorcerer/wizard, and witch spells), Wisdom (for cleric, druid, and "
        "shaman spells), or Charisma (for bard spells)."
    ),
    ("spymasters-handbook", "ref/vigtalent/team-player"): (
        "The vigilante gains [Swift Aid](ref/feat/swift-aid) as a bonus feat, ignoring its prerequisites. Additionally, the "
        "vigilante can choose to use the feat as a standard action, in which case it applies to every ally adjacent to the vigilante. "
        "At 10th level, he can increase the bonus provided to one ally by this feat to +2 by using the aid another action as a "
        "move action rather than a swift action."
    ),
    ("martial-arts-handbook", "ref/ninjatrick/ki-venom"): (
        "A ninja with this trick knows how to make poisons from innocuous herbs or minerals. Creating ki venom is a full-round "
        "action that costs 1 ki point.\n\nThe poison lasts for 24 hours before becoming inert. The poison deals either "
        "Strength or Dexterity damage, chosen when the venom is created. The ninja can spend additional ki as part of the process "
        "of creating the ki venom to improve the venom in one or more of the following ways: spend 1 ki point to increase the damage "
        "die to a d6, spend 1 ki point to change the ability damage dealt to Intelligence, Wisdom, or Charisma damage, or spend "
        "1 ki point to increase the number of saves required to cure the poison by 1. KI VENOM Type poison, injury; Save Fortitude "
        "DC = 10 + 1/2 the ninja's level + her Charisma modifier Frequency 1/round for rounds equal to the ninja's "
        "Charisma modifier. Effect 1d4 ability damage (see above); Cure 1 save"
    ),
    ("martial-arts-handbook", "ref/ninjatrick/many-guises"): (
        "A ninja with this trick gains the [vigilante social talent](ref/soctalent/many-guises) of the same name. The ninja must "
        "have the [deep cover](ref/ninjatrick/deep-cover) ninja trick before selecting this trick."
    ),
    ("martial-arts-handbook", "ref/ninjatrick/strangler"): (
        "A ninja with this trick knows how to use a scarf, usually with a coin or large knot, as a lethal [garrote](ref/eq-weapon/garrote). "
        "The ninja takes no penalties when using a scarf as an improvised garrote. In addition, as a free action when attempting a "
        "grapple combat maneuver check, the ninja can spend 1 ki point to gain the [constrict](ref/umr/constrict) special attack "
        "on that maneuver with damage equal to half the ninja's sneak attack dice (minimum 1d6)."
    ),
    ("magic-tactics-toolbox", "ref/talent/dampen-presence"): (
        "A rogue who selects this talent gains [Dampen Presence](ref/feat/dampen-presence) as a bonus feat. The rogue does not "
        "need to meet the feat's prerequisites. The rogue is also considered to have the [Skill Focus](ref/feat/skill-focus) "
        "(Stealth) feat for the purpose of satisfying the prerequisites of any feat that lists Dampen Presence as a prerequisite."
    ),
    ("magic-tactics-toolbox", "ref/talent/superior-sniper"): (
        "A rogue who selects this talent gains [Expert Sniper](ref/feat/expert-sniper) as a bonus feat. If she already has this "
        "feat, she can instead select any feat that lists Expert Sniper as a prerequisite, as long as she meets the feat's prerequisites."
    ),
    ("occult-adventures", "ref/phrenicamp/mimic-metamagic"): (
        "When the psychic gains this amplification, she chooses two metamagic feats; she need not have these feats to select them. "
        "When she casts a spell, she can spend points from her phrenic pool to apply one of the chosen feats to the linked spell "
        "without increasing the spell's level or casting time. She must spend a number of points equal to double the number of levels "
        "by which the feat normally increases a spell's level (minimum 2 points). If the metamagic feat alters the spell's casting time "
        "in a different way than the [standard rules](ref/rule/feats-basic) for a spontaneous caster using a metamagic feat (as in the case of "
        "[Quicken Spell](ref/feat/quicken-spell)), it changes the casting time accordingly. The psychic can still apply metamagic feats "
        "she knows to the spell while using this amplification, increasing the casting time and spell level as normal. This amplification "
        "can be applied only to a spell that the chosen metamagic feat could normally affect, and only if the spellcaster can cast spells "
        "of a high enough level that she would be able to apply the metamagic feat in question to the linked spell. For example, an "
        "11th-level psychic could spend 8 points to quicken a 1st-level spell, but couldn't quicken a 2nd-level spell because she's "
        "unable to cast 6th-level spells. This ability doesn't require her to have any free spell slots in the relevant level, however, "
        "so the psychic in the example could quicken a 1st-level spell even if she had cast all her 5th-level spells for the day. "
        "A psychic can select this amplification multiple times, adding two additional options to the list of metamagic feats she can apply "
        "using this amplification each time."
    ),
    ("occult-adventures", "ref/phrenicamp/ongoing-defense"): (
        "The psychic can increase the duration of spells that improve her psychic defenses. She can spend 1 point from her phrenic pool "
        "when she casts any _[intellect fortress](ref/spell/intellect-fortress-1)_, _[mental barrier](ref/spell/mental-barrier-1)_, "
        "_[thought shield](ref/spell/thought-shield-1)_, or _[tower of iron will](ref/spell/tower-of-iron-will-1)_ spell to extend the "
        "spell's duration by 1 round."
    ),
    ("occult-adventures", "ref/phrenicamp/undercast-surge"): (
        "When the psychic [undercasts](ref/rule/undercasting-spells) a spell (see page 144), she can spend points from her phrenic pool "
        "to increase the spell's effective level, essentially using up a lower-level spell slot to cast a higher-level version of the spell. "
        "This costs 2 points per spell level increased. She can't use this ability to cast a version higher than the version she knows. "
        "For instance, a psychic who knows _[mind thrust III](ref/spell/mind-thrust-3)_ but not _[mind thrust IV](ref/spell/mind-thrust-4)_ "
        "could cast _[mind thrust II](ref/spell/mind-thrust-2)_ and spend 2 points to treat it as _[mind thrust III](ref/spell/mind-thrust-3)_, "
        "but couldn't spend 4 points to treat it as _[mind thrust IV](ref/spell/mind-thrust-4)_. This amplification can be linked only to "
        "spells that can be undercast."
    ),
}

GRACEFUL_ATHLETE_CLASS_OPTIONS = {
    "ref/invtalent/graceful-athlete",
    "ref/talent/graceful-athlete",
    "ref/slayertalent/graceful-athlete",
}


def extract_graceful_athlete_special(blocks) -> str:
    """Extract the feat's own Special paragraph from its bounded page blocks."""
    headings = [i for i, block in enumerate(blocks)
                if block.kind == "title" and block.page == 6
                and fp.namekey(block.plain()) == fp.namekey("Graceful Athlete")]
    if len(headings) != 1:
        raise ValueError(f"Blood of the Beast p. 6: expected one Graceful Athlete heading, found {len(headings)}")
    following = []
    for block in blocks[headings[0] + 1:]:
        if block.kind == "title":
            break
        if block.kind == "para":
            following.append(block)
    special = [block for block in following
               if re.match(r"^\s*Special\s*:", block.plain(), re.I)
               and block.runs and block.runs[0][1]]
    if len(special) != 1:
        raise ValueError(f"Blood of the Beast p. 6 Graceful Athlete: expected one following Special paragraph, found {len(special)}")
    text = special[0].plain()
    text = re.sub(re.escape(fp.SUPERSCRIPT) + r"\s*PU\b", "", text, flags=re.I)
    text = re.sub(r"^\s*Special\s*:\s*", "", text, count=1, flags=re.I)
    for class_name in ("investigators", "rogues", "slayers"):
        if not re.search(rf"\b{class_name}\b", text, re.I):
            raise ValueError(f"Blood of the Beast p. 6 Graceful Athlete Special lacks {class_name}")
    if len(re.findall(r"\bthis feat\b", text, re.I)) != 1:
        raise ValueError("Blood of the Beast p. 6 Graceful Athlete Special must contain one 'this feat' reference")
    return re.sub(r"\bthis feat\b", "[Graceful Athlete](ref/feat/graceful-athlete)", text, count=1, flags=re.I)


def graceful_athlete_special(book) -> str:
    """Read Blood of the Beast p. 6 (PDF page 8) and extract the feat's Special paragraph."""
    return extract_graceful_athlete_special(fp.read_blocks(book, 8, 8))

PRINTED_OUTSIDE_ROWS = {
    ("ultimate-wilderness", "ref/ragepower/hissing-rage"): {"Type", "Save", "Frequency", "Effect", "Cure"},
    ("martial-arts-handbook", "ref/ninjatrick/ki-venom"): {"Cure", "Effect", "Frequency", "Save", "Type"},
}


OVERRIDE_MARKUP = re.compile(r"_(.+?)_|\[([^\]]+)\]\([^)]+\)")


def print_override_runs(text: str) -> list[tuple[str, bool, bool]]:
    """Turn a reviewed print transcription into the runs read by the shared print comparer."""
    runs: list[tuple[str, bool, bool]] = []
    at = 0
    for match in OVERRIDE_MARKUP.finditer(text):
        if match.start() > at:
            runs.append((text[at:match.start()], False, False))
        if match.group(1) is not None:
            label = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", match.group(1))
            runs.append((label, False, True))
        else:
            runs.append((match.group(2), False, False))
        at = match.end()
    if at < len(text):
        runs.append((text[at:], False, False))
    return runs


HEADER = ["entry", "feature", "anchor", "shape", "section", "book", "page", "level_import", "level", "by", "ability_tag", "verdict",
          "reviewed_537", "status", "links_lost", "print_sha256", "span_sha256", "note"]
SETTLED = ("draft", "print")              # settled, not written yet
LEDGER = "written"                        # settled and written into the entry: the row stays, the check reads the entry against it
DIR = "class-options"                     # `scripts/class-options/`: the archetype scripts glob `scripts/feature-prose-540-*`, so these files stay out of it


def tsv_file(corpus: Path, book: str) -> Path:
    return corpus / "scripts" / DIR / f"540-{book}.tsv"


def proposals_file(corpus: Path, book: str) -> Path:
    return corpus / "scripts" / DIR / f"540-{book}.proposals.toml"


def decisions_file(corpus: Path, book: str) -> Path:
    return corpus / "scripts" / DIR / f"540-{book}.decisions.tsv"


DECISION_HEADER = ["entry", "anchor", "decision", "note"]


def read_decisions(path: Path) -> dict[tuple[str, str], tuple[str, str]]:
    """The decisions of a book: (entry, anchor) -> (decision, note). `print` settles a held power as print has it (an errata check done, an
    owner ruling); anything else is read as a hold. A hold settles by a row here, not by a change of the script."""
    if not path.exists():
        return {}
    lines = path.read_text(encoding="utf-8").split("\n")
    assert lines[0].split("\t") == DECISION_HEADER, f"{path}: header is not {DECISION_HEADER}"
    out = {}
    for ln in lines[1:]:
        if ln.strip():
            r = dict(zip(DECISION_HEADER, ln.split("\t")))
            out[(r["entry"], r["anchor"])] = (r["decision"], r.get("note", ""))
    return out


# ---- the entries ---------------------------------------------------------------------------------

def load_entries(corpus: Path, kind: str = "class_option", book: str | None = None, families: set[str] | None = None) -> list:
    """The entries of a kind (the archetype `Entry` type), in id order, whose first source is `book`. `class_option` is the pilot's kind;
    `class` (the base classes: heads and anchors exist already) and `none` (the 33 rule entries, `[fields] kind = "none"`) take the same
    loader, with their own power extractor (`power_records`)."""
    out = []
    for path in sorted((corpus / "entries").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        if f'kind = "{kind}"' not in text[:4000]:
            continue
        front, body = fp.split_entry(text)
        data = tomllib.loads(front)
        if (data.get("fields") or {}).get("kind") != kind:
            continue
        sources = data.get("sources") or []
        first = sources[0]["publication"] if sources else (data.get("source_ids") or [None])[0]
        if book and first != book:
            continue
        if families and data["id"].split("/")[1] not in families:
            continue
        page = str(sources[0].get("page", "")) if sources else ""
        out.append(fp.Entry(path, data["id"], data["title"], kind, front, body, data, first, page, []))
    return out


def load_class_options(corpus: Path, book: str | None = None, families: set[str] | None = None) -> list:
    return load_entries(corpus, "class_option", book, families)


def reader_names_for_book(corpus: Path, book: str) -> set[str] | None:
    """Names needed to recover only Advanced Race Guide option runs from its table face."""
    if book != "advanced-race-guide":
        return None
    names = set()
    for entry in load_class_options(corpus, book):
        names.add(fp.namekey(print_match_title(book, entry.id, entry.title)))
        _, powers = fp.parse_import(entry.body, set())
        names.update(fp.namekey(power.name) for power in powers)
        names.update(fp.namekey(head) for head in re.findall(r"^#{2,6}\s+(.*?)(?:\s*\{#[^}]*\})?\s*$", entry.body, re.M))
        names.update(fp.namekey(head) for head in re.findall(r"^\*\*([^*\n]{2,60}?):?\*\*", entry.body, re.M))
    return names


@dataclass
class Power:
    """One power of an entry, whatever the kind: where it is in the body, what it is called, and where print has it."""
    name: str
    span_sha: str                  # hash of its span in the body (the key of the ledger)
    anchor: str                    # the URL key: derived from the name, or the explicit one of an existing head
    head_level: int = 0            # 0: no head yet (an import name); else the number of # of its head
    section: str = ""              # the section heading above it
    book: str = ""                 # the publication that prints it (the first source unless the entry cites a second)
    page: str = ""


def power_records(e, kind: str = "class_option") -> list[Power]:
    """The powers of an entry as records, with one extractor per kind: `class_option` the bold names over import rows (the candidates of
    the rewrite script), `class` the `####` heads that exist already (their explicit anchors are kept), `none` (a rule entry) is a copy of
    the converted parent and has none of its own."""
    blocks = rw.parse_blocks(e.body.split("\n"))
    if kind == "class_option":
        return [Power(re.sub(r":$", "", c.name), rw.span_sha(blocks[c.start:c.end]), fp.anchor_of(c.name), 0, section_of(blocks, c.start), e.book or "", e.page)
                for c in rw.candidates(blocks, True)]
    if kind == "class":
        out = []
        for i, b in enumerate(blocks):
            m = re.match(r"^(#{3,6})\s+(.*?)(?:\s*\{#([^}]+)\})?\s*$", b.text)
            if m and len(m.group(1)) == 4:
                end = next((j for j in range(i + 1, len(blocks)) if blocks[j].kind == "boundary" and blocks[j].text.startswith("#")), len(blocks))
                out.append(Power(m.group(2), rw.span_sha(blocks[i:end]), m.group(3) or fp.slugify(fp.ABILITY_TAG.sub("", m.group(2))), 4,
                                 section_of(blocks, i, 4), e.book or "", e.page))
        return out
    return []


def shape_of(body: str) -> tuple[str, int]:
    """(shape, powers): `none` when the body holds no import row, `single` for one power, `multi` for several."""
    lines = body.split("\n")
    if not rw.entry_in_scope(lines):
        return "none", 0
    n = len(rw.candidates(rw.parse_blocks(lines), True))
    return ("single" if n == 1 else "multi"), n


def census(entries: list) -> dict:
    """The counts that `--check` and `--compare` report for a set of entries (the 705 are only reported)."""
    shapes = Counter(shape_of(e.body)[0] for e in entries)
    none_by_family = Counter(e.id.split("/")[1] for e in entries if shape_of(e.body)[0] == "none")
    return {"single": shapes["single"], "multi": shapes["multi"], "none": shapes["none"], "none_by_family": none_by_family}


# ---- the comparison ------------------------------------------------------------------------------

def level_of(text: str) -> int | None:
    return fp.lead_level(text.split("\n\n", 1)[0]) if text else None


EXTRA_NAMES: list[str] = []          # the names of every class option of the book: an italic head of a neighbour ends a power's text


INVERTED_HEAD = re.compile(r"^(.+?),\s*(Lesser|Greater|Improved|Masterful|Mass|Arcing|Clinging|Thunderous)(\s*\([A-Za-z]{2}\))?\s*:?$")
INVERTED_SUFFIX_VARIANTS = {"Arcing", "Clinging", "Thunderous"}


VARIANT_FIRST = re.compile(r"^(Lesser|Greater|Improved|Mass) ")


def inverted(name: str) -> str:
    m = re.match(r"^(Lesser|Greater|Improved|Masterful|Mass|Arcing|Clinging|Thunderous) (.+?)(\s*\([A-Za-z]{2}\))?$", name)
    return f"{m.group(2)}, {m.group(1)}{m.group(3) or ''}" if m else name


TABLE_TITLE = re.compile(r"^table\b", re.I)


def title_as_head(q):
    """A printed section heading stands as a head of its own (it ends the power above it); the title of a table is the text of the power
    that holds the table (ruling 62: the span runs over tables and lists up to the next name or heading), so it stays a paragraph."""
    if q.kind != "title":
        return q
    if TABLE_TITLE.match(q.plain().strip()):
        return fp.Para("para", [(q.plain().strip(), False, False)], q.page, q.col, 0)
    return fp.Para("para", [(q.plain().strip(), True, False)], q.page, q.col, 0)


# the bold header of a class table that print sets in the middle of the text ("Spells per Day", "1st 2nd 3rd 4th", "Extracts per Day"): no feature head
TABLE_HEAD_RE = re.compile(r"^(?:(?:0\s+)?\d+(?:st|nd|rd|th)(?:\s+\d+(?:st|nd|rd|th))+\s*|(?:spells|extracts|formulae|powers)(?: known| per day|\s+per\s+\w+)\s*)$", re.I)
TABLE_HEADS: set[str] = set()          # squash of the header row of each table of the entry that is compared


def table_head_as_text(q):
    """The bold header row of a table that the corpus has ("Disguise Time") is no head of a feature: it stays text with its rows (ruling 62)."""
    if q.kind == "para" and (fp.squash(q.plain()) in TABLE_HEADS or TABLE_HEAD_RE.match(q.plain().strip())):
        return fp.Para("para", [(q.plain(), False, False)], q.page, q.col, 0)
    return q


def install_split(names: list[str], book: str = "") -> None:
    """The print reader takes an italic paragraph start as a head only when the entry expects that name. A page of class options sets
    the powers of other entries beside the entry's own (the evolutions are italic heads in one list), so every name of the book is
    expected, and a power's text ends at the next power of the page."""
    names = [print_match_title(book, f"ref/talent/{fp.anchor_of(name)}", name) for name in names]
    EXTRA_NAMES[:] = list(names) + [inverted(n) for n in names if VARIANT_FIRST.match(n) or n.split(" ", 1)[0] in INVERTED_SUFFIX_VARIANTS]  # print can place a variant after its base name
    if not getattr(fp.split_print, "_class_options", False):
        orig = fp.split_print

        def wrapped(section, expected):
            # a printed section heading ("2-Point Evolutions", "Base Forms") ends the text of the power above it: it stands as a head of its own
            section = section[:1] + [table_head_as_text(title_as_head(q)) for q in section[1:]]
            opening, feats = orig(section, list(expected) + EXTRA_NAMES)
            for f in feats:                      # print sets "Beast Totem, Greater (Su)" for the corpus title "Greater Beast Totem"
                m = INVERTED_HEAD.match(f.head)
                if m:
                    f.head = f"{m.group(2)} {m.group(1)}{m.group(3) or ''}"
            return opening, feats
        wrapped._class_options = True
        fp.split_print = wrapped


def reviewed_spans(corpus: Path) -> dict[tuple[str, str], str]:
    """The 423 hand replacements of #537 as (entry id, span hash) -> print reference: print-reviewed text in row form. A power whose
    current span still hashes to a resolution's `span_sha256` has a reviewed source; its verdict is `reviewed-537`, and the wording is
    print's (a resolution never overrides the print compare)."""
    out: dict[tuple[str, str], str] = {}
    for r in rw.load_resolutions(corpus / rw.RESOLUTIONS_FILE).values():
        out[(r.id, r.span_sha256)] = r.print                                                    # the span as the import had it
        out[(r.id, hashlib.sha256(rw.resolution_power_text(r).encode()).hexdigest())] = r.print   # the span once the resolution is applied (the corpus today)
    return out


REVIEWED: dict[tuple[str, str], str] = {}


def powers_of(e) -> list[tuple[str, str]]:
    """The powers of an entry as (name, span hash): the candidates of `rewrite-class-option-powers.py` (a bold name that stands over
    import rows), in body order, with its hash of the span. A bold name over other rows (Deities, Bonus Spells) is no power."""
    blocks = rw.parse_blocks(e.body.split("\n"))
    return [(re.sub(r":$", "", c.name), rw.span_sha(blocks[c.start:c.end])) for c in rw.candidates(blocks, True)]


TAG = re.compile(r"\(([^()]*)\)\s*:?$")
TAG_WORDS = re.compile(r"(?:Ex|Su|Sp)(?:(?:, or |, and |, | or | and )(?:Ex|Su|Sp))*")      # the rule of `is_ability_tag_text` (schema), as the heading splitter reads a tag
TRADE_LABEL = re.compile(r"^\*\*(?:Replaces?|Alters?|Modifies):\*\*", re.M)
LABEL_ROW = re.compile(r"^\*\*([^*\n]+):\*\*", re.M)           # an import row: a bold label with its colon
WRITE_ABILITY_TYPE = True                                    # ruling 63: `[fields] ability_type`; on since the app reads the key (app #749)


def ability_tag_of(name: str) -> str:
    """Read a final ability tag only when its words match the app's closed tag grammar."""
    m = TAG.search(name)
    return m.group(1) if m and TAG_WORDS.fullmatch(m.group(1)) else ""


def ability_tag_of_printed_head(head: str) -> str:
    """Read the tag from print's head, allowing source marks around the tag without deleting the tag itself."""
    clean = re.sub(r"[\*†‡]+\s*$", "", head).strip()
    clean = re.sub(r"[\*†‡]+\s*(?=\([^()]+\)\s*$)", "", clean).strip()
    return ability_tag_of(clean)


def ability_tag_for_option(book: str, imported_head: str, printed_head: str) -> tuple[str, bool]:
    """Read tags from print in the audited books; retain the established matcher elsewhere."""
    if book in {"ultimate-combat", "ultimate-intrigue", "core-rulebook", "pathfinder-unchained", "ultimate-wilderness"}:
        imported, printed = ability_tag_of(imported_head), ability_tag_of_printed_head(printed_head)
        return printed, bool(imported and printed and imported != printed)
    return ability_tag_pair(imported_head, printed_head)


INTRO_MARK_SPECS = {
    "distant-realms": {
        "discovery": ("Discoveries that modify bombs and are marked with a single asterisk", "Only one such discovery"),
    },
    "antiheros-handbook": {
        "discovery": ("Discoveries that modify bombs and that are marked with an asterisk", "do not stack"),
    },
    "ultimate-wilderness": {"discovery": ("Discoveries marked with a dagger (†)", "do not stack")},
    "ultimate-magic": {"discovery": ("Discoveries that modify bombs and are marked with a single asterisk", "stack")},
    "advanced-class-origins": {
        "invtalent": ("Investigator talents marked with an asterisk (*)", "damage is dealt"),
    },
    "advanced-class-guide": {
        "invtalent": ("Investigator talents marked with an asterisk", "damage is dealt"),
    },
    "inner-sea-intrigue": {
        "invtalent": ("Investigator talents marked with an asterisk (*)", "choice can be made when the damage is dealt"),
    },
    "disciples-doctrine": {
        "invtalent": ("A talent marked with an asterisk (*)", "damage is dealt"),
    },
    "blood-of-shadows": {
        "talent": ("A character cannot take a talent more than once", "cannot select these talents"),
    },
    "ultimate-combat": {
        "discovery": ("Discoveries that modify bombs and are marked with a single asterisk", "stack"),
        "talent": ("Talents marked with an asterisk", "sneak attack"),
        "ninjatrick": ("Tricks marked with an asterisk", "sneak attack"),
    },
    "ultimate-intrigue": {
        "vigtalent": ("marked with an asterisk", "hidden strike"),
    },
    "core-rulebook": {
        "talent": ("Talents marked with an asterisk", "sneak attack"),
    },
    "pathfinder-unchained": {
        "talent": ("Talents marked with an asterisk", "sneak attack"),
    },
}
INTRO_MARK_TEXT: dict[tuple[str, str], tuple[str, int]] = {}
UW_HEAD_FRAGMENT = re.compile(r"^(?:†)?\((Ex|Su|Sp)\):\s*")
LEAKED_HEAD_FRAGMENT = re.compile(r"^\s*(?:[†*‡]|\((?:Ex|Su|Sp)\))")


def strip_ultimate_wilderness_head_fragment(entry_id: str, text: str) -> tuple[str, str]:
    """The PDF layer splits daggered discovery heads from their power span; recover print's head tag and cut after it."""
    if entry_id.split("/")[1] != "discovery":
        return text, ""
    match = UW_HEAD_FRAGMENT.match(text)
    if not match:
        return text, ""
    return text[match.end():].lstrip(), match.group(1)


def leaked_head_fragment(body: str, intro: str = "", *, section_labels: set[str] | None = None) -> bool:
    """Catch a key mark or ability tag leaked from a printed head into body prose."""
    paragraphs = body.strip().split("\n\n")
    if intro and paragraphs and norm(paragraphs[0]) == norm(intro):
        paragraphs = paragraphs[1:]
    text = "\n\n".join(paragraphs).lstrip()
    label = LABEL_ROW.match(text)
    if label and section_labels and label[1] in section_labels:
        text = text[label.end():]
    return bool(LEAKED_HEAD_FRAGMENT.match(text))


def keyed_intro_present(body: str, intro: str) -> bool:
    """A key-marked ledger row is settled only when its exact printed intro opens the body."""
    return bool(intro) and norm(body).startswith(norm(intro))
MARKED_HEAD_ENTRIES: set[str] = set()
INTRO_MARK = {"by": {}}
BLOOD_PREREQUISITE_INTROS = {
    "middle": "The middle blood rage power (that without “lesser” or “greater” in the title) can only be taken by a 6th level or higher barbarian that already has the lesser blood rage power of its group.",
    "greater": "A greater blood rage power can only be taken by a 10th level or higher barbarian that already has the middle blood rage power.",
}


def marked_head_intro(book: str, entry_id: str) -> str:
    """The printed intro sentence for a marked head, read from its book during --compare."""
    family = entry_id.split("/")[1]
    text, _ = INTRO_MARK_TEXT.get((book, entry_id), INTRO_MARK_TEXT.get((book, family), INTRO_MARK.get("by", {}).get(family, ("", 0))))
    if book == "ultimate-wilderness" and entry_id.split("/")[1] == "discovery" and not text:
        text = "Discoveries marked with a dagger (†) modify bombs and do not stack."
    text = text.replace("(*)", r"(\*)")
    if book in {"ultimate-intrigue", "pathfinder-unchained"}:
        return text.replace("’", "'")
    if book == "blood-of-shadows":
        text = re.sub(r"\s+([.,;:!?])", r"\1", text)
    return text


def marked_head_page(book: str, entry_id: str) -> int:
    return INTRO_MARK_TEXT.get((book, entry_id.split("/")[1]), INTRO_MARK.get("by", {}).get(entry_id.split("/")[1], ("", 0)))[1]


def prepend_intro(body: str, intro: str) -> str:
    """Replace an old marked-head intro or add the printed one once, preserving literal stars as text."""
    if not intro:
        return body
    if body.startswith(intro):
        body = body[len(intro):].lstrip("\n")
        return intro + "\n\n" + body
    legacy = intro.replace(r"\*", "*")
    if legacy != intro and body.startswith(legacy):
        body = body[len(legacy):].lstrip("\n")
    elif body:
        first, sep, rest = body.partition("\n\n")
        if "marked with" in first and "asterisk" in first:
            body = rest if sep else ""
    return intro + "\n\n" + body.lstrip("\n")


def drop_marked_intro(body: str) -> str:
    first, sep, rest = body.partition("\n\n")
    if "marked with" in first and "asterisk" in first:
        return rest if sep else ""
    return body


def drop_unkeyed_link_marks(entry_id: str, body: str) -> str:
    """Ultimate Combat p. 27 prints doubled cross-reference marks with no key on the page."""
    if entry_id == "ref/ragepower/greater-ground-breaker":
        return body.replace("[ground breaker](ref/ragepower/ground-breaker)\\*\\*", "[ground breaker](ref/ragepower/ground-breaker)")
    if entry_id == "ref/ragepower/greater-guarded-life":
        return body.replace("[guarded life](ref/ragepower/guarded-life)\\*\\*", "[guarded life](ref/ragepower/guarded-life)")
    return body
def ability_tag_pair(import_name: str, print_head: str) -> tuple[str, bool]:
    """Ruling 63: the ability tag is print's. The printed head often carries it when the import's name does not ("Blinding Bomb (Su)" against
    "Blinding Bomb", Ultimate Magic p. 15); a tag that both state must agree, or the power holds."""
    itag = ability_tag_of(import_name)
    ptag = ability_tag_of(print_head or "")
    return (ptag or itag), bool(itag and ptag and itag != ptag)


def with_ability_type(front: str, tag: str) -> str:
    """Synchronize `[fields] ability_type` with the printed tag; a blank tag removes a stale key (ruling 63)."""
    if 'kind = "class_option"' not in front:
        return front
    if not tag:
        without = re.sub(r"^ability_type = [^\n]*\n?", "", front, flags=re.M)
        return re.sub(r"\n{2,}$", "\n", without)
    if not TAG_WORDS.fullmatch(tag) or re.search(r"^ability_type = ", front, re.M):
        return front
    out, n = re.subn(r'(^group = "[^"]*")(\n|\Z)', lambda m: m.group(1) + f'\nability_type = "{tag}"\n', front, count=1, flags=re.M)
    assert n == 1, "a class option has a `group` row to put the key after"
    return out


def outside_rows(body: str) -> list[str]:
    """The labels of the import rows that stand outside every power (Details, Spells, Gained class skills, ...): a power rewrite does not
    reach them, and they would stay in a converted entry (no transcription from print yet)."""
    blocks = rw.parse_blocks(body.split("\n"))
    inside = {i for c in rw.candidates(blocks, True) for i in range(c.start, c.end)}
    return sorted({b.label for i, b in enumerate(blocks) if b.kind == "row" and i not in inside})


def section_of(blocks, start: int, below: int = 7) -> str:
    """The text of the nearest section heading above a block ("" before the first); with `below`, the nearest of a level above that."""
    for i in range(start - 1, -1, -1):
        if blocks[i].kind == "boundary" and blocks[i].text.startswith("#") and len(blocks[i].text) - len(blocks[i].text.lstrip("#")) < below:
            return blocks[i].text.lstrip("#").strip()
    return ""


def promoted(blocks, cands) -> dict[int, tuple[int, str]]:
    """A power whose name is the heading right above it (`### Final Revelation` over `**Final Revelation**`): the heading becomes the head
    of the power and keeps its derived key, written out (`{#sec-final-revelation}`), so that its URL does not move (rule 3 of AGENTS.md).
    Maps the block index of the heading to (its level, the key)."""
    out = {}
    for c in cands:
        i = c.start - 1
        if i >= 0 and blocks[i].kind == "boundary" and blocks[i].text.startswith("#"):
            head = blocks[i].text.lstrip("#").strip()
            if fp.slugify(head) == fp.slugify(fp.ABILITY_TAG.sub("", re.sub(r":$", "", c.name))):
                out[i] = (len(blocks[i].text) - len(blocks[i].text.lstrip("#")), "sec-" + fp.slugify(head))
    return out


def prereq_links(body: str) -> list[tuple[str, str]]:
    m = re.search(r"^\*\*Prereq(?:uisites?)?:\*\*(.*)$", body, re.M)
    return re.findall(r"\[([^\]]+)\]\(([^)]+)\)", m.group(1)) if m else []


def place_links(text: str, links: list[tuple[str, str]]) -> tuple[str, list[str]]:
    """Ruling 60: the item of a `Prereq` row is a link in print's prerequisite sentence ("must possess the [claws](ref/evolution/claws)
    evolution to select this evolution"), whether or not the text links it earlier. The sentence is the one that has a prerequisite frame;
    with none, the first plain occurrence outside a link. The items found nowhere are returned (the `links_lost` column)."""
    lost = []
    for name, target in links:
        spans = [m.span() for m in re.finditer(r"\[[^\]]*\]\([^)]*\)", text)]
        word = re.compile(r"(?<![\w\[])" + re.escape(name) + r"(?![\w\]])", re.I)
        plain = [m for m in word.finditer(text) if not any(a <= m.start() < b for a, b in spans)]
        sentences = [m.span() for m in fp.ITEM_SENTENCE.finditer(text) if fp.ITEM_FRAME.search(m.group(0))]
        in_frame = [m for m in plain if any(a <= m.start() < b for a, b in sentences)]
        linked_in_frame = any(f"]({target})" in text[a:b] for a, b in sentences)       # the prerequisite sentence links the item already
        hit = None if linked_in_frame else (in_frame or plain or [None])[0]
        if hit:
            text = text[:hit.start()] + f"[{hit.group(0)}]({target})" + text[hit.end():]
        elif not linked_in_frame and not any(f"]({target})" in text[a:b] for a, b in spans):
            lost.append(name)
        # every plain "<item> evolution" (rage power, hex) is the same link, as it is where the text names the option again
        # ("an equal number of the tail evolution")
        again = re.compile(r"(?<![\w\[])(" + re.escape(name) + r")(?=\s+(?:evolutions?|rage powers?|hex(?:es)?)\b)", re.I)
        for m in reversed(list(again.finditer(text))):
            spans = [x.span() for x in re.finditer(r"\[[^\]]*\]\([^)]*\)", text)]
            if not any(a_ <= m.start() < b_ for a_, b_ in spans):
                text = text[:m.start()] + f"[{m.group(1)}]({target})" + text[m.end():]
    return text, lost


def link_intrigue_class_prerequisites(text: str) -> str:
    """Link printed vigilante and specialization prerequisites to their class entries."""
    out = []
    for match in re.finditer(r"[^.!?]*[.!?]?", text):
        sentence = match.group(0)
        if re.search(r"\bonly an? stalker vigilante\b", sentence, re.I) and re.search(r"\bcan select this talent\b", sentence, re.I):
            sentence = re.sub(r"\bstalker vigilante\b", "[stalker vigilante](ref/class/vigilante#stalker)", sentence, count=1, flags=re.I)
        elif re.search(r"\bonly an? avenger vigilante\b", sentence, re.I) and re.search(r"\bcan select this talent\b", sentence, re.I):
            sentence = re.sub(r"\bavenger vigilante\b", "[avenger vigilante](ref/class/vigilante#avenger)", sentence, count=1, flags=re.I)
        elif re.search(r"\ba vigilante must\b", sentence, re.I):
            sentence = re.sub(r"\bvigilante\b", "[vigilante](ref/class/vigilante)", sentence, count=1, flags=re.I)
        out.append(sentence)
    return "".join(out)


def repair_intrigue_italic_link_boundary(text: str) -> str:
    """Repair the two empty emphasis artifacts left at linked italic commas in this book."""
    text = re.sub(r"(\]\([^)]*\))_, __ (a caster level check)", r"\1,_ \2", text)
    return re.sub(r"(\]\([^)]*\))_, __ (and he can say it)", r"\1_, \2", text)
CROSS_GROUP = re.compile(r"\[([^\]]*)\]\((ref/[^)]+)\)")
CORPUS_ROOT: Path | None = None          # the tree the entry files are read from (the target group of a printed item, ruling 52)
GROUP_OF_TARGET: dict[str, tuple[str, str] | None] = {}


def target_kind_group(target: str) -> tuple[str, str] | None:
    """The kind and group in the front matter of the entry a link points at, or None when the tree has no such entry."""
    if target in GROUP_OF_TARGET:
        return GROUP_OF_TARGET[target]
    out = None
    if CORPUS_ROOT is not None:
        path = Path(CORPUS_ROOT) / "entries" / (target[4:] + ".md")
        if path.exists():
            head = path.read_text(encoding="utf-8").split("\n+++\n", 1)[0]
            kind = re.search(r'^kind = "([^"]*)"', head, re.M)
            group = re.search(r'^group = "([^"]*)"', head, re.M)
            out = (kind.group(1) if kind else "", group.group(1) if group else "")
    GROUP_OF_TARGET[target] = out
    return out


OPTION_NOUNS = {
    "deed": "deed", "deeds": "deed", "hex": "hex", "hexes": "hex", "talent": "talent", "talents": "talent",
    "arcana": "arcana", "exploit": "exploit", "exploits": "exploit", "discovery": "discovery", "discoveries": "discovery",
    "power": "power", "powers": "power", "mystery": "mystery", "mysteries": "mystery", "bloodline": "bloodline",
    "bloodlines": "bloodline", "order": "order", "orders": "order", "spirit": "spirit", "spirits": "spirit",
    "judgment": "judgment", "judgments": "judgment", "evolution": "evolution", "evolutions": "evolution",
    "domain": "domain", "domains": "domain", "blessing": "blessing", "blessings": "blessing",
    "inquisition": "inquisition", "inquisitions": "inquisition", "revelation": "revelation", "revelations": "revelation",
    "curse": "curse", "curses": "curse", "patron": "patron", "patrons": "patron", "school": "school", "schools": "school",
    "focus": "focus", "foci": "focus", "discipline": "discipline", "disciplines": "discipline",
    "implement": "implement", "implements": "implement", "aspect": "aspect", "aspects": "aspect",
}


LINK_OR_WORD = re.compile(r"\[[^\]]*\]\([^)]*\)|\band\b|\bor\b|[A-Za-z][A-Za-z'-]*|[,;]")


def link_kind_mismatches(text: str) -> list[tuple[str, str, str, str]]:
    """Ruling 52, as narrowed by the review of #373: a printed reference may name another class's option on purpose (the two
    swashbuckler deeds that Flamboyant Arcana grants, the investigator talents the cognatogens name, the witch's cackle), so a link
    is checked only for a disagreement with print's own words. Print's noun for the name is the option noun that follows it, across
    a printed list ("the amazing inspiration, eidetic recollection, and expanded inspiration investigator talents") and at most one
    class word ("investigator talents"); any other word between the name and a noun means print attaches no such noun, and the link
    stays. A class print names must be the target's class. The names that agree with print stay linked."""
    bad: list[tuple[str, str, str, str]] = []
    classes = {c.casefold() for c in fp.CLASS_NAMES}
    for m in CROSS_GROUP.finditer(text):
        name, target = m.group(1), m.group(2)
        pair = target_kind_group(target)
        if not pair:
            continue
        a = text.rfind(". ", 0, m.start())
        b = text.find(". ", m.end())
        sent = text[a + 2 if a >= 0 else 0: b + 1 if b >= 0 else len(text)]
        link = f"]({target})"
        at = sent.find(link)
        after = sent[at + len(link):] if at >= 0 else ""
        noun = None
        seen_class = False
        for t in LINK_OR_WORD.finditer(after):
            word = t.group(0)
            if word.startswith("["):
                continue                                     # another name of the same printed list
            if word in (",", ";") or word.casefold() in ("and", "or"):
                continue
            low = word.casefold()
            if low in OPTION_NOUNS:
                noun = OPTION_NOUNS[low]
                break
            if low in classes and not seen_class:
                seen_class = True
                continue
            break                                            # print says something else here: no noun of this kind
        if noun and (pair[0] != "class_option" or not pair[1] or noun != pair[1].rsplit("-", 1)[-1]):
            bad.append((name, target, pair[1] or pair[0], noun))
            continue
        if pair[0] == "class_option" and pair[1]:
            # A class name elsewhere in the sentence does not govern this link. Use its local clause.
            left = max(sent.rfind(";", 0, at), sent.rfind(":", 0, at), sent.rfind(", but", 0, at), sent.rfind(", while", 0, at))
            right_candidates = [x for x in (sent.find(";", at), sent.find(":", at), sent.find(", but", at), sent.find(", while", at)) if x >= 0]
            clause = sent[left + 1:min(right_candidates) if right_candidates else len(sent)]
            prefix = pair[1].split("-")[0]
            mentioned = {w for w in classes if re.search(r"\b" + re.escape(w) + r"\b", clause, re.I)}
            if prefix in classes and mentioned and prefix not in mentioned:
                bad.append((name, target, pair[1], "class " + prefix))
    return bad


def option_link_kind_mismatches(book: str, text: str) -> list[tuple[str, str, str, str]]:
    """Run the option-link check for books whose class-option prose has been reviewed for it."""
    return link_kind_mismatches(text) if book in {"advanced-class-guide", "core-rulebook", "pathfinder-unchained"} else []


def printed_claim_key(row: dict[str, str]) -> tuple[str, str, str, str]:
    """A Pathfinder Unchained option is claimed only against the same printed page, not a repeated eidolon entry."""
    page = row["page"] if row["book"] == "pathfinder-unchained" else ""
    return row["book"], page, fp.namekey(row["feature"]), row["print_sha256"]


def ruling69_shared_class_talent(book: str, entry_ids: set[str]) -> bool:
    """Ruling 69: one printed Player Companion talent may be copied verbatim to each class entry."""
    if book == "distant-realms":
        return any(entry_ids == {f"ref/talent/{slug}", f"ref/slayertalent/{slug}"}
                   for slug in ("aligned-sneak-attack", "sever-alignment"))
    if book not in {"spymasters-handbook", "martial-arts-handbook", "magic-tactics-toolbox", "blood-of-the-beast"} or len(entry_ids) < 2:
        return False
    if book == "blood-of-the-beast":
        return entry_ids == GRACEFUL_ATHLETE_CLASS_OPTIONS
    kinds = {entry_id.split("/")[1] for entry_id in entry_ids}
    return len(kinds) > 1 and kinds <= {"talent", "invtalent", "slayertalent"}


def print_match_title(book: str, entry_id: str, title: str) -> str:
    """Apply book-specific print-head corrections before matching import titles."""
    if book == "horror-adventures" and entry_id == "ref/ragepower/flight-response":
        return title.replace("Flight Response", "Fight Response")
    if book == "pathfinder-unchained" and entry_id.startswith("ref/talent/"):
        return re.sub(r"\s*\(Unchained Rogue\)(?=\s*\((?:Ex|Su|Sp)\)$|$)", "", title)
    if book == "spymasters-handbook" and entry_id == "ref/ninjatrick/breath-of-the-ancestors":
        return re.sub(r"\bBreath of the Ancestors\b", "Breath of the Ancestor", title)
    return title


def print_match_body(book: str, entry_id: str, body: str) -> str:
    """Align reviewed import labels with print for matching."""
    if book == "horror-adventures" and entry_id == "ref/ragepower/flight-response":
        return body.replace("**Flight Response**", "**Fight Response**", 1)
    if book == "pathfinder-unchained" and entry_id.startswith("ref/talent/"):
        return body.replace(" (Unchained Rogue)", "")
    if book == "ultimate-magic" and entry_id == "ref/inquisition/fervor":
        # The p. 42 reference uses the adjective. Preserve the feat target.
        return body.replace("[Quicken Spell](ref/feat/quicken-spell)", "[Quickened Spell](ref/feat/quicken-spell)")
    if book == "ultimate-magic" and entry_id == "ref/inquisition/vengeance":
        # Link the damage progression to the rounding rule. The same paragraph
        # also says "Reflex half", which is not the original link's subject.
        return body.replace("[half](ref/misc/fractions-and-rounding) your inquisitor level",
                            "[1 point for every two inquisitor levels you possess](ref/misc/fractions-and-rounding)")
    if book == "ultimate-magic" and entry_id == "ref/druiddomain/plains":
        # Print separates elephant and mastodon. Each creature has its own entry.
        return (body.replace("[elephant, mastodon](ref/monster/elephant)",
                             "[elephant](ref/monster/elephant), [mastodon](ref/monster/elephant-mastodon)")
                .replace("[aurochs, bison](ref/monster/herd-animal-aurochs)",
                         "[aurochs](ref/monster/herd-animal-aurochs), [bison](ref/monster/herd-animal-bison)"))
    return body


def printed_stat_block_is_complete(book: str, entry_id: str, text: str) -> bool:
    """A printed poison stat line may end in a value rather than sentence punctuation."""
    return bool(book == "martial-arts-handbook" and entry_id == "ref/ninjatrick/ki-venom"
                and re.search(r"\bCure:?\*{0,2}\s*1 save\s*$", text.rstrip()))


def pathfinder_unchained_links(entry_id: str, text: str) -> str:
    """Keep printed option links, while resolving book-local option names correctly."""
    if entry_id == "ref/unchevolution/tail-slap":
        text = re.sub(r"\[tail\]\(ref/unchevolution/tail\)", "tail", text, flags=re.I)
    if entry_id in {"ref/unchevolution/constrict", "ref/unchevolution/swallow-whole"}:
        text = re.sub(r"\[grab\]\(ref/(?:carried/bestiary/rules/universal-monster-rules/)?grab\)",
                      "[grab](ref/unchevolution/grab)", text, flags=re.I)
    return text


HARD_HOLD_NOTE_PREFIXES = (
    "anchor collision:",
    "the power's name differs from the title of the entry",
    "print text may be cut at a page or column break:",
    "print sentences that the written text lacks (",
    "the second-source window has no end title:",
    "ruling 52:",
    "no group heading found above the head",
    "the group heading is on p.",
)


def print_decision_may_settle(notes_tag: list[str], problems: list[str], row: dict) -> bool:
    """A reviewed print decision may settle a tag disagreement only when the row has no independent hard hold."""
    hard = any(note.startswith(HARD_HOLD_NOTE_PREFIXES) for note in row.get("notes", []))
    return bool(notes_tag) and not problems and not hard


STOP_TITLES: set[str] = set()          # squash of the title of every class option: another one ends a section


SUFFIXES = ("", "bloodline", "mystery", "school")
DOMAIN_SUFFIXES = SUFFIXES + ("domain",)        # a cleric domain is printed "Air Domain" (the Core Rulebook batch, --variants)
# The words that a printed neighbour can carry after the name of an option ("Earth", "Earth School", "Earth Bloodline"). A group with another
# printed suffix ("Domain", "Order", "Patron", ...) needs it added here before its batch: until then its window does not end at that neighbour
# (the entry holds, "no end title", or the neighbour shows in `--neighbours`), which is safe but not settled.


def group_kind(e) -> str:
    """The kind word of the entry's group ("arcane-school" is a school, "druid-domain" a domain): a printed title may carry it in a
    parenthesis after the entry's name ("METAL (ELEMENTAL SCHOOL)")."""
    group = str((((getattr(e, "data", {}) or {}).get("fields") or {}).get("group") or ""))
    return group.split("-")[-1] if group else ""


def single_name_matches_title(book: str, entry_id: str, title: str, name: str) -> bool:
    imported = fp.import_name(entry_id, name)
    imported = print_match_title(book, entry_id, imported)
    title = print_match_title(book, entry_id, title)
    return fp.namekey(imported) == fp.namekey(title) or fp.namekey(inverted(imported)) == fp.namekey(title)


def anchor_section(blocks: list, title: str, own: frozenset | set = frozenset(), kind: str = "") -> tuple[list, bool] | None:
    """The blocks of a multi-power entry from the printed title of the entry to the next title of another class option (or any larger title),
    and whether that end was found: the window is anchored at the title, so a head of a neighbour that follows on the page is not read as the
    entry's power. None when the title is not printed on those pages. A neighbour is a title or a bold head that is another option's name
    (with the same suffixes in both: "Earth", "Earth School", "Earth Bloodline"); the names of the entry's own powers (`own`) are none."""
    key = fp.squash(re.sub(r"\s*\((?:[A-Z]{2,4}|HotW)\)\s*$", "", title))
    # the printed title may carry its type in a parenthesis and in capitals ("METAL (ELEMENTAL SCHOOL)", Ultimate Magic p. 87): the name is
    # what stands before it, and only when the parenthesis names the entry's own kind of option ("SCHOOL" for a school; "FIRE (SUBDOMAIN)"
    # is no title of an entry named Fire)
    def is_own(text: str) -> bool:
        m = re.match(r"^(.*?)\s*\(([^()]*)\)\s*$", text)
        if not m or not kind:
            return False
        words = {w.casefold() for w in re.findall(r"[A-Za-z]+", m.group(2))}
        if kind.casefold() not in words:
            return False
        return fp.squash(m.group(1)) in {key + s for s in (DOMAIN_SUFFIXES if VARIANTS_ON else SUFFIXES)}
    suffixes = DOMAIN_SUFFIXES if VARIANTS_ON else SUFFIXES
    at = next((i for i, b in enumerate(blocks) if b.kind == "title" and (fp.squash(b.plain()) in {key + s for s in suffixes} or is_own(b.plain()))), None)
    if at is None:
        return None
    others = STOP_TITLES - {key} - set(own)
    stops = {o + s for o in others for s in suffixes}
    for j in range(at + 1, len(blocks)):
        b = blocks[j]
        if b.kind == "title" and (fp.squash(b.plain()) in stops or b.size > blocks[at].size):
            return blocks[at + 1:j], True
        head = fp.head_of_para(b) if b.kind == "para" else None             # the next option may be a bold head, not a title ("Earth School")
        if head and fp.squash(head) in stops:
            return blocks[at + 1:j], True
    return blocks[at + 1:], False


# Ultimate Magic, second printing. Require the complete printed title sequence
# and the following section title so a missed sibling cannot extend an entry.
ULTIMATE_MAGIC_OPTION_FAMILIES = {
    "druiddomain": (33, 36, "Domain", "Vermin Companions",
                    "Aquatic Arctic Cave Desert Eagle Frog Jungle Monkey Mountain Plains Serpent Swamp Wolf".split()),
    "inquisition": (41, 44, "Inquisition", "Exorcist (Archetype)",
                    "Anger Conversion Fate Fervor Heresy Illumination Imprisonment Justice Oblivion Order Persistence Tactics Torture Truth Valor Vengeance Zeal".split()),
}


INTRIGUE_INQUISITIONS = {
    "inner-sea-intrigue": (30, 31, "Inquisition", "Investigator Talents",
                          "Clandestine Execution Politics Sedition Seduction".split()),
    "ultimate-intrigue": (28, 28, "Inquisition", "Cloaked Wolf (Archetype)", ["Crime", "Secrets"]),
}

SHADOW_OPTION_TITLES = {
    "ref/blrgbloodline/shadow": "Shadow (Bloodrager Bloodline)",
    "ref/discipline/shadow": "Shadow (Psychic Discipline)",
    "ref/blessing/shadow": "Shadow Blessing (Warpriest Blessing)",
}


def bounded_named_option(book, entry_id):
    family = entry_id.split("/")[1]
    return (book == "ultimate-magic" and family in ULTIMATE_MAGIC_OPTION_FAMILIES
            or book in INTRIGUE_INQUISITIONS and family == "inquisition"
            or book == "blood-of-shadows" and entry_id in SHADOW_OPTION_TITLES)


def without_ultimate_magic_deity_table(page, lines):
    """Remove the full-width p. 42 table before joining prose across columns."""
    if page != 42:
        return lines
    left, right = ([line for line in lines if line["col"] == col] for col in (0, 1))

    def texts(column):
        return [" ".join("".join(t for t, _, _ in line["runs"]).split()) for line in column]

    left_text, right_text = texts(left), texts(right)
    if (len(left) + len(right) != len(lines) or len(left) <= 22 or len(right) <= 20
            or left_text[0] != "Table 1–2: Inquisitions for Golarion Deities"
            or left_text[1] != "Deity AL Portfolio" or right_text[0] != "Inquisitions"
            or not left_text[2].startswith("Erastil LG ")
            or not left_text[21].startswith("Rovagug CE ")
            or left_text[22] != "Fervor Inquisition"
            or not right_text[20].startswith("Righteous Infiltration (Ex):")):
        raise ValueError("Ultimate Magic p. 42: cannot identify both boundaries of the deity table")
    # The Sarenrae row crosses the column split in the PDF text layer. Its
    # inquisition names are already on the left, leaving 19 rows on the right.
    if ([line["top"] for line in right[:20]] != [line["top"] for line in left[1:5] + left[6:22]]
            or any(not re.search(r"\s(?:LG|NG|CG|LN|N|CN|LE|NE|CE)\s", row) for row in left_text[2:22])
            or any(not set(row.split(", ")).issubset(ULTIMATE_MAGIC_OPTION_FAMILIES["inquisition"][4])
                   for row in right_text[1:20])):
        raise ValueError("Ultimate Magic p. 42: the deity table rows do not match the reviewed layout")
    return left[22:] + right[20:]


def verified_title_windows(blocks, expected, source):
    """Require each title and the terminal boundary once, in an uninterrupted sequence."""
    titles = [(i, " ".join(block.plain().split()).casefold())
              for i, block in enumerate(blocks) if block.kind == "title"]
    expected = [title.casefold() for title in expected]
    starts = [n for n, (_, label) in enumerate(titles) if label == expected[0]]
    if len(starts) != 1:
        raise ValueError(f"{source}: expected one {expected[0]} title")
    sequence = titles[starts[0]:starts[0] + len(expected)]
    # Include every intervening title in the match, including unknown ones.
    if ([label for _, label in sequence] != expected
            or [label for _, label in titles if label in expected] != expected):
        raise ValueError(f"{source}: incomplete or repeated title sequence")
    return [blocks[start:end] for (start, _), (end, _) in zip(sequence, sequence[1:])]


def split_named_options(blocks, family, book="ultimate-magic"):
    """Return the disjoint printed blocks (including each title), indexed by name."""
    layout = ULTIMATE_MAGIC_OPTION_FAMILIES[family] if book == "ultimate-magic" else INTRIGUE_INQUISITIONS[book]
    first, last, suffix, following, names = layout
    titles = [f"{name} {suffix}" for name in names] + [following]
    windows = verified_title_windows(blocks, titles, f"{book} pp. {first}–{last}")

    sections = {}
    for name, section in zip(names, windows):
        labels = [fp.head_of_para(block) for block in section[1:]]
        if labels.count("Granted Powers") != 1:
            raise ValueError(f"{book} {name} {suffix}: expected one Granted Powers block")
        if family == "druiddomain" and (labels[0] != "Granted Powers" or labels[-1] != "Domain Spells"
                                         or labels.count("Domain Spells") != 1):
            raise ValueError(f"{book} {name} Domain: missing introduction or final spell list")
        if family == "inquisition" and (labels[:2] != ["Deities", "Granted Powers"] or labels.count("Deities") != 1):
            raise ValueError(f"{book} {name} Inquisition: missing Deities or Granted Powers introduction")
        sections[name.casefold()] = section
    return sections


def bounded_option_section(source, entry_id, book):
    family, name = entry_id.split("/")[1:]
    if book == "blood-of-shadows":
        section = shadow_option_section(source, entry_id)
        return mark_italic_power_heads(section)
    layout = ULTIMATE_MAGIC_OPTION_FAMILIES[family] if book == "ultimate-magic" else INTRIGUE_INQUISITIONS[book]
    first, last, _, _, _ = layout
    if book == "ultimate-magic":
        offset = fp.PAGE_OFFSET[0]
        blocks = fp.read_blocks(source, first + offset, last + offset,
                                filter_lines=without_ultimate_magic_deity_table if family == "inquisition" else None)
    else:
        pages = sorted((page, folio) for page, folio in source.printed.items() if first <= folio <= last)
        if ([folio for _, folio in pages] != list(range(first, last + 1))
                or [page for page, _ in pages] != list(range(pages[0][0], pages[-1][0] + 1))):
            raise ValueError(f"{book}: could not locate each printed folio {first}–{last} once in order")
        blocks = fp.read_blocks(source, pages[0][0], pages[-1][0])
    section = split_named_options(blocks, family, book).get(name)
    if section is None:
        raise ValueError(f"{entry_id}: {book} lacks a verified section with this title")
    return section if family == "druiddomain" else mark_italic_power_heads(section)


def mark_italic_power_heads(section):
    # Named powers can be italic run-in heads. Recognize those heads
    # inside their own section even when a corrupt or missing import name hid them.
    result = [section[0]]
    for block in section[1:]:
        candidate = fp.head_candidate(block)
        if candidate:
            head, rest, bold = candidate
            if (not bold and rest and rest[0][0].lstrip().startswith(":")
                    and (ability_tag_of(head) or head == "Divine Prison")):
                block = dataclasses.replace(block, runs=[(head, True, False), *rest])
        result.append(block)
    return result


def shadow_option_section(source, entry_id):
    pages = sorted((page, folio) for page, folio in source.printed.items() if 16 <= folio <= 18)
    if [folio for _, folio in pages] != [16, 17, 18] or pages[-1][0] != pages[0][0] + 2:
        raise ValueError("Blood of Shadows: printed pp. 16–18 could not be located in order")
    # Page 18 opens with chapter prose before its first archetype. Read it
    # separately so that prose cannot become part of the blessing on p. 17.
    blocks = fp.read_blocks(source, pages[0][0], pages[1][0])
    next_title = next((b for b in fp.read_blocks(source, pages[2][0], pages[2][0]) if b.kind == "title"), None)
    if next_title is None:
        raise ValueError("Blood of Shadows p. 18: missing first archetype title")
    titles = ["Shadow (Bloodrager Bloodline)", "Shadow Subdomain (Cleric Subdomain)",
              "Shadow (Psychic Discipline)", "Shadow Blessing (Warpriest Blessing)",
              "Dusk Knight (Paladin Archetype)"]
    windows = verified_title_windows([*blocks, next_title], titles, "Blood of Shadows pp. 16–18")
    return windows[titles.index(SHADOW_OPTION_TITLES[entry_id])]


ULTIMATE_COMBAT_INQUISITIONS = {
    "ref/inquisition/black-powder": "Black Powder Inquisition",
    "ref/inquisition/spellkiller": "Spellkiller Inquisition",
}


def split_ultimate_combat_inquisitions(blocks):
    names = [*ULTIMATE_COMBAT_INQUISITIONS.values(), "ICONOCLAST (ARCHETYPE)"]
    titles = [(i, " ".join(block.plain().split()))
              for i, block in enumerate(blocks) if block.kind == "title"]
    boundaries = [i for i, (_, name) in enumerate(titles) if name in names]
    if (len(boundaries) != len(names)
            or boundaries != list(range(boundaries[0], boundaries[0] + len(names)))
            or [titles[i][1] for i in boundaries] != names):
        raise ValueError("Ultimate Combat p. 52: incomplete or repeated inquisition title sequence")
    sections = {}
    for entry_id, first, last in zip(ULTIMATE_COMBAT_INQUISITIONS, boundaries, boundaries[1:]):
        blocks_for_entry = blocks[titles[first][0]:titles[last][0]]
        labels = [fp.head_of_para(block) for block in blocks_for_entry[1:]]
        if [label for label in labels if label] != ["Deities", "Granted Powers"] or labels[:2] != ["Deities", "Granted Powers"]:
            raise ValueError(f"{entry_id}: expected one Deities block followed by one Granted Powers block")
        sections[entry_id] = blocks_for_entry
    return sections


def ultimate_combat_inquisition_section(source, entry_id):
    page = 52 + fp.PAGE_OFFSET[0]
    return split_ultimate_combat_inquisitions(fp.read_blocks(source, page, page))[entry_id]


# Champions of Purity's scan merges the end of an option with the next
# section. The start is verified against its full printed run-in title and
# the end is the first line of the next option or section in column order.
PURITY_OPTIONS = {
    "ref/ragepower/celestial-totem": (22, "Celestial Totem (Su)", (0, 278), (0, 405)),
    "ref/ragepower/greater-celestial-totem": (22, "Celestial Totem, Greater (Su)", (0, 405), (1, 296)),
    "ref/ragepower/lesser-celestial-totem": (22, "Celestial Totem, Lesser (Su)", (1, 296), (1, 453)),
    "ref/discovery/celestial-poisons": (24, "Celestial Poisons (Su)", (0, 351), (1, 315)),
    "ref/discovery/change-alignment": (24, "Change Alignment (Su)", (1, 315), (1, 531)),
    "ref/discovery/holy-bombs": (24, "Holy Bombs*", (1, 531), (1, 693)),
    "ref/discovery/ranged-baptism": (24, "Ranged Baptism (Su)", (1, 693), (1, 868)),
    "ref/discovery/greater-change-alignment": (24, "Change Alignment, Greater (Su)", (1, 927), None),
    "ref/talent/sacred-sneak-attack": (25, "Sacred Sneak Attack (Su)", (1, 729), (1, 837)),
    "ref/talent/sacrifice-self": (25, "Sacrifice Self (Ex)", (1, 837), (1, 1017)),
    "ref/talent/stem-the-flow": (25, "Stem the Flow (Su)", (1, 1017), None),
    "ref/evolution/alignment-smite": (26, "Alignment Smite (Su)", (0, 333), (1, 435)),
    "ref/evolution/sacrifice": (26, "Sacrifice (Su)", (1, 495), (1, 603)),
    "ref/evolution/celestial-appearance": (26, "Celestial Appearance (Ex)", (1, 603), (1, 976)),
    "ref/hex/aura-of-purity": (27, "Aura of Purity (Su)", (0, 459), (0, 603)),
    "ref/hex/peacebond": (27, "Peacebond (Su)", (0, 603), (0, 783)),
    "ref/hex/witchs-bounty": (27, "Witch's Bounty (Su)", (0, 837), (0, 999)),
    "ref/hex/witchs-charge": (27, "Witch's Charge (Su)", (0, 999), (1, 94)),
    "ref/hex/curse-of-nonviolence": (27, "Curse of Nonviolence (Su)", (1, 405), (1, 603)),
    "ref/hex/lay-to-rest": (27, "Lay to Rest (Sp)", (1, 603), (1, 706)),
    "ref/arcanedisc/steward-of-the-great-beyond": (27, "Steward of the Great Beyond", (1, 837), (1, 999)),
    "ref/arcanedisc/yuelrals-blessing": (27, "Yuelral's Blessing", (1, 999), None),
}


RANGED_SINGLE_OPTIONS = {
    "ref/talent/bombers-discovery": (7, "Bomber's Discovery (Su)", (1, 512), (1, 566)),
    "ref/talent/without-a-trace": (7, "Without a Trace (Ex)", (1, 566), None),
    "ref/arcana/dark-shifter": (13, "Dark Shifter (Su)", (0, 512), (0, 746)),
    "ref/arcana/pool-ray": (13, "Pool Ray", (0, 746), (1, 134)),
    "ref/arcana/ranger-trap": (13, "Ranger Trap", (1, 134), (1, 206)),
    "ref/arcana/reach-magic": (13, "Reach Magic", (1, 206), (1, 260)),
    "ref/arcana/throwing-magus": (13, "Throwing Magus", (1, 260), None),
}


PLANE_HOPPER_EXPLOITS = {
    "ref/exploit/focused-summoning": (7, "Focused Summoning (Su)", (1, 978), None),
    "ref/exploit/holy-water-jet": (8, "Holy Water Jet (Su)", (0, 96), (0, 258)),
    "ref/exploit/orderly-casting": (8, "Orderly Casting (Su)", (0, 258), (0, 434)),
    "ref/exploit/hellfire-ray": (8, "Hellfire Ray (Su)", (0, 492), (0, 618)),
    "ref/exploit/maelstrom-jump": (8, "Maelstrom Jump (Su)", (0, 618), (0, 812)),
}


@dataclass(frozen=True)
class SingleOptionRegion:
    book: str
    page: int
    head: str
    printed_label: str
    regions: tuple[tuple[int, int, int, int], ...]
    end: str
    intro: tuple[int, int, int, int] | None = None
    intro_start: str = ""
    region_folios: tuple[int, ...] = ()
    continuations: tuple[int, ...] = ()
    physical_page: int | None = None  # Verified PDF page when the scanned folio is absent from its text layer.


# PDF text rectangles (first/last x and y), verified against the printed folios.
# Seek the Taken's two rectangles continue the same paragraph across columns.
LION_TALENT_INTRO = (176, 446, 184, 238)
ANTHOLOGY_EXPLOIT_INTRO = (468, 800, 186, 240)
APG_ACID_BOMB = "ref/discovery/acid-bomb"
APG_DISTRACTING_ATTACK = "ref/talent/distracting-attack"
BALANCE_MARKED_BOMBS = {"ref/discovery/anarchic-bombs", "ref/discovery/axiomatic-bombs"}
# The Skald rage powers use inverted print titles. Ice crosses columns,
# and Tor's curse save and effect follow its eligibility sentence.
ACG_LINNORM_BOUNDS = {
    "Cairn": ("Curse of Decay", ((108, 445, 492, 672),), "none of the bonuses).", ()),
    "Crag": ("Curse of Fire", ((108, 445, 690, 816),), "gains vulnerability to fire.", ()),
    "Fjord": ("Curse of Drowning", ((108, 445, 834, 1014),), "holds its breath.", ()),
    "Ice": ("Curse of Frost", ((108, 445, 1032, 1050), (468, 800, 114, 204)), "gains vulnerability to cold.", (1,)),
    "Taiga": ("Curse of Electricity", ((468, 800, 222, 366),), "gains vulnerability to electricity.", ()),
    "Tarn": ("Curse of Death", ((468, 800, 384, 546),), "by resting.", ()),
    "Tor": ("Curse of Boiling Blood", ((468, 800, 564, 654), (468, 800, 672, 726)), "boiling blood (this is a pain effect).", (1,)),
}
ACG_LINNORM_CURSE_NAMES = {f"ref/ragepower/{kind.lower()}-linnorm-death-curse": curse
                          for kind, (curse, _, _, _) in ACG_LINNORM_BOUNDS.items()}
SINGLE_OPTION_REGIONS = {
    **{
        f"ref/ragepower/{kind.lower()}-linnorm-death-curse": SingleOptionRegion(
            "advanced-class-guide", 114, f"{kind} Linnorm Death Curse (Su)",
            f"Linnorm Death Curse, {kind} (Su):", bounds, end,
            (108, 445, 312, 330), "The following new rage powers",
            region_folios=(114,) * len(bounds), continuations=continuations,
        )
        for kind, (_, bounds, end, continuations) in ACG_LINNORM_BOUNDS.items()
    },
    APG_ACID_BOMB: SingleOptionRegion(
        "advanced-players-guide", 29, "Acid Bomb", "Acid bomb*:",
        ((108, 445, 618, 672),), "round later.", region_folios=(29,)),
    "ref/exploit/bloodline-development": SingleOptionRegion(
        "advanced-class-guide", 10, "Bloodline Development", "Bloodline Development:",
        ((108, 445, 834, 996), (108, 445, 1014, 1050), (468, 800, 582, 654), (468, 800, 672, 744)),
        "of her bloodline.", region_folios=(10, 10, 10, 10), continuations=(2,)),
    "ref/exploit/lingering-acid": SingleOptionRegion(
        "advanced-class-guide", 13, "Lingering Acid (Su)", "Lingering Acid (Su):",
        ((468, 800, 978, 1050), (108, 445, 546, 726)), "jet exploit to select this exploit.",
        region_folios=(13, 14), continuations=(1,)),
    "ref/arcanedisc/bonded-mask": SingleOptionRegion(
        "pathfinder-80-empty-graves", 26, "Bonded Mask", "Bonded Mask:",
        ((122, 445, 277, 421),), "allow saving throws.",
        (122, 445, 169, 259), "Wizards of the Cult of the Forgotten Pharaoh"),
    "ref/hkdiscipline/invoke-glyph": SingleOptionRegion(
        "pathfinder-107-scourge-of-the-godclaw", 47, "Invoke Glyph (Sp and Ex)", "Invoke Glyph (Sp and Ex):",
        ((459, 746, 410, 536),), "or symbol spells.",
        (459, 746, 356, 392), "An Order of the Glyph Hellknight"),
    "ref/hkdiscipline/seek-the-taken": SingleOptionRegion(
        "pathfinder-98-turn-of-the-torrent", 67, "Seek the Taken", "Discipline When a member of the Order of the Torrent",
        ((108, 445, 1033, 1087), (459, 793, 115, 151)), "he cannot choose the summon devil discipline."),
    "ref/talent/bardic-pretender": SingleOptionRegion(
        "pathfinder-130-city-in-the-lions-eye", 76, "Bardic Pretender (Ex)", "Bardic Pretender (Ex):",
        ((176, 446, 256, 364),), "the bardic performance ability.",
        LION_TALENT_INTRO, "The following rogue talents are designed specifically"),
    "ref/talent/sneak-training": SingleOptionRegion(
        "pathfinder-130-city-in-the-lions-eye", 76, "Sneak Training (Ex)", "Sneak Training (Ex):",
        ((176, 446, 382, 508),), "such as those with the phantom thief archetype.",
        LION_TALENT_INTRO, "The following rogue talents are designed specifically"),
    "ref/exploit/arcane-discovery": SingleOptionRegion(
        "arcane-anthology", 17, "Arcane Discovery", "Arcane Discovery:",
        ((468, 800, 258, 438),), "the discovery applies only to her wizard spells).",
        ANTHOLOGY_EXPLOIT_INTRO, "In the centuries since Old-Mage Jatembe's disappearance"),
    "ref/exploit/philanthropic-magic": SingleOptionRegion(
        "arcane-anthology", 17, "Philanthropic Magic (Su)", "Philanthropic Magic (Su):",
        ((468, 800, 456, 600),), "or until expended.",
        ANTHOLOGY_EXPLOIT_INTRO, "In the centuries since Old-Mage Jatembe's disappearance"),
    "ref/exploit/primal-magic": SingleOptionRegion(
        "arcane-anthology", 17, "Primal Magic (Sp)", "Primal Magic (Sp):",
        ((468, 800, 618, 780), (468, 800, 798, 924), (468, 800, 942, 1086)),
        "spell level equal to the spell slot expended.",
        ANTHOLOGY_EXPLOIT_INTRO, "In the centuries since Old-Mage Jatembe's disappearance"),
}


def has_single_option_region(book, entry_id):
    region = SINGLE_OPTION_REGIONS.get(entry_id)
    return region is not None and region.book == book


def region_runs(source, physical, bounds):
    """Read a rectangle before the page reader discards sidebar or margin text."""
    left_min, left_max, top_min, top_max = bounds
    lines = []
    for top, left, _, raw, _ in sorted(source.pages[physical], key=lambda part: (part[0], part[1])):
        if not (top_min <= top <= top_max and left_min <= left <= left_max) or raw.startswith(fp.SUPERSCRIPT):
            continue
        runs = [(text.replace("\x04", " "), bold, italic) for text, bold, italic in fp.runs_of(raw)]
        if lines and top - lines[-1][0] <= 4:
            lines[-1][1].append((left, runs))
        else:
            lines.append((top, [(left, runs)]))
    out = []
    for _, parts in lines:
        if out:
            out.append((" ", False, False))
        for _, runs in sorted(parts, key=lambda part: part[0]):
            out.extend(runs)
    return fp.merge_runs(out)


def unique_pdf_folio(source, folio, entry_id):
    pages = [page for page, printed in source.printed.items() if printed == folio]
    if len(pages) != 1:
        raise ValueError(f"{entry_id}: could not locate printed folio {folio} exactly once")
    return pages[0]


PURITY_INQUISITIONS = {
    "ref/inquisition/final-rest": (
        "Final Rest", (22,), ((477, 801, 621, 621), (468, 801, 639, 675),
                             (468, 801, 693, 747), (468, 801, 765, 855)),
        ("Deities", "Granted Powers", "Disrupt Animation (Sp)", "Unravel Animation (Su)"),
        "your Wisdom modifier."),
    "ref/inquisition/recovery": (
        "Recovery", (22, 23), ((468, 801, 909, 909), (468, 801, 927, 945),
                               (468, 801, 963, 1089), (107, 444, 423, 459), (107, 444, 477, 531)),
        ("Deities", "Granted Powers", "Focused Search (Ex)", "Locate Focus (Sp)"),
        "1 mile per level."),
}


def purity_inquisition_section(source, entry_id):
    """Use the visually verified right column of p. 22 and Recovery's continuation on p. 23."""
    title, folios, boxes, heads, end = PURITY_INQUISITIONS[entry_id]
    first = folios[0] + 2
    last = folios[-1] + 2
    paras = [region_runs(source, first if i < 3 else last, box) for i, box in enumerate(boxes)]
    if first != last:
        paras[2].extend([(" ", False, False), *paras.pop(3)])
    blocks = [fp.Para("title", [(title, True, False)], folios[0], 0)]
    for i, (runs, head) in enumerate(zip(paras, heads, strict=True)):
        raw = " ".join("".join(text for text, _, _ in runs).split())
        raw = re.sub(r"\bi(?=\s*(?:/2|minute|mile)\b)", "1", raw)
        if not raw.startswith(head + ":"):
            raise ValueError(f"{entry_id}: missing verified printed head {head!r}")
        text = raw[len(head) + 1:].strip()
        if i == 0 and not text.endswith("."):
            text += "."  # The run-in deity list omits a terminal stop.
        blocks.append(fp.Para("para", [(head, True, False), (": " + text, False, False)],
                              folios[-1] if i == 3 else folios[0], 0))
    if not blocks[-1].plain().endswith(end):
        raise ValueError(f"{entry_id}: the printed end boundary changed")
    return blocks


def read_apg_bomb_mark(source):
    # The two keyed sentences share lines with the surrounding Discovery rules.
    physical = unique_pdf_folio(source, 28, APG_ACID_BOMB)
    runs = region_runs(source, physical, (468, 800, 960, 1014))
    text = clean_full_printed_head("".join(part for part, _, _ in runs))
    matches = re.findall(
        r"Discoveries that modify bombs that are marked with an asterisk \(\*\) do not stack\. "
        r"Only one such discovery can be applied to an individual bomb\.", text)
    if len(matches) != 1:
        raise ValueError("Advanced Player's Guide p. 28: could not verify the bomb asterisk rule")
    INTRO_MARK_TEXT[("advanced-players-guide", APG_ACID_BOMB)] = (matches[0], 28)
    return marked_head_intro("advanced-players-guide", APG_ACID_BOMB)


def single_option_region_print(source, entry_id, page, links=(), *, region=None):
    spec = region if region is not None else SINGLE_OPTION_REGIONS[entry_id]
    if page not in (None, spec.page):
        raise ValueError(f"{entry_id}: expected printed folio {spec.page}")
    physical = spec.page + 2
    if spec.physical_page is not None:
        physical = spec.physical_page
        pages = [physical] * len(spec.regions)
    elif spec.region_folios:
        physical = unique_pdf_folio(source, spec.page, entry_id)
        pages = [unique_pdf_folio(source, folio, entry_id) for folio in spec.region_folios]
    else:
        if source.printed.get(physical) != spec.page:
            raise ValueError(f"{entry_id}: expected printed folio {spec.page} at PDF page {physical}")
        pages = [physical] * len(spec.regions)
    paras = []
    for i, (pdf_page, box) in enumerate(zip(pages, spec.regions, strict=True)):
        runs = region_runs(source, pdf_page, box)
        if i in spec.continuations:
            paras[-1].extend([(" ", False, False), *runs])
        else:
            paras.append(runs)
    raw = "".join(text for text, _, _ in paras[0])
    match = re.match(r"\s*" + r"\s+".join(re.escape(word) for word in spec.printed_label.split()), raw)
    end = clean_full_printed_head("".join(text for text, _, _ in paras[-1]))
    if not match or not end.endswith(spec.end):
        raise ValueError(f"{entry_id}: its printed start or end on p. {spec.page} changed")
    if entry_id == "ref/hkdiscipline/seek-the-taken":
        continuation = [(text.replace("when a Order", "when an Order"), bold, italic)
                        for text, bold, italic in paras[1]]
        paras = [cut_runs(paras[0], raw.index("When")) + [(" ", False, False)] + continuation]
    else:
        paras[0] = cut_runs(paras[0], match.end())
    if spec.intro:
        intro = region_runs(source, physical, spec.intro)
        intro_text = clean_full_printed_head("".join(text for text, _, _ in intro))
        if not intro_text.startswith(spec.intro_start) or not intro_text.endswith("."):
            raise ValueError(f"{entry_id}: its printed introduction on p. {spec.page} changed")
        intro_links = [(label, target) for label, target in links if label in intro_text
                       and not any(label in "".join(text for text, _, _ in para) for para in paras)]
        links = [link for link in links if link not in intro_links]
        intro_printed, intro_lost, _ = fp.print_md(fp.PrintFeature(spec.head, [intro], spec.page), intro_links, source.vocab, entry_id)
    else:
        intro_printed, intro_lost = "", []
    printed, body_lost, _ = fp.print_md(fp.PrintFeature(spec.head, paras, spec.page), list(links), source.vocab, entry_id)
    lost = intro_lost + body_lost
    if lost:
        raise ValueError(f"{entry_id}: could not place original links: {', '.join(lost)}")
    if entry_id == APG_ACID_BOMB:
        intro_printed = read_apg_bomb_mark(source)
    head = spec.printed_label.removesuffix(":") if entry_id in ACG_LINNORM_CURSE_NAMES else spec.head
    return prepend_intro(printed, intro_printed), head


def compare_single_option_region(entry, source):
    spec = SINGLE_OPTION_REGIONS[entry.id]
    (imported, span), = powers_of(entry)
    if imported != spec.head:
        raise ValueError(f"{entry.id}: the imported name differs from the verified head {spec.head!r}")
    links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", entry.body)
    printed, head = single_option_region_print(source, entry.id, first_page(entry.page), links)
    reviewed = REVIEWED.get((entry.id, span), "")
    note = f"Verified printed folio {spec.page} and bounded option text"
    if spec.intro:
        note += ", including the applicable introduction"
    if entry.id == APG_ACID_BOMB:
        note += "; opens with print's sentence about the mark (the section intro)"
    if entry.id == "ref/hkdiscipline/seek-the-taken":
        note += ". Corrects the printed article in 'when a Order' to 'when an Order'"
    if reviewed:
        note += f". Retires the resolution of #537 ({reviewed})"
    last = spec.region_folios[-1] if spec.region_folios else spec.page
    citation = str(spec.page) if last == spec.page else f"{spec.page}-{last}"
    return [dict(entry=entry.id, feature=head, anchor=fp.anchor_of(imported), shape="single", section="",
                 book=spec.book, page=citation,
                 by="", level_import="", level="", ability_tag=ability_tag_of(head),
                 verdict="differ", reviewed_537="yes" if reviewed else "", status="print", links_lost="", print=printed,
                 span_sha256=span, print_sha256=hashlib.sha256(printed.encode()).hexdigest(), note=note + ".")]


def scanned_option_window(source, entry_id, options):
    folio, head, first, last = options[entry_id]
    continues = entry_id == "ref/discovery/greater-change-alignment"

    def filter_option(page, lines):
        if continues and page == folio + 1:
            continuation = [line for line in lines if line["col"] == 0 and line["top"] in (405, 423)]
            plain = " ".join("".join(text for text, _, _ in line["runs"]) for line in continuation)
            expected = "alignment discovery and the infusion discovery before selecting this discovery."
            if len(continuation) != 2 or fp.squash(plain) != fp.squash(expected):
                raise ValueError(f"{entry_id}: could not verify the two continuation lines on p. {page}")
            return continuation
        positions = [(line["col"], line["top"]) for line in lines]
        if page != folio or positions.count(first) != 1 or (last and positions.count(last) != 1):
            raise ValueError(f"{entry_id}: could not locate its printed boundaries on p. {folio}")
        start = positions.index(first)
        stop = positions.index(last) if last else len(lines)
        if stop <= start:
            raise ValueError(f"{entry_id}: printed boundaries are out of order")
        first_line = lines[start]
        raw = "".join(text for text, _, _ in fp.ocr_paragraph(first_line["runs"]))
        title, colon, rest = raw.partition(":")
        if not colon or fp.squash(title) != fp.squash(head) or ("*" in title) != ("*" in head):
            raise ValueError(f"{entry_id}: expected {head!r} at its printed start, found {title!r}")
        return [dict(first_line, runs=[(head, True, False), (colon + rest, False, False)]),
                *lines[start + 1:stop]]

    page = folio + 2
    return fp.read_blocks(source, page, page + continues, filter_lines=filter_option)


def purity_option_window(source, entry_id):
    return scanned_option_window(source, entry_id, PURITY_OPTIONS)


def ranged_printed_single(source, entry_id, page):
    folio, head, _, _ = RANGED_SINGLE_OPTIONS[entry_id]
    if page != folio:
        raise ValueError(f"{entry_id}: cites p. {page}, printed option is on p. {folio}")
    blocks = scanned_option_window(source, entry_id, RANGED_SINGLE_OPTIONS)
    blocks.insert(0, fp.Para("title", [(head, True, False)], folio, 0))
    _, features = fp.split_print(blocks, [head])
    if len(features) != 1 or fp.namekey(fp.head_text(features[0].head)) != fp.namekey(head):
        raise ValueError(f"{entry_id}: expected one printed head on p. {folio}")
    return ranged_printed_text(entry_id, fp.print_md(features[0], [], set())[0]), head


def ranged_printed_text(entry_id, text):
    if entry_id == "ref/arcana/reach-magic":
        return re.sub(r"\bifit\b", "if it", text)
    return text


def plane_hopper_context(source, entry_id):
    greater = entry_id in {"ref/exploit/hellfire-ray", "ref/exploit/maelstrom-jump"}
    physical, col, tops, opening = ((10, 0, (456, 474), "The following greater exploits allow") if greater
                                    else (9, 1, (924, 942, 960), "The following exploits are available"))
    lines = [line for line in fp.page_lines(source, physical) if line["col"] == col and line["top"] in tops]
    text = clean_full_printed_head(" ".join("".join(part for part, _, _ in line["runs"]) for line in lines))
    if tuple(line["top"] for line in lines) != tops or not text.startswith(opening) or not text.endswith("."):
        raise ValueError(f"{entry_id}: could not verify the printed exploits introduction")
    if greater:
        text = text.replace("greater exploits", "[greater exploits](ref/class/arcanist#greater-exploits)")
    return text, physical - 2


def plane_hopper_printed_single(source, entry_id, last_page):
    folio, head, _, _ = PLANE_HOPPER_EXPLOITS[entry_id]
    if last_page != folio:
        raise ValueError(f"{entry_id}: cites p. {last_page}, printed exploit is on p. {folio}")
    blocks = scanned_option_window(source, entry_id, PLANE_HOPPER_EXPLOITS)
    blocks.insert(0, fp.Para("title", [(head, True, False)], folio, 0))
    _, features = fp.split_print(blocks, [head])
    if len(features) != 1 or fp.namekey(fp.head_text(features[0].head)) != fp.namekey(head):
        raise ValueError(f"{entry_id}: expected one printed exploit on p. {folio}")
    printed = fp.print_md(features[0], [], set())[0]
    return prepend_intro(printed, plane_hopper_context(source, entry_id)[0]), head


def purity_printed_context(source, entry_id):
    regions = {
        "holy-bombs": (0, 260, 278, "Discoveries marked"),
        "greater-change-alignment": (1, 891, 909, "The following discovery is available"),
        "alignment-smite": (0, 297, 315, "The following evolution costs 2 points"),
        "sacrifice": (1, 458, 477, "The following evolutions cost 3 points"),
        "celestial-appearance": (1, 458, 477, "The following evolutions cost 3 points"),
        "witchs-bounty": (0, 783, 819, "Starting at 10th level"),
        "witchs-charge": (0, 783, 819, "Starting at 10th level"),
        "curse-of-nonviolence": (1, 369, 387, "Starting at 18th level"),
        "lay-to-rest": (1, 369, 387, "Starting at 18th level"),
    }
    slug = entry_id.rsplit("/", 1)[1]
    if slug not in regions:
        return ""
    folio = PURITY_OPTIONS[entry_id][0]
    col, start, stop, opening = regions[slug]
    lines = [line for line in fp.page_lines(source, folio + 2)
             if line["col"] == col and start <= line["top"] <= stop]
    paragraph = " ".join("".join(part for part, _, _ in fp.ocr_paragraph(line["runs"])).strip()
                         for line in lines)
    if (not lines or lines[0]["top"] != start or lines[-1]["top"] != stop
            or not paragraph.startswith(opening) or not paragraph.endswith(".")):
        raise ValueError(f"{entry_id}: could not verify its shared rule on p. {folio}: {paragraph!r}")
    if entry_id.startswith("ref/evolution/"):
        heading = "2-Point Evolution" if slug == "alignment-smite" else "3-Point Evolutions"
        return f"{heading}: {paragraph}"
    if " major hexes " in paragraph:
        return paragraph.replace("major hexes", "[major hexes](ref/class/witch#major-hex)")
    if " grand hexes " in paragraph:
        return paragraph.replace("grand hexes", "[grand hexes](ref/class/witch#grand-hex)")
    return paragraph.replace("(*)", r"(\*)")


def purity_printed_single(source, entry_id, page):
    folio, head, _, _ = PURITY_OPTIONS[entry_id]
    if page != folio:
        raise ValueError(f"{entry_id}: cites p. {page}, printed option is on p. {folio}")
    blocks = purity_option_window(source, entry_id)
    blocks.insert(0, fp.Para("title", [(head, True, False)], folio, 0))
    _, features = fp.split_print(blocks, [head])
    if len(features) != 1 or fp.namekey(inverted(fp.head_text(features[0].head))) != fp.namekey(head):
        raise ValueError(f"{entry_id}: expected one printed head on p. {folio}")
    printed = fp.print_md(features[0], [], set())[0]
    return prepend_intro(printed, purity_printed_context(source, entry_id)), head


def read_purity_bomb_mark(source):
    entry_id = "ref/discovery/holy-bombs"
    purity_option_window(source, entry_id)  # Require the star on the printed head.
    INTRO_MARK_TEXT[("champions-of-purity", "discovery")] = (purity_printed_context(source, entry_id), 24)
    MARKED_HEAD_ENTRIES.add(entry_id)


ALCHEMIST_DISCOVERY = "ref/invtalent/alchemist-discovery"


def alchemist_discovery_sections(guide, anthology):
    def folio(source, page):
        if source is None:
            raise ValueError("both print sources are required for Alchemist Discovery")
        physical = [number for number, printed in source.printed.items() if printed == page]
        if len(physical) != 1:
            raise ValueError(f"expected one printed folio {page} for Alchemist Discovery")
        return fp.read_blocks(source, physical[0], physical[0])

    main_head = "Alchemist Discovery (Ex)"
    guide_blocks = folio(guide, 32)
    starts = [i for i, block in enumerate(guide_blocks)
              if block.plain().strip().startswith(main_head + ":")]
    if (len(starts) != 1 or starts[0] + 1 == len(guide_blocks)
            or not guide_blocks[starts[0] + 1].plain().strip().startswith("Amazing Inspiration (Ex):")):
        raise ValueError("Advanced Class Guide p. 32: could not bound Alchemist Discovery")
    main = " ".join(guide_blocks[starts[0]].plain().split()).partition(": ")[2]

    fp.configure_book("arcane-anthology")
    try:
        anthology_blocks = folio(anthology, 23)
    finally:
        fp.configure_book("advanced-class-guide")
    starts = [i for i, block in enumerate(anthology_blocks)
              if block.plain().strip().startswith("Investigators can choose any of these discoveries")]
    if (len(starts) != 1 or starts[0] + 1 == len(anthology_blocks)
            or not anthology_blocks[starts[0] + 1].plain().strip().startswith("Eldritch Enhancement (Su):")):
        raise ValueError("Arcane Anthology p. 23: could not bound Anointings eligibility")
    paragraph = " ".join(anthology_blocks[starts[0]].plain().split())
    parts = re.split(r"(?<=\.) ", paragraph)
    if (len(parts) != 5 or not parts[1].startswith("Clerics with ") or not parts[2].startswith("Transmuter wizards ")
            or not parts[3].startswith("Witches with ") or not parts[4].startswith("In each of these cases, ")
            or not parts[4].endswith("for all relevant anointing calculations.")):
        raise ValueError("Arcane Anthology p. 23: unexpected selecting-class paragraph")
    secondary = parts[0] + " " + parts[4]
    return main_head, main, secondary


def compare_alchemist_discovery(entry, guide, anthology):
    title, main, anointings = alchemist_discovery_sections(guide, anthology)
    main_links, secondary_links = (re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text)
                                   for text in entry.body.split("### Anointings", 1))
    if len(main_links) != 10 or secondary_links != [("anointing", "ref/ability/annointings")]:
        raise ValueError("Alchemist Discovery: unexpected discovery or Anointings links")
    main, missing_main = fp.apply_links(main, main_links)
    anointings, missing_anointing = fp.apply_links(anointings, secondary_links)
    if missing_main or missing_anointing:
        raise ValueError("Alchemist Discovery: a printed choice or anointing link is missing")
    (imported, span), = powers_of(entry)
    if imported != title:
        raise ValueError("Alchemist Discovery: unexpected imported power name")
    base = dict(entry=entry.id, section="", level_import="", level="", by="", verdict="agree",
                reviewed_537="", status="print", links_lost="")
    return [
        dict(base, feature=title, anchor="alchemist-discovery", shape="multi", book="advanced-class-guide",
             page="32", ability_tag="Ex", span_sha256=span, print=main,
             print_sha256=hashlib.sha256(main.encode()).hexdigest(),
             note="Bounded by Alchemist Discovery and Amazing Inspiration on printed p. 32."),
        dict(base, feature="Anointings", anchor="anointings", shape="section", book="arcane-anthology",
             page="23", ability_tag="", span_sha256="", print=anointings,
             print_sha256=hashlib.sha256(anointings.encode()).hexdigest(),
             note="The investigator access and class-level rule come from the selecting-class paragraph on p. 23."),
    ]
# Scan coordinates in column order. A missing stop means the verified end
# of the column, including entries that start below a separate sidebar.
BLOOD_MOON_OPTIONS = {
    "ref/ragepower/armor-ripper": (13, "Armor Ripper", 0, 765, 819),
    "ref/ragepower/boars-charge": (13, "Boar's Charge", 0, 819, 891),
    "ref/ragepower/deathless-frenzy": (13, "Deathless Frenzy", 0, 891, 1017),
    "ref/ragepower/disemboweling-tusks": (13, "Disemboweling Tusks", 0, 1017, None),
    "ref/ragepower/fueled-by-vengeance": (13, "Fueled by Vengeance", 1, 855, 963),
    "ref/ragepower/savage-intuition": (13, "Savage Intuition", 1, 963, None),
    "ref/hex/cursed-wound": (15, "Cursed Wound", 0, 675, 981),
    "ref/hex/swamps-grasp": (15, "Swamp's Grasp", 0, 981, None),
    "ref/discovery/psychoactive-bomb": (15, "Psychoactive Bomb*", 1, 603, 830),
    "ref/hex/animal-skin": (15, "Animal Skin", 1, 891, 963),
    "ref/hex/delicious-fright": (15, "Delicious Fright", 1, 963, None),
    "ref/talent/disease-use": (19, "Disease Use", 0, 819, 963),
    "ref/talent/face-in-the-crowd": (19, "Face in the Crowd", 0, 963, None),
    "ref/talent/quick-scrounge": (19, "Quick Scrounge", 1, 855, 1017),
    "ref/talent/scavenger": (19, "Scavenger", 1, 1017, None),
    "ref/arcana/aquatic-agility": (21, "Aquatic Agility (Su)", 0, 369, 477),
    "ref/arcana/arcane-scent": (21, "Arcane Scent (Ex)", 0, 477, 657),
    "ref/arcana/natural-spell-combat": (21, "Natural Spell Combat (Ex)", 0, 657, 999),
    "ref/arcana/spell-trickery": (21, "Spell Trickery (Ex)", 0, 999, None),
    "ref/arcana/spell-scars": (21, "Spell-Scars (Ex)", 1, 891, None),
    "ref/arcanedisc/werewolf-shape": (25, "Werewolf Shape", 1, 476, 670),
}

# The letter spacing in these shaded boxes makes word-level OCR repairs
# ambiguous. These transcriptions are tied to their exact bounded text layers.
BLOOD_MOON_BOXES = {
    "ref/discovery/psychoactive-bomb": (
        "857e25bc3670fdf592ac1b69cb107e7e506cc5e9e51238d2202aafca6eaf8bf7",
        "Psychoactive bombs are mixed with neurotoxic extracts that heighten certain sensations. "
        "A creature struck by a psychoactive bomb takes a −1 penalty on saving throws against charm, emotion, "
        "fear, and pain effects, and the DC for Intimidate checks against the victim decreases by 2. "
        "This effect lasts for 1 hour per alchemist level. These penalties do not stack, and a creature "
        "can only be affected by a single psychoactive bomb at a time. A psychoactive bomb deals "
        "1d6 fewer hit points of damage than normal. An alchemist must be at least 6th level before selecting this discovery.",
    ),
    "ref/arcanedisc/werewolf-shape": (
        "a3f100404fc016b9810f4038c32482117366c5edc3f65aebb0c5906d50d0c05f",
        "When you cast beast shape IV or shapechange, you can choose to take the shape of a werewolf in addition "
        "to the other shapes available. While in werewolf shape, you gain all the effects of the werewolf template "
        "instead of the spell's normal benefits. You act in all respects as a natural lycanthrope for the duration "
        "of the spell, including the ability to inflict the curse of lycanthropy using the spell's save DC. "
        "You must be at least a 15th-level wizard to select this arcane discovery.",
    ),
}


def blood_moon_option_window(source, entry_id):
    folio, heading, col, start, stop = BLOOD_MOON_OPTIONS[entry_id]

    def filter_option(page, lines):
        column = [line for line in lines if line["col"] == col]
        tops = [line["top"] for line in column]
        if page != folio or tops.count(start) != 1 or (stop is not None and tops.count(stop) != 1):
            raise ValueError(f"{entry_id}: could not locate its printed boundaries on p. {folio}")
        index = tops.index(start)
        end = tops.index(stop) if stop is not None else len(column)
        first = column[index]
        raw = "".join(text for text, _, _ in fp.ocr_paragraph(first["runs"]))
        title, colon, body = raw.partition(":")
        title = title.rstrip().replace("'''", "*") if entry_id == "ref/discovery/psychoactive-bomb" else title
        if not colon or fp.squash(title) != fp.squash(heading) or ("*" in title) != ("*" in heading):
            raise ValueError(f"{entry_id}: expected {heading!r} on p. {folio}, found {title!r}")
        return [dict(first, runs=[(heading, True, False), (colon + body, False, False)]), *column[index + 1:end]]

    page = folio + fp.PAGE_OFFSET[0]
    blocks = fp.read_blocks(source, page, page, filter_lines=filter_option)
    if entry_id in BLOOD_MOON_BOXES:
        expected, transcription = BLOOD_MOON_BOXES[entry_id]
        text = " ".join(" ".join(block.plain().split()) for block in blocks)
        if hashlib.sha256(text.encode()).hexdigest() != expected:
            raise ValueError(f"{entry_id}: letter-spaced box changed on p. {folio}")
        runs = [(part, False, i % 2 == 1) for i, part in enumerate(
            re.split(r"\b(beast shape IV|shapechange)\b", ": " + transcription))]
        return [fp.Para("para", [(heading, True, False), *runs], folio, col)]
    return blocks


def blood_moon_printed_context(source, entry_id):
    region = {
        "ragepower": (0, (729, 747), "The following barbarian rage powers"),
        "talent": (0, (783, 801), "Wererat-kin and wererats have access"),
        "arcana": (0, (333, 351), "The following magus arcana"),
        "arcanedisc": (1, (423, 441, 459), "The following arcane discovery"),
        "discovery": (1, (531, 549, 567, 585), "The following alchemist discovery"),
        "hex": (0, (567, 585, 639, 657), "The following witch hexes"),
    }
    family = entry_id.split("/")[1]
    folio = BLOOD_MOON_OPTIONS[entry_id][0]
    col, rows, opening = region[family]
    major = entry_id in {"ref/hex/animal-skin", "ref/hex/delicious-fright"}
    if major:
        col, rows, opening = 1, (855, 873), "The following major hexes"
    lines = [line for line in fp.page_lines(source, folio + fp.PAGE_OFFSET[0])
             if line["col"] == col and line["top"] in rows]
    paragraph = " ".join(" ".join("".join(text for text, _, _ in line["runs"]).split()) for line in lines)
    if family in {"arcanedisc", "discovery"}:
        # The sidebar face breaks words apart in the text layer.
        if family == "arcanedisc":
            paragraph = paragraph.replace("0", "o")
        repairs = {
            "T h e fo l l owi n g a rca n e d iscovery is co m m o n a m o n g":
                "The following arcane discovery is common among",
            "a n d t h o s e w h o": "and those who", "with t h e m .": "with them.",
            "a lchemist d iscovery": "alchemist discovery", "sca lehea rts": "scalehearts",
            'ma rked with a n asterisk ("\')': r"marked with an asterisk (\*)",
        }
        for bad, good in repairs.items():
            paragraph = paragraph.replace(bad, good)
    if tuple(line["top"] for line in lines) != rows or not paragraph.startswith(opening) or not paragraph.endswith("."):
        raise ValueError(f"{entry_id}: could not verify its shared rules on p. {folio}: {paragraph!r}")
    if major:
        paragraph = paragraph.replace("using major hexes", "using [major hexes](ref/class/witch#major-hex)")
    elif family == "hex":
        # The introductory description precedes the separate Hexes selection rule.
        paragraph = paragraph.replace("kin. The following hexes", "kin.\n\nThe following hexes")
    if family == "ragepower":
        paragraph = paragraph.replace("wereboar-kin", "[wereboar-kin](ref/race/skinwalker)")
    return paragraph


def read_blood_moon_bomb_mark(source):
    entry_id = "ref/discovery/psychoactive-bomb"
    blood_moon_option_window(source, entry_id)
    INTRO_MARK_TEXT[("blood-of-the-moon", "discovery")] = (blood_moon_printed_context(source, entry_id), 15)
    MARKED_HEAD_ENTRIES.add(entry_id)


def blood_moon_printed_single(source, entry_id, page):
    folio, head, *_ = BLOOD_MOON_OPTIONS[entry_id]
    if page != folio:
        raise ValueError(f"{entry_id}: cites p. {page}, printed option is on p. {folio}")
    blocks = blood_moon_option_window(source, entry_id)
    blocks.insert(0, fp.Para("title", [(head, True, False)], folio, 0))
    _, features = fp.split_print(blocks, [head])
    if len(features) != 1 or fp.namekey(fp.head_text(features[0].head)) != fp.namekey(head):
        raise ValueError(f"{entry_id}: expected one printed head on p. {folio}")
    printed = fp.print_md(features[0], [], set())[0]
    if entry_id == "ref/talent/disease-use":
        # The entry links the disease to its rules, in place of this page reference.
        printed = printed.replace(" (Pathfinder RPG Core Rulebook 557)", "")
    return prepend_intro(printed, blood_moon_printed_context(source, entry_id)), head


def compare_ultimate_combat_inquisition(entry, section, vocab, base):
    opening, powers = fp.split_print(section, ["Deities", "Granted Powers"])
    if opening or [fp.head_text(power.head) for power in powers] != ["Deities", "Granted Powers"]:
        raise ValueError(f"{entry.id}: unexpected text or power inside its printed section")
    imported = re.fullmatch(r"\*\*Associated Deities\*\*\s+\*\*Details:\*\* (.+?)\s+"
                            r"\*\*Granted Powers\*\*\s+\*\*Ability:\*\* (.+)", entry.body.strip(), re.S)
    if imported is None:
        raise ValueError(f"{entry.id}: unexpected import structure")

    def compare_text(text):
        return norm(text).replace("–", "-").replace("’", "'").rstrip(".")

    rows = []
    for power, original in zip(powers, imported.groups()):
        label = fp.head_text(power.head)
        links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", original)
        printed, lost, _ = fp.print_md(power, links, vocab, entry.id)
        if (lost or set(links) != set(re.findall(r"\[([^\]]+)\]\(([^)]+)\)", printed))
                or compare_text(printed) != compare_text(original)):
            raise ValueError(f"{entry.id}: {label} differs from its imported text or links")
        rows.append(dict(base, shape="section", book=entry.book, page="52", feature=label,
                         anchor=fp.anchor_of(label), verdict="agree", status="print", print=printed,
                         print_sha256=hashlib.sha256(printed.encode()).hexdigest(), span_sha256="",
                         note="Matched the original entry within its own printed title boundaries."))
    return rows


def link_anger_rage(rows):
    printed = next((r for r in rows if r["anchor"] == "divine-anger" and r["status"] in SETTLED), None)
    imported = next((r for r in rows if r["anchor"] == "rage" and r["status"] == "hold"), None)
    phrase = "rage like a [barbarian](ref/class/barbarian)"
    # The reviewed import repeats Core Rulebook Rage, while Divine Anger prints
    # its own use limit and which rage powers apply.
    if (printed and imported and not imported["print"] and printed["print"].count(phrase) == 1
            and imported["span_sha256"] == "0a36887b08855a000dd80b88ba55a12f770ef2fca3a452e1ad85531adb12df4e"):
        printed["print"] = printed["print"].replace(phrase, "[rage](ref/class/barbarian#rage)" + phrase[4:])
        printed["print_sha256"] = hashlib.sha256(printed["print"].encode()).hexdigest()
        imported.update(status="print", note="The import repeats Core Rulebook p. 31. Divine Anger links to Rage and keeps its own printed limits.")


ULTIMATE_MAGIC_SPELL_NAMES = {
    "ref/druiddomain/mountain": {"fist of stone": "stone fist", "suffocate": "suffocation"},
    "ref/druiddomain/plains": {"worldwave": "world wave"},
    "ref/druiddomain/serpent": {"snakestaff": "snake staff"},
}
DOMAIN_SPELL_LEVELS = ("1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th")


def domain_spell_key(text: str) -> str:
    return " ".join(text.replace("’", "'").split()).casefold()


@lru_cache(maxsize=4)
def spell_targets_by_title(corpus: Path) -> dict[str, set[str]]:
    targets = {}
    for path in (corpus / "entries" / "spell").glob("*.md"):
        front, _ = fp.split_entry(path.read_text(encoding="utf-8"))
        data = tomllib.loads(front)
        if data["kind"] == "spell":
            targets.setdefault(domain_spell_key(data["title"]), set()).add(data["id"])
    return targets


def printed_ultimate_magic_domain_spells(text: str) -> list[tuple[str, str]] | None:
    """Read all nine levels. The marks after names are the book's source references."""
    text = " ".join(text.replace("’", "'").split())
    if not text.startswith("Domain Spells: ") or not text.endswith("."):
        return None
    parts = re.split(r"(?:^|,\s*)(\d+(?:st|nd|rd|th))—\s*", text[len("Domain Spells: "):-1])
    if parts[0] or tuple(parts[1::2]) != DOMAIN_SPELL_LEVELS:
        return None
    spells = []
    for item in parts[2::2]:
        match = re.fullmatch(r"([^*()]+?)(?:\s*\*{1,2})?(?: (\([^()]+\)))?", item.strip())
        if not match:
            return None
        name = match[1].strip()
        # The italic f in fly is detached in the p. 34 PDF text layer.
        spells.append(("fly" if name == "f ly" else name, match[2] or ""))
    return spells


def domain_spell_list(body: str) -> tuple[str, list[str]] | None:
    """Keep a domain's list separate from its named powers."""
    parts = re.split(r"(?m)^\*\*Domain Spells:?\*\*[ \t]*\n", body)
    if len(parts) != 2:
        return None
    prose, spells = parts
    rows = [re.fullmatch(r"(\d+)\. (.+)", line) for line in spells.strip().splitlines()]
    if len(rows) != 9 or any(row is None for row in rows):
        return None
    numbers = [int(row[1]) for row in rows]
    if numbers != [1] * 9 and numbers != list(range(1, 10)):
        return None
    return prose, [row[2] for row in rows]


def linked_ultimate_magic_domain_spells(entry_id: str, body: str, printed: str,
                                        targets: dict[str, set[str]]) -> str | None:
    """Match spells and qualifiers in order, then resolve each name to one corpus spell."""
    listed = domain_spell_list(body)
    spells = printed_ultimate_magic_domain_spells(printed)
    if listed is None or spells is None:
        return None
    aliases = ULTIMATE_MAGIC_SPELL_NAMES.get(entry_id, {})
    result = []
    for (name, qualifier), existing in zip(spells, listed[1]):
        match = re.fullmatch(r"(?:\[([^\]]+)\]\((ref/spell/[\w-]+)\)|([^()]+?))(?: (\([^()]+\)))?", existing)
        if not match:
            return None
        existing_name, prior_target, plain_name, prior_qualifier = match.groups()
        key = domain_spell_key(name)
        canonical = aliases.get(key, key)
        prior_name = domain_spell_key(existing_name or plain_name)
        if (aliases.get(prior_name, prior_name) != canonical
                or domain_spell_key(prior_qualifier or "") != domain_spell_key(qualifier)):
            return None
        choices = targets.get(canonical, set())
        if len(choices) != 1:
            return None
        target, = choices
        if prior_target and prior_target != target:
            return None
        result.append(f"1. [{name}]({target})" + (f" {qualifier}" if qualifier else ""))
    return "\n".join(result)


SERPENT_VENOM_TRADE = {"replaces": "Venom immunity", "feature": "venom-immunity"}


def serpent_venom_trade_in_print(entry, blocks) -> bool:
    """Allow the single stored Serpent trade whose full sentence is in its own power."""
    if (entry.id != "ref/druiddomain/serpent"
            or entry.data["fields"].get("trades") != [SERPENT_VENOM_TRADE]
            or TRADE_LABEL.findall(entry.body) != ["**Replaces:**"]
            or not re.search(r"(?m)^\*\*Replaces:\*\* Venom immunity$", entry.body)):
        return False
    powers = [block for block in blocks if fp.head_of_para(block) == "Venom Immunity (Ex)"]
    return len(powers) == 1 and powers[0].plain().rstrip().endswith("This replaces venom immunity.")


HEADING_FAMILIES = {"evolution", "unchevolution"}  # ruling 61
GROUP_LINE_ENTRIES = {
    "ref/phrenicamp/dispelling-pulse",
    "ref/phrenicamp/dual-amplification",
    "ref/phrenicamp/mimic-metamagic",
    "ref/phrenicamp/space-rending-spell",
    "ref/phrenicamp/subordinate-spell",
    "ref/phrenicamp/synaptic-shock",
    "ref/phrenicamp/turning-shield",
}
MAJOR_AMPLIFICATIONS_LINE = (
    "At 11th level and every 4 levels thereafter, a psychic can choose one of the following major "
    "amplifications in place of a phrenic amplification."
)


def has_printed_group_line(book: str, entry_id: str) -> bool:
    return entry_id in GROUP_LINE_ENTRIES or (book == "occult-realms" and entry_id.startswith("ref/trick/"))


def major_amplifications_group_line(text: str) -> bool:
    normalized = re.sub(r"\s+", " ", text).strip()
    return normalized.startswith("Major Amplifications: " + MAJOR_AMPLIFICATIONS_LINE)
INTRO_MARKS_BOOKS = ("ultimate-magic", "advanced-class-guide", "core-rulebook", "pathfinder-unchained")
FAMILY_WORDS = (("investigator", "invtalent"), ("slayer", "slayertalent"), ("rage power", "ragepower"), ("bloodrage", "ragepower"), ("discover", "discovery"), ("hex", "shamanhex"), ("deed", "swashdeed"), ("arcana", "arcana"), ("evolution", "evolution"))
def elemental_totem_print(source, entry, links=()):
    """Follow the p. 10 right column across the page turn to the next section on p. 11."""
    first_page, = (n for n, printed in source.printed.items() if printed == 10)
    first = [raw for _, x, _, raw, _ in sorted(source.pages[first_page]) if x >= 460]
    second = [raw for _, x, _, raw, _ in sorted(source.pages[first_page + 1]) if x < 450]
    lines = first + second
    start, = (i for i, line in enumerate(first) if line.strip().startswith("All barbarians seeking"))
    stop, = (i for i, line in enumerate(lines) if "suli race traits" in line.casefold())
    groups = {}
    key = ""
    groups[key] = []
    for line in lines[start:stop]:
        head = re.match(r"<i>([^<]+ \((?:Su|Ex)\))</i>:\s*(.*)", line)
        if head:
            key, line = head.groups()
            if key in groups:
                raise ValueError(f"duplicate totem heading {key}")
            groups[key] = []
        groups[key].append(line.strip())
    if len(groups) != 10:
        raise ValueError("incomplete elemental totem section")
    head, = (name for name in groups if fp.namekey(fp.ABILITY_TAG.sub("", name)) == fp.namekey(inverted(entry.title))
             or fp.namekey(fp.ABILITY_TAG.sub("", name)) == fp.namekey(entry.title))
    paras = [fp.runs_of(" ".join(groups[name])) for name in ("", head)]
    feature = fp.PrintFeature(head, paras, 10)
    text, _, _ = fp.print_md(feature, links, source.vocab, entry.id)
    return text, head


class IntroMarkMap:
    """Resolve marked-head intro sentences from print, by family or explicit rule."""

    def __init__(self, bk, marker=None, prefer=None):
        self.by_family = {}
        self.text, self.page = "", 0
        best = None
        marker_re = re.compile(r"(?<!\w)" + re.escape(marker) + r"(?!\w)", re.I) if marker else None
        for block in fp.read_blocks(bk, 1, max(bk.pages)):
            if block.kind != "para":
                continue
            text = " ".join(block.plain().split())
            sentences = re.split(r"(?<=[.!?])\s+", text)
            if "asterisk" in text.casefold():
                for i, sentence in enumerate(sentences):
                    if "marked with" in sentence.casefold() and "asterisk" in sentence.casefold():
                        family = next((fam for word, fam in FAMILY_WORDS if word in text.casefold()), None)
                        if family and family not in self.by_family:
                            self.by_family[family] = (" ".join(sentences[i:]).strip(), block.page)
                        break
            if marker_re and marker_re.search(text):
                at = next(i for i, sentence in enumerate(sentences) if marker_re.search(sentence))
                candidate = (" ".join(sentences[at:]).strip(), block.page)
                if best is None or (prefer and prefer.casefold() in candidate[0].casefold()):
                    best = candidate
                if prefer and prefer.casefold() in candidate[0].casefold():
                    break
        if best:
            self.text, self.page = best

def distant_realms_talent_intro(bk, entry_id: str, marked: bool) -> str:
    """Read the eligibility sentence and, for a starred talent, its attack timing rule."""
    family, slug = entry_id.split("/")[1:]
    if family not in {"talent", "slayertalent"} or slug not in {"aligned-sneak-attack", "sever-alignment"}:
        return ""
    marker = "The following talents are available to rogues, slayers, and unchained rogues"
    intro = IntroMarkMap(bk, marker, "made before the attack roll").text
    eligibility, separator, timing = intro.replace("’", "'").partition(" A talent marked with an asterisk")
    if not separator or not timing.endswith("made before the attack roll."):
        raise ValueError("Distant Realms p. 13: incomplete rogue and slayer talent introduction")
    return eligibility + "\n\n" + (separator.lstrip() + timing).replace("(*)", r"(\*)") if marked else eligibility


class GroupMap:
    """Ruling 61, per book: every group heading of the book with its intro sentence ("2-Point Evolutions: The following evolutions cost 2
    points from the eidolon's evolution pool.") and the printed page it stands on, from one read of the whole book. The group of a power is
    the last heading above its head in reading order."""

    def __init__(self, bk):
        self.blocks = fp.read_blocks(bk, 1, max(bk.pages))
        self.headings: list[tuple[int, str, int]] = []                         # (index of the title block, text, printed page)
        for i, b in enumerate(self.blocks):
            if b.kind == "para":
                line, _, _ = fp.print_md(fp.PrintFeature("", [b.runs], b.page, False), [], set())
                if major_amplifications_group_line(line.strip()):
                    self.headings.append((i, re.sub(r"\s+", " ", line).strip(), b.page))
                continue
            if i + 1 >= len(self.blocks):
                continue
            nxt = self.blocks[i + 1]
            if b.kind == "title" and nxt.kind == "para":
                text, _, _ = fp.print_md(fp.PrintFeature("", [nxt.runs], nxt.page, False), [], set())
                if text.strip().startswith("The following"):
                    self.headings.append((i, f"{re.sub(chr(10), ' ', b.plain()).strip()}: {text.strip()}", b.page))

    def of(self, title: str, page: int) -> tuple[str, int] | None:
        """(the heading paragraph, its page) for the power printed as `title` on the cited page or next to it, or None."""
        want = fp.namekey(title)
        at = next((i for i, p in enumerate(self.blocks) if p.kind == "para" and abs(p.page - page) <= 1
                   and (c := fp.head_candidate(p)) and fp.namekey(c[0]) == want), None)
        if at is None:
            return None
        before = [h for h in self.headings if h[0] < at]
        if not before or self.blocks[at].page - before[-1][2] > 6:
            return None
        return before[-1][1], before[-1][2]


GMAPS: dict[int, GroupMap] = {}


def group_map(bk) -> GroupMap:
    if id(bk) not in GMAPS:
        GMAPS[id(bk)] = GroupMap(bk)
    return GMAPS[id(bk)]


ADVANCED_RACE_GUIDE_EVOLUTIONS = {
    "ref/evolution/shadow-blend", "ref/evolution/shadow-form",
}


def advanced_race_guide_evolution_group(bk) -> tuple[str, int]:
    """Read the two evolution group boundaries from the left column of printed p. 111."""
    import html

    runs = [(top, left, raw) for top, left, _font, raw, _width in bk.pages[112]
            if left < 450 and 440 <= top <= 520]
    expected = ["New Evolutions", "The following evolutions are available to all summoners.", "2-Point Evolutions"]
    lines = [(top, re.sub(r"\s+", " ", html.unescape(re.sub(r"</?[bi]>", "", raw))).strip())
             for top, _left, raw in runs]
    boundaries = []
    for title in expected:
        found = [(top, text) for top, text in lines if text == title]
        if len(found) != 1:
            raise ValueError(f"Advanced Race Guide p. 111 expected one {title!r} group boundary, found {len(found)}")
        boundaries.append(found[0])
    if not (boundaries[0][0] < boundaries[1][0] < boundaries[2][0]):
        raise ValueError(f"Advanced Race Guide p. 111 evolution group boundaries changed: {boundaries!r}")
    return "## New Evolutions\n\nThe following evolutions are available to all summoners.\n\n## 2-Point Evolutions", 111


LEGACY_FIRST_WORLD_UNCHEVOLUTIONS = {
    "ref/unchevolution/shared-evolution": "1-Point Evolution",
    "ref/unchevolution/extra-feat": "2-Point Evolutions",
    "ref/unchevolution/shared-slot": "2-Point Evolutions",
}


LEGACY_FIRST_WORLD_CURSES = {
    "ref/oraclecurse/pranked": (10, "Pranked", "Whimsy (Oracle Mystery)"),
    "ref/oraclecurse/reclusive": (22, "Reclusive", "Sorrow (Psychic Discipline)"),
}


def legacy_first_world_curse_blocks(bk, entry_id: str) -> list:
    """Expose a boxed curse as a single feature bounded by its two printed headings."""
    page, name, end = LEGACY_FIRST_WORLD_CURSES[entry_id]
    pdf_pages = [number for number, printed in bk.printed.items() if printed == page]
    if len(pdf_pages) != 1:
        raise ValueError(f"Legacy of the First World p. {page}: cannot locate printed page")
    pdf_page = pdf_pages[0]
    blocks = fp.read_blocks(bk, pdf_page, pdf_page)
    start_key = fp.squash(f"{name} (Oracle Curse)")
    end_key = fp.squash(end)
    starts = [i for i, block in enumerate(blocks)
              if block.kind == "title" and fp.squash(block.plain()) == start_key]
    if len(starts) != 1:
        raise ValueError(f"Legacy of the First World p. {page}: cannot locate {name} heading")
    start = starts[0]
    stop = next((i for i in range(start + 1, len(blocks)) if blocks[i].kind == "title"), len(blocks))
    body = blocks[start + 1:stop]
    col = blocks[start].col
    if (stop == len(blocks) or fp.squash(blocks[stop].plain()) != end_key
            or not body or any(block.col != col for block in body)):
        raise ValueError(f"Legacy of the First World p. {page}: {name} region boundaries changed")
    prose = " ".join(block.plain() for block in body)
    if any(not re.search(rf"\b{level}th\s+level\b", prose, re.I) for level in (5, 10, 15)):
        raise ValueError(f"Legacy of the First World p. {page}: {name} progression incomplete")
    return [fp.Para("para", [(name, True, False)], page, col), *body]


def legacy_first_world_unchevolution_group(bk, entry_id: str) -> tuple[str, int]:
    """Extract p. 19's evolution heading and matching cost sentence from the page text."""
    subgroup = LEGACY_FIRST_WORLD_UNCHEVOLUTIONS.get(entry_id)
    if subgroup is None:
        raise ValueError(f"Legacy of the First World p. 19: unsupported Unchained evolution {entry_id!r}")
    # read_blocks page 21 is printed p. 19 and joins the two-column
    # paragraph and the split small-cap headings in their actual reading order.
    blocks = fp.read_blocks(bk, 21, 21)
    titles = [(i, " ".join(b.plain().split())) for i, b in enumerate(blocks) if b.kind == "title"]

    def unique_title(wanted: str, label: str) -> int:
        found = [i for i, text in titles if text.casefold() == wanted.casefold()]
        if len(found) != 1:
            raise ValueError(f"Legacy of the First World p. 19 expected one {label}, found {len(found)}")
        return found[0]

    heading_at = unique_title("EVOLUTIONS", "Evolutions heading")
    group_at = unique_title(subgroup, f"{subgroup!r} heading")
    heading = next(text for i, text in titles if i == heading_at).title()
    group_title = next(text for i, text in titles if i == group_at).title()
    if group_at <= heading_at:
        raise ValueError(f"Legacy of the First World p. 19 {subgroup!r} is outside Evolutions")
    first_subgroup = min((i for i, title in titles if i > heading_at and title.casefold() in
                          {"1-point evolution", "2-point evolutions"}), default=group_at)
    intro_candidates = [b for b in blocks[heading_at + 1:first_subgroup] if b.kind == "para"]
    if len(intro_candidates) != 1:
        raise ValueError(f"Legacy of the First World p. 19 expected one Evolutions intro paragraph, found {len(intro_candidates)}")
    intro = " ".join(intro_candidates[0].plain().split())
    intro_words = intro.casefold()
    if not all(token in intro_words for token in ("any eidolon", "twinned summoner", "prerequisites", "aspect ability", "cannot")):
        raise ValueError("Legacy of the First World p. 19 Evolutions intro eligibility or aspect restriction changed")
    next_group = next((i for i, _ in titles if i > group_at), len(blocks))
    cost_candidates = [" ".join(b.plain().split()) for b in blocks[group_at + 1:next_group] if b.kind == "para"]
    costs = [candidate for candidate in cost_candidates
             if re.fullmatch(r"The following evolutions? cost(?:s)? \d+ points? from the eidolon’s evolution pool\.", candidate, re.I)]
    if len(costs) != 1:
        raise ValueError(f"Legacy of the First World p. 19 expected one {subgroup} cost sentence, found {len(costs)}")
    cost = costs[0]
    return f"## {heading}\n\n{intro}\n\n## {group_title}\n\n{cost}", 19


ADVANCED_RACE_GUIDE_DISCOVERY_PAGES = {
    116: ("left", {"ref/discovery/fire-brand", "ref/discovery/rag-doll-mutagen", "ref/discovery/rocket-bomb", "ref/discovery/scrap-bomb"}),
    153: ("right", {"ref/discovery/greater-plague-bomb", "ref/discovery/lingering-plague"}),
    191: ("right", {"ref/discovery/chameleon", "ref/discovery/deadly-excretions", "ref/discovery/underwater-demolition"}),
    205: ("right", {"ref/discovery/darkness-bomb", "ref/discovery/glassfoot-bomb"}),
}


# These run-in powers cross a column, lack a styled colon, or end at the
# bottom of the printed page. Read each bounded region in column order.
COHORTS_REGIONS = {
    "Spell Knowledge": (13, [(1, 420, 654)]),
    "Syringe Stirge": (13, [(1, 672, 1086)]),
    "Acrobatic Assist": (27, [(0, 1014, 1086), (1, 348, 420)]),
    "Shove Aside": (27, [(1, 978, 1086)]),
}


def curse_region(bk, pdf_page, column, first, last):
    lines = sorted((top, left, raw) for top, left, _, raw, _ in bk.pages[pdf_page]
                   if first <= top <= last and (left >= 450) == column)
    if not lines or (lines[0][0], lines[-1][0]) != (first, last):
        raise ValueError(f"Incomplete oracle curse region on PDF page {pdf_page}")
    return " ".join(" ".join("".join(t for t, _, _ in fp.runs_of(raw)) for _, _, raw in lines).split())


def monster_and_dirty_intro(bk, book, entry_id):
    if book == "monster-codex":
        if entry_id in {"ref/discovery/void-bomb", "ref/discovery/blackstar-bomb"}:
            return ("The following discoveries are available to drow alchemists. "
                    "These discoveries modify bombs and are marked with a dagger (†) to indicate "
                    "they do not stack. Only one such discovery can be applied to an individual bomb.")
        if entry_id == "ref/hex/mud-witch":
            return curse_region(bk, 106, 0, 295, 295)
        if entry_id == "ref/oraclecurse/infested":
            return curse_region(bk, 105, 1, 908, 908)
    if book == "dirty-tactics-toolbox":
        if entry_id == "ref/hex/steal-voice":
            return curse_region(bk, 25, 1, 852, 870).replace("tief ling", "tiefling")
        if entry_id == "ref/oraclecurse/wrecking-mysticism":
            return curse_region(bk, 25, 0, 474, 492)
    return ""


def monster_and_dirty_blocks(bk, book, entry, blocks):
    if book == "dirty-tactics-toolbox" and entry.id == "ref/slayertalent/catfolk-rogue-talent":
        body = curse_region(bk, 24, 1, 348, 438)
        return [fp.Para("para", [(entry.title + ": ", True, False), (body, False, False)], 22, 1)]
    if book != "monster-codex":
        return blocks
    if entry.id in {"ref/discovery/blackstar-bomb", "ref/discovery/void-bomb"}:
        region = (0, 313, 493) if entry.id.endswith("blackstar-bomb") else (1, 115, 349)
        text = curse_region(bk, 33, *region)
        head, body = text.split(": ", 1)
        if head.replace(" t", "").replace("Bombt", "Bomb") != entry.title + " (Su)":
            raise ValueError(f"Unexpected discovery heading: {head}")
        for damaged, restored in (("ifhit", "if hit"), ("ofthe", "of the"), ("ofhis", "of his"),
                                  ("Ifit", "If it"), ("ofits", "of its"), ("id4", "1d4"),
                                  ("id6", "1d6"), (" ist", " 1st"), (" i round", " 1 round")):
            body = body.replace(damaged, restored)
        return [fp.Para("para", [(entry.title + " (Su): ", True, False), (body, False, False)], 32, region[0])]
    repairs = {
        "ref/oraclecurse/infested": (("swarmAPGto", "swarm to"), ("ofinsect", "of insect"), ("you-you", "you—you")),
        "ref/oraclecurse/cold-blooded": (("l/round", "1/round"), ("speed-along", "speed—along"), ("action-even", "action—even")),
        "ref/hex/mud-witch": (("hexuM", "hex"), ("1 -minute", "1-minute")),
    }.get(entry.id)
    if repairs:
        for block in blocks:
            runs = []
            for text, bold, italic in block.runs:
                for damaged, restored in repairs:
                    text = text.replace(damaged, restored)
                runs.append((text, bold, italic))
            block.runs = runs
    return blocks


def curse_intro(bk, book, entry_id):
    if (book, entry_id) == ("divine-anthology", "ref/exploit/obfuscated-spellcasting"):
        return curse_region(bk, 9, 0, 276, 312).replace("The Majestic Book of the Prime Ascended", "_The Majestic Book of the Prime Ascended_")
    if (book, entry_id) == ("monster-summoners-handbook", "ref/hex/disrupt-connection"):
        return curse_region(bk, 11, 1, 816, 816)
    intro = monster_and_dirty_intro(bk, book, entry_id)
    if intro:
        return intro
    if not entry_id.startswith("ref/oraclecurse/"):
        return ""
    if (book, entry_id) == ("blood-of-the-sea", "ref/oraclecurse/song-bound"):
        page, = (n for n, folio in bk.printed.items() if folio == 12)
        return curse_region(bk, page, 1, 870, 870)
    if book == "blood-of-angels":
        return curse_region(bk, 28, 0, 603, 765)
    if book == "blood-of-fiends":
        page, = (n for n, folio in bk.printed.items() if folio == 26)
        return curse_region(bk, page, 0, 492, 600)
    return ""


def angel_curse_blocks(bk, title):
    regions = {"Blackened": (0, 783, 1053), "Wolfscarred Face": (1, 297, 693)}
    text = curse_region(bk, 28, *regions[title])
    for damaged, restored in (("sth level", "5th level"), ("1oth level", "10th level"),
                              ("burnin.9 hands", "burning hands"), ("scorchiniJ ray", "scorching ray"),
                              ("jlaminiJ sphere", "flaming sphere"), (".fire", "fire"),
                              (".ereater maiJic fan.e", "greater magic fang"), ("ma.eic fan.e", "magic fang")):
        text = text.replace(damaged, restored)
    head, body = text.split(": ", 1)
    if head != title:
        raise ValueError(f"Expected {title}, found {head}")
    return [fp.Para("para", [(head + ": ", True, False), (body, False, False)], 26, 0)]


def curse_blocks(bk, book, entry, blocks):
    if (book, entry.id) == ("monster-summoners-handbook", "ref/arcana/intuitive-protection"):
        # Correct the transposition in the p. 9 text layer.
        for block in blocks:
            block.runs = [(text.replace("point form his arcane pool", "point from his arcane pool"), bold, italic)
                          for text, bold, italic in block.runs]
    if (book, entry.id) == ("monster-summoners-handbook", "ref/arcana/planar-hunter"):
        # The left column ends mid-sentence. Drop the two superscript source keys.
        lines = [(left, top, raw) for top, left, _, raw, _ in bk.pages[11]
                 if (left < 450 and top in (1068, 1086))
                 or (left >= 450 and top in (708, 726, 744, 762))]
        text = " ".join("".join(t for t, _, _ in fp.runs_of(raw)) for _, _, raw in
                        sorted(lines, key=lambda line: (line[0] >= 450, line[1], line[0])))
        head, body = " ".join(text.split()).split(": ", 1)
        if head != "Planar Hunter (Su)" or not body.endswith("before selecting this arcana."):
            raise ValueError("Incomplete Planar Hunter column continuation")
        body = body.replace("the planar special", "the _planar_ special").replace("the phase locking special", "the _phase locking_ special")
        return [fp.Para("para", [(head + ": ", True, False), *print_override_runs(body)], 9, 0)]
    blocks = monster_and_dirty_blocks(bk, book, entry, blocks)
    if book == "blood-of-angels" and entry.id.startswith("ref/oraclecurse/"):
        return angel_curse_blocks(bk, entry.title)
    if (book, entry.id) == ("pathfinder-88-valley-of-the-brain-collectors", "ref/oraclecurse/shattered-psyche"):
        text = curse_region(bk, 59, 1, 223, 349).replace("- ", "-").replace(" :", ":")
        head, body = text.split(": ", 1)
        if head != entry.title:
            raise ValueError(f"Expected {entry.title}, found {head}")
        return [fp.Para("para", [(head + ": ", True, False), (body, False, False)], 57, 1)]
    return blocks


def cohorts_runs(bk, page, regions):
    number, = (n for n, folio in bk.printed.items() if folio == page)
    runs = []
    for column, first, last in regions:
        rows = sorted((top, left, raw) for top, left, _, raw, _ in bk.pages[number]
                      if first <= top <= last and (left >= 450) == column)
        if not rows or (rows[0][0], rows[-1][0]) != (first, last):
            raise ValueError(f"Cohorts and Companions p. {page}: incomplete region")
        previous = None
        for top, left, raw in rows:
            if top != previous and runs:
                runs.append((" ", False, False))
            runs.extend(fp.runs_of(raw))
            previous = top
    return runs


def cohorts_blocks(bk, title, blocks):
    if title not in COHORTS_REGIONS:
        return blocks
    page, regions = COHORTS_REGIONS[title]
    runs = cohorts_runs(bk, page, regions)
    plain = "".join(text for text, _, _ in runs)
    head = re.match(re.escape(title) + r"(?: [(](?:Su|Ex|Sp)[)])?:", plain)
    if not head:
        raise ValueError(f"Cohorts and Companions p. {page}: missing {title} head")
    if title == "Syringe Stirge":
        # Restore the sentence boundary and close the aside without changing styled runs.
        for before, after, mark in (("deliver its payload", " A syringe stirge", "."),
                                    ("splash damage", ". A syringe stirge", ")")):
            plain = "".join(text for text, _, _ in runs)
            if plain.count(before + after) != 1:
                continue
            offset = plain.index(before + after) + len(before)
            for i, (text, bold, italic) in enumerate(runs):
                if offset <= len(text):
                    runs[i] = (text[:offset] + mark + text[offset:], bold, italic)
                    break
                offset -= len(text)
    remaining = head.end()
    body = []
    for text, bold, italic in runs:
        body.append((text[remaining:], bold, italic))
        remaining = max(0, remaining - len(text))
    return [fp.Para("para", [(head.group(), True, False), *body], page, 0)]


def cohorts_eligibility(bk, entry_id):
    family = entry_id.split("/")[1]
    if family == "discovery":
        region = (13, [(0, 960, 978)])
    elif family == "evolution":
        region = (9, [(0, 114, 150)])
    elif family == "talent":
        region = (27, [(0, 906, 996)])
    else:
        return ""
    text = " ".join("".join(t for t, _, _ in cohorts_runs(bk, *region)).split())
    sentences = re.split(r"(?<=\.) ", text)
    title = entry_id.rsplit("/", 1)[1].replace("-", " ")
    return " ".join([sentences[0]] + [s for s in sentences[1:] if family == "talent" and title in s])


def torrent_discipline_rule(books):
    pdf = fp.find_pdf(books, "98 Turn of the Torrent Hell’s Rebels")
    if pdf is None:
        raise ValueError("missing Turn of the Torrent")
    page = subprocess.check_output(["pdftotext", "-raw", "-f", "69", "-l", "69", str(pdf), "-"], text=True)
    if "67" not in page.splitlines():
        raise ValueError("Turn of the Torrent p. 67 missing")
    rule, = re.findall(r"At 9th level, when a Order of the Torrent Hellknight gains his third discipline, he cannot choose the summon devil discipline\.", " ".join(page.split()))
    return rule.replace("when a Order", "when an Order").removesuffix(".") + " (Turn of the Torrent, p. 67)."


def world_guide_discipline_blocks(blocks, title, books, bk):
    # The class feature named Order precedes the list. Including it in the
    # comparison would turn the import's Order qualifier into a second power.
    started = False
    result = []
    for block in blocks:
        match = re.match(r"([A-Za-z ]+?)\s*\((Ex|Su|Sp);\s*(any\s+order|Order\s+of\s+the\s+[A-Za-z ]+)\)\s*:\s*", block.plain(), re.I)
        if block.page not in (278, 279) or not match:
            if started:
                result.append(block)
            continue
        name, tag, order = (" ".join(value.split()) for value in match.groups())
        if started:
            break
        if name != title:
            continue
        started = True
        order = order[0].upper() + order[1:]
        if name == "Pentamic Faith":
            text = " ".join(" ".join(p.plain().split()) for p in blocks if p.page == 278)
            exception, = re.findall(r"At 9th level[^.]*with the exception of Pentamic Faith\.", text)
            order += ". " + exception.rstrip(".")
        if name == "Summon Devil":
            order += ". " + torrent_discipline_rule(books).rstrip(".")
        runs = [(f"{name} ({tag}):", True, False), (f" {order}. ", False, False)]
        skip = match.end()
        for text, bold, italic in block.runs:
            if len(text) > skip:
                runs.append((text[skip:], bold, italic))
            skip = max(0, skip - len(text))
        if name == "Censor" and block.plain().rstrip().endswith("A mute"):
            page, = (n for n, folio in bk.printed.items() if folio == 279)
            next_page = " ".join(" ".join(p.plain().split()) for p in fp.read_blocks(bk, page, page))
            continuation, = re.findall(r"creature cannot speak, nor can it cast spells that have verbal components or use language-dependant effects\.", next_page)
            runs.append((" " + continuation, False, False))
            return [dataclasses.replace(block, runs=runs)]
        result.append(dataclasses.replace(block, runs=runs))
    return result


def hellknight_eligibility(bk):
    page, = (n for n, folio in bk.printed.items() if folio == 59)
    text = " ".join(" ".join(b.plain().split()) for b in fp.read_blocks(bk, page, page))
    clause, = re.findall(r"members of any Hellknight order can select from the following whenever they gain access to a new discipline\.", text)
    return clause[0].upper() + clause[1:]


def coven_patron_eligibility(bk) -> str:
    pages = sorted(n for n, folio in bk.printed.items() if folio in (14, 15))
    if len(pages) != 2 or pages[1] != pages[0] + 1:
        raise ValueError("Blood of the Coven pp. 14–15 missing")
    text = " ".join(" ".join(block.plain().split()) for block in fp.read_blocks(bk, *pages))
    candidates = [s for s in re.split(r"(?<=[.!?])\s+", text)
                  if "limited in the patron themes" in s and "one of the four listed" in s]
    if len(candidates) != 1 or not candidates[0].endswith("."):
        raise ValueError("Blood of the Coven pp. 14–15 patron eligibility sentence missing or ambiguous")
    mechanics = [s for s in re.split(r"(?<=[.!?])\s+", text)
                 if "swap out the spells" in s and "hex and drawback" in s]
    if len(mechanics) != 1 or not mechanics[0].endswith("."):
        raise ValueError("Blood of the Coven p. 14 patron spell replacement sentence missing or ambiguous")
    return mechanics[0] + " " + candidates[0]


def coven_theme_links(printed: str) -> str:
    # A theme name can occur in the description, e.g. the Plane of Shadow.
    prefix, marker, tail = printed.partition("_Available Patron Themes:_")
    themes, sep, spells = tail.partition(";")
    link = re.compile(r"\[([^\]]+)\]\((ref/patron/[^)]+)\)")
    targets = link.findall(prefix + themes)
    if not marker or not sep or len(targets) != 4:
        raise ValueError("expected four linked patron themes before the spell list")
    themes, missing = place_links(link.sub(r"\1", themes), targets)
    if missing:
        raise ValueError(f"unmatched patron themes: {missing}")
    return link.sub(r"\1", prefix) + marker + themes + sep + spells


def coven_spell_list_ends_at_next_patron(bk, printed: str) -> bool:
    # The final italic spell has no full stop. Verify the following printed head.
    tail = re.search(r"(\d+(?:nd|th)—)_([^_]+)_$", printed)
    if not tail:
        return False
    page, = (n for n, folio in bk.printed.items() if folio == 15)
    blocks = fp.read_blocks(bk, page, page)
    return any(left.plain().startswith("The Condition of All:") and
               left.plain().rstrip().endswith("".join(tail.groups())) and right.plain().startswith("Empath:")
               for left, right in zip(blocks, blocks[1:]))


def advanced_race_guide_discovery_intro(bk, page: int) -> tuple[str, int]:
    """Read the shared discovery intro from the top of its printed column."""
    import html

    if page not in ADVANCED_RACE_GUIDE_DISCOVERY_PAGES:
        raise ValueError(f"Advanced Race Guide p. {page} is not a discovery intro page")
    column, _entries = ADVANCED_RACE_GUIDE_DISCOVERY_PAGES[page]
    pdf_page = page + 1
    if pdf_page not in bk.pages:
        raise ValueError(f"Advanced Race Guide p. {page} maps outside the cached PDF pages")
    rows = [(top, left, raw) for top, left, _font, raw, _width in bk.pages[pdf_page]
            if (left < 450 if column == "left" else left >= 450) and 130 <= top < 450]
    rows.sort(key=lambda row: (row[0], row[1]))
    # These section intros begin at top 148, continue in 18-point line steps,
    # and end at the first styled option head. Check each boundary against XML.
    lines: list[str] = []
    expected_top = 148
    for top, _left, raw in rows:
        if top < expected_top:
            continue
        if top > expected_top:
            break
        if re.search(r"<(?:i|b)>", raw):
            break
        text = re.sub(r"</?[bi]>", "", html.unescape(raw)).strip()
        if text:
            lines.append(text)
        expected_top += 18
    if not lines:
        raise ValueError(f"Advanced Race Guide p. {page} discovery intro is missing at top 148")
    # The source column must stop at a styled option head, not drift into body text.
    if not any(top == expected_top and re.search(r"<(?:i|b)>", raw) for top, _left, raw in rows):
        raise ValueError(f"Advanced Race Guide p. {page} discovery intro has no styled option head at top {expected_top}")
    return re.sub(r"\s+", " ", " ".join(lines)).strip(), page


def group_heading(e, blocks) -> tuple[str, int] | None:
    """The group heading of a power from a list of blocks (a window of print): the last title above the head of the entry and the paragraph
    under it when that starts "The following", or a recognized run-in group line. `GroupMap` is the same for a whole book."""
    want = fp.namekey(e.title)
    at = next((i for i, p in enumerate(blocks) if p.kind == "para" and (c := fp.head_candidate(p)) and fp.namekey(c[0]) == want), None)
    if at is None:
        return None
    groups: list[tuple[int, str, int]] = []
    for i, block in enumerate(blocks[:at]):
        if block.kind == "para":
            text, _, _ = fp.print_md(fp.PrintFeature("", [block.runs], block.page, False), [], set())
            if major_amplifications_group_line(text.strip()):
                groups.append((i, re.sub(r"\s+", " ", text).strip(), block.page))
        if block.kind == "title" and i + 1 < at and blocks[i + 1].kind == "para":
            text, _, _ = fp.print_md(fp.PrintFeature("", [blocks[i + 1].runs], blocks[i + 1].page, False), [], set())
            text = text.strip()
            if text.startswith("The following"):
                groups.append((i, f"{re.sub(chr(10), ' ', block.plain()).strip()}: {text}", block.page))
    if not groups:
        return None
    _, text, page = groups[-1]
    return text, page


def variant_section(blocks: list, bk2, e, missing: list, expected: list[str], linked: dict | None = None):
    """Ruling 65: the section of another book that prints a variant of the entry under its own title (an elemental bloodline of Advanced
    Player's Guide that Ultimate Magic p. 71 prints as "Envenomed"). The section is the first title of the window whose heads include one of
    the missing powers (a "Replacement Bloodline Arcana" is print's "Bloodline Arcana" there). Returns (title, text, heads, replacement rows)
    or None when the heads stand under the entry's own title. A title that is another option of the corpus is skipped."""
    specific = {fp.namekey(f.name) for f in missing if not f.name.startswith("Replacement ")}      # "Water Blast", not the generic "Bloodline Arcana"
    want = specific or {fp.namekey(re.sub(r"^Replacement\s+", "", f.name)) for f in missing}
    titles = [i for i, b in enumerate(blocks) if b.kind == "title"]
    found: list = []                       # --variants (ruling 66): every title of the window that holds a missing power; else the first only
    for n, i in enumerate(titles):
        j = titles[n + 1] if n + 1 < len(titles) else len(blocks)
        op, pfs = fp.split_print([blocks[i]] + blocks[i + 1:j], expected)
        heads = {fp.namekey(fp.head_text(f.head)): f for f in pfs}
        if not set(heads) & want:
            continue
        if fp.squash(blocks[i].plain()) in STOP_TITLES - {fp.squash(e.title)}:
            continue                       # the title of another option of the corpus is no variant of this one
        if fp.squash(blocks[i].plain()) == fp.squash(e.title):
            return found or None
        parts = fp.join_wrapped([fp.clean_runs(r) for r in op], bk2.vocab)
        raw_title = re.sub(r"\s+", " ", blocks[i].plain()).strip()
        if len(raw_title) == 1 and raw_title.isalpha() and parts:
            m = re.match(r"^([a-z]+)(?:\s+(?=[A-Z])|$)", parts[0])
            if m:
                raw_title += m.group(1)
                rest0 = parts[0][m.end():].lstrip()
                if rest0:
                    parts[0] = rest0
                else:
                    parts.pop(0)
        for f in pfs:
            text, _, _ = fp.print_md(f, [], bk2.vocab, e.id)
            rp = (linked or {}).get(fp.namekey(fp.head_text(f.head))) if VARIANTS_ON else None
            bare = lambda t: re.sub(r"\s*\([^()]*Pathfinder[^()]*\d+\)", "", norm(t))        # ruling 26: a bare book citation goes where the corpus links the rule it names
            if rp and bare(rp) == bare(text):
                text = rp                          # the comparison of the second source placed the links of the corpus into the same printed words
            first, *rest = text.split("\n\n")
            parts += [f"**{fp.head_text(f.head)}:** {first}"] + rest
        title = raw_title.title().split()
        title = " ".join(word.lower() if idx and word in {"Of", "The"} else word for idx, word in enumerate(title))
        replaced = {}
        for f in missing:
            if f.name.startswith("Replacement "):
                pf = heads.get(fp.namekey(re.sub(r"^Replacement\s+", "", f.name)))
                if pf is not None:
                    text, _, _ = fp.print_md(pf, [], bk2.vocab, e.id)
                    cmp = fp.compare_feature(fp.build_draft(f), text, set(fp.tokens(fp.ABILITY_TAG.sub("", f.name))), set())
                    replaced[f.span_sha()] = {"anchor": fp.anchor_of(f.name), "span": f.span_sha(), "status": cmp.status, "notes": list(cmp.notes) + ["print's "
                                              + fp.head_text(pf.head) + " in the variant"], "print": text, "level_import": None, "head": f.name, "name": f.name}
        one = (title, tidy_print("\n\n".join(parts)) if VARIANTS_ON else "\n\n".join(parts), replaced, blocks[i].page, n + 1 < len(titles))       # the last: whether another title ends the section
        if not VARIANTS_ON:
            return one
        found.append(one)
    return found or None


MULTI_FENCE = False                  # a multi-power entry holds until its window is anchored at the printed title of the entry (the item-3 PR lifts this)


def fence(rows: list[dict], shape: str) -> list[dict]:
    """Every row of a multi-power entry holds while the fence is up: the window of the cited page and the next three reads another entry's
    head as this entry's power."""
    if MULTI_FENCE and shape == "multi":
        for r in rows:
            r["status"] = "hold"
            r["note"] = (r["note"] + "; " if r["note"] else "") + "multi-power window not anchored yet"
    return rows


def apply_multi_decisions(rows: list[dict], entry_id: str) -> list[dict]:
    """Apply explicit hold decisions after section rows have been added to a multi-power entry."""
    for row in rows:
        decision = DECISIONS.get((entry_id, row.get("anchor", "")))
        if decision and decision[0] == "hold":
            row["status"] = "hold"
            marker = f"held by decision: {decision[1]}"
            if marker not in row.get("note", ""):
                row["note"] = "; ".join(x for x in (row.get("note", ""), marker) if x)
    return rows


def print_decision_resolves(decision, status: str, source_status: str, problems: list[str], hard: bool) -> bool:
    """A print decision resolves a comparison hold only when no independent blocker remains."""
    return bool(decision and decision[0] == "print" and status == "hold" and (source_status in SETTLED or source_status == "hold") and not problems and not hard)


RULE_8_PRINTED_PROGRESSIONS = {
    ("ref/vigtalent/environmental-weapon", "environment-weapon"):
        ("At 5th, 10th, 15th, and 20th levels, the vigilante can select an additional type of terrain.",
         "At and 20th levels, the vigilante can select an additional type of terrain."),
}

RULE_8_LEVEL_GATES = {
    ("ref/trick/astounding-avoidance", "astounding-avoidance"):
        ("If the mesmerist is 12th level or higher, the subject takes only half damage if she fails her save.",
         "At 12th level, the subject takes only half damage if she fails her save."),
    ("ref/trick/mask-misery", "mask-misery"):
        ("If the mesmerist is 6th level or higher, he adds the moderate conditions to the conditions he can ignore with this trick, and this trick ends minor conditions entirely instead of suppressing them temporarily.",
         "At 6th level, he adds the moderate conditions to the conditions he can ignore with this trick, and this trick ends minor conditions entirely instead of suppressing them temporarily."),
}


def ruling8_progression_decision(book: str, entry_id: str, anchor: str, decision, missing: list[str], print_text: str) -> bool:
    """An explicit ruling-8 decision can settle only the reviewed printed progression sentence."""
    expected = RULE_8_PRINTED_PROGRESSIONS.get((entry_id, anchor))
    return bool(book == "ultimate-intrigue" and expected and decision and decision[0] == "print"
                and "ruling 8" in decision[1].lower() and missing == [expected[1]] and expected[0] in print_text)


def ruling8_level_gate_decision(book: str, entry_id: str, anchor: str, decision, missing: list[str],
                                print_text: str, imported_text: str) -> bool:
    """Settle only the two reviewed level-gate phrasings whose threshold values are identical."""
    expected = RULE_8_LEVEL_GATES.get((entry_id, anchor))
    if not (book == "occult-adventures" and expected and decision and decision[0] == "print"
            and "ruling 8" in decision[1].lower() and missing == [expected[0]]):
        return False
    return fp.squash(expected[0]) in fp.squash(print_text) and fp.squash(expected[1]) in fp.squash(imported_text)


def headings_as_names(body: str) -> str:
    """The body with each Markdown heading as a bold name (`### Order Abilities` as `**Order Abilities**`), so that the print comparison reads
    it as a feature of its own."""
    return re.sub(r"(?m)^#{1,6}[ \t]+(.*?)(?:[ \t]*\{#[^}]+\})?[ \t]*$", r"**\1**", body)


TERMINAL = re.compile(r"[.!?:][)\]\"'\u2019\u201d_*]*$")


def paragraph_complete(par: str) -> bool:
    """Completeness guard: a printed paragraph ends in terminal punctuation (`.`, `!`, `?`, `:`, with a closing quote, parenthesis, italic mark
    or link after it), or it is a list item or a table row. A paragraph that stops in the middle of a sentence is a window that ended at a page or
    column break ("... declare a moment of triumph. For 1")."""
    p = " ".join(par.split())
    if not p or p.startswith(("#", "|", "- ", "* ", ">", ":::")) or re.match(r"^\d+[.)] ", p):
        return True
    p = re.sub(r"\]\([^)]*\)$", "]", p)                      # a link at the end: its text is the word
    if (re.match(r"^\*\*Associated [^:*]+:\*\*\s*\S", p) or re.match(r"^\*\*(?:Replacement )?Domain Spells:\*\*\s*1st\u2014", p)):
        return True                                             # print sets the associated domain, deity, school lines and a spell list with no full stop
    return bool(TERMINAL.search(p))


def incomplete_paragraph(text: str) -> str:
    """The end of the first paragraph of a printed text that is cut, or "" when every paragraph is complete."""
    for par in text.split("\n\n"):
        if not paragraph_complete(par):
            return " ".join(par.split())[-60:]
    return ""


def corpus_tables(body: str) -> list[list[str]]:
    """The Markdown tables of a body, each as its lines."""
    out, cur = [], []
    for ln in body.split("\n"):
        if ln.startswith("|"):
            cur.append(ln)
        elif cur:
            out.append(cur)
            cur = []
    return out + ([cur] if cur else [])


PRINTED_CLASS_OPTION_TABLES = {
    "ref/oraclecurse/god-meddled": ("heroes-of-golarion", 14, 16, "God-Meddled"),
    "ref/ragepower/savage-dirty-trick": ("champions-of-balance", 23, 25, "Savage Dirty Trick (Ex)"),
}


def printed_class_option_table(source, entry_id, body, page):
    _, folio, physical, head = PRINTED_CLASS_OPTION_TABLES[entry_id]
    if page != folio or physical not in source.pages:
        raise ValueError(f"{entry_id}: expected printed folio {folio}")
    lines = fp.page_lines(source, physical)
    god_meddled = entry_id == "ref/oraclecurse/god-meddled"

    def prose(col, first, last):
        selected = [line for line in lines if line["col"] == col and first <= line["top"] <= last]
        if not selected or (selected[0]["top"], selected[-1]["top"]) != (first, last):
            raise ValueError(f"{entry_id}: could not verify the prose boundaries")
        return clean_full_printed_head(" ".join("".join(text for text, _, _ in line["runs"]) for line in selected))

    rows = []
    if god_meddled:
        if prose(0, 760, 760) != "GOD-MEDDLED EFFECTS" or prose(1, 201, 201) != "MEDIUM LEGENDARY SPIRITS":
            raise ValueError(f"{entry_id}: could not verify the table title or the next section")
        intro = prose(0, 402, 438)
        opening = prose(0, 456, 726)
        for y, x, _, raw, _ in sorted(source.pages[physical], key=lambda line: (line[1] >= 450, *line[:2])):
            if not (x in {108, 162} and 781 <= y <= 1087 or x in {468, 522} and 151 <= y <= 169):
                continue
            clean = clean_full_printed_head(re.sub(r"<[^>]+>", "", raw))
            if x in {108, 468}:
                rows.append([clean, ""])
            elif rows:
                rows[-1][1] = (rows[-1][1] + " " + clean).strip()
        title = "### God-Meddled Effects"
        closing = ""
    else:
        intro = ""
        opening = prose(0, 530, 693).replace("Sava9e Dirty Trick", "Savage Dirty Trick")
        closing = (prose(0, 872, 1089) + " " + prose(1, 890, 1088)).replace("blindness/ deafness", "blindness/deafness")
        starts = (729, 746, 765, 783, 801, 837)
        ends = (*starts[1:], 838)
        for start, end in zip(starts, ends):
            cells = [" ".join(re.sub(r"<[^>]+>", "", raw).strip()
                              for y, x, _, raw, _ in sorted(source.pages[physical])
                              if start <= y < end and lo <= x < hi)
                     for lo, hi in ((108, 110), (203, 204))]
            rows.append(cells)
        title = ""
    printed_head, colon, opening = opening.partition(": ")
    if not colon or printed_head != head:
        raise ValueError(f"{entry_id}: expected {head!r} at the printed start")
    tables = corpus_tables(body)
    if len(tables) != 1:
        raise ValueError(f"{entry_id}: expected one rules table")
    table = tables[0]
    cells = [[re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cell).strip() for cell in line.strip("|").split("|")]
             for line in table if not re.match(r"^\|\s*:?-{3,}", line)]
    def row_key(row):
        columns = row if god_meddled else [cell.replace("0", "o").replace("1", "i") for cell in row]
        return [fp.squash(cell) for cell in columns]
    if [row_key(row) for row in rows] != [row_key(row) for row in cells]:
        raise ValueError(f"{entry_id}: printed table cells or row order differ")
    parts = [intro, opening, title, "\n".join(table), closing]
    prose_links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)",
                             "\n".join(line for line in body.splitlines() if not line.startswith("|")))
    for i in (1, 4):
        parts[i], missing = fp.apply_links(parts[i], prose_links)
        prose_links = [(label, target) for label, target in prose_links if label in missing]
    if prose_links:
        raise ValueError(f"{entry_id}: printed prose is missing links: {prose_links}")
    return "\n\n".join(part for part in parts if part), head
BLACK_MARKET_CONNECTIONS = "ref/talent/black-market-connections"


def black_market_print(source, body, page):
    head = "Black Market Connections (Ex)"
    physical = [number for number, printed in source.printed.items() if printed == 69]
    if page != 69 or len(physical) != 1:
        raise ValueError("Black Market Connections: expected printed p. 69")
    blocks = fp.read_blocks(source, physical[0], physical[0])
    matches = [i for i, block in enumerate(blocks)
               if block.col == 0 and block.plain().strip().startswith(head + ":")]
    if (len(matches) != 1 or matches[0] + 1 == len(blocks)
            or not blocks[matches[0] + 1].plain().strip().startswith("Convincing Lie (Ex):")):
        raise ValueError("Black Market Connections: could not verify both printed boundaries")
    text = clean_full_printed_head(blocks[matches[0]].plain()).partition(": ")[2]
    tables = corpus_tables(body)
    if len(tables) != 1:
        raise ValueError("Black Market Connections: expected one settlement table")
    table = tables[0]
    cells = [cell.strip() for line in table if not re.match(r"^\|\s*:?-{3,}", line)
             for cell in line.strip().strip("|").split("|")]
    expected = " ".join(cells)
    if len(cells) != 18 or not text.endswith(expected):
        raise ValueError("Black Market Connections: the printed table differs from the ordered corpus cells")
    prose = text.removesuffix(expected).rstrip()
    if not prose.endswith("the table below."):
        raise ValueError("Black Market Connections: the table does not follow the final sentence")
    links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body)
    prose, missing = fp.apply_links(prose, links)
    if missing:
        raise ValueError(f"Black Market Connections: links missing from print: {missing}")
    return prose + "\n\n" + "\n".join(table), head


def adopt_tables(printed: str, body: str) -> tuple[str, int]:
    """Ruling 62: a table inside a class option's own text stays a Markdown table. Print sets its rows as paragraphs ("Disguise Time",
    "Minor details only 1 full-round action"); where those paragraphs are, cell by cell, the rows of a table of the corpus, they are replaced by
    that table. Returns the text and the number of tables adopted."""
    pars = printed.split("\n\n")
    n = 0
    for tab in corpus_tables(body):
        rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in tab if not re.match(r"^\|\s*:?-{3,}", ln)]
        want = [" ".join(" ".join(r).split()) for r in rows]
        norm_pars = [" ".join(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", x).split()) for x in pars]
        at = next((i for i in range(len(pars) - len(want) + 1) if norm_pars[i:i + len(want)] == want), None)
        if at is not None:
            pars[at:at + len(want)] = ["\n".join(tab)]
            n += 1
            continue
        joined = " ".join(want)                                   # the reader may run the rows together as one paragraph
        at = next((i for i, x in enumerate(norm_pars) if joined in x and "](" not in pars[i]), None)       # a paragraph with links is left (they would be lost)
        if at is not None:
            before, _, after = norm_pars[at].partition(joined)
            pars[at:at + 1] = [x for x in (before.strip(), "\n".join(tab), after.strip()) if x]
            n += 1
    return "\n\n".join(pars), n


PAGE_SEARCH: dict = {"blocks": None}
FAMILY_OF_TITLE: dict[str, str] = {}      # a printed head name -> the family of the class option it titles (for a page search)


def printed_page(e, bk) -> int | None:
    """The printed page of an entry that cites none: the page of the one paragraph of the book that is the entry's head ("Acid Jet (Su):"),
    or None when the head is printed more than once or not at all."""
    if PAGE_SEARCH["blocks"] is None:
        PAGE_SEARCH["blocks"] = fp.read_blocks(bk, 1, max(bk.pages))
    want = fp.namekey(e.title)
    kind = group_kind(e)
    blocks = PAGE_SEARCH["blocks"]
    hits = []
    for i, p in enumerate(blocks):
        if p.kind != "para":
            continue
        cand = fp.head_candidate(p)                  # a bold head, and an italic one ("Acid Jet (Su):", the arcanist exploits)
        if not cand or not cand[1] or not cand[1][0][0].lstrip().startswith(":"):
            continue
        if fp.namekey(cand[0]) == want:
            hits.append(i)
    if len(hits) == 1:
        return blocks[hits[0]].page
    if not hits:
        return None
    # two lists print the same head ("Familiar", "Quick Study" are an arcanist exploit and a magus arcana or an investigator talent): the
    # section title above the head names the list, and the entry's own kind decides
    family = e.id.split("/")[1]
    for i in hits:
        # the head beside it names the list it stands in: the next head of the book (or the one before) is another option of the same family
        near = [j for j in range(i + 1, min(i + 8, len(blocks))) if blocks[j].kind == "para" and fp.head_candidate(blocks[j])]
        near = near or [j for j in range(i - 1, max(i - 8, -1), -1) if blocks[j].kind == "para" and fp.head_candidate(blocks[j])]
        for j in near[:1]:
            h = fp.head_candidate(blocks[j])
            if h and FAMILY_OF_TITLE.get(fp.namekey(h[0])) == family:
                return blocks[i].page
    return None


def full_printed_head(bk, title: str, page: int) -> str:
    """Return the full headed paragraph from the printed block, even when split_print clipped a cross-column continuation."""
    lo = max(1, page + fp.PAGE_OFFSET[0] - 1)
    hi = min(page + 2 + fp.PAGE_OFFSET[0], max(bk.pages))
    for block in fp.read_blocks(bk, lo, hi):
        if block.kind != "para":
            continue
        head = fp.head_candidate(block)
        if not head:
            continue
        printed_name = fp.namekey(head[0])
        if printed_name not in {fp.namekey(title), fp.namekey(inverted(title))} and fp.namekey(inverted(head[0])) != fp.namekey(title):
            continue
        return clean_full_printed_head("".join(run[0] for run in head[1]).strip().lstrip(": ").replace("Ref lex", "Reflex"))
    return ""


def clean_full_printed_head(text: str) -> str:
    """Apply the ordinary whitespace and apostrophe cleanup to a raw full-head fallback."""
    return re.sub(r"\s+", " ", text).strip().replace("’", "'").replace("‘", "'")
SENTENCE_END = re.compile(r"(?<=[.!?])[\"\u201d\u2019)]*\s+(?=[A-Z\u201c\"(+\u2013\d])")
CELL = re.compile(r"^(?:[+\-\u2013\u2014]?\d+(?:/[+\-\u2013\u2014]?\d+)*(?:st|nd|rd|th)?|[\u2014\u2013-])[,.]?$")


NEGATIONS = re.compile(r"\b(?:not|no|never|cannot|neither|nor)\b|n[\'\u2018\u2019]t", re.I)
SEE_REF = re.compile(r"\s*\([Ss]ee\s+([^()\d]{1,60})\)")


def strip_see(text: str) -> str:
    """A printed cross-reference "(see the atonement spell)" is kept in the text but the corpus may link the thing instead (ruling 16): a short one (at most six
    words, no number) is no difference. Any other parenthetical is text."""
    return SEE_REF.sub(lambda m: "" if len(m.group(1).split()) <= 6 else m.group(0), text)


def letter_edits(a: str, b: str) -> int:
    """The letters that differ between two texts (the longer side of each differing stretch)."""
    return sum(max(i2 - i1, j2 - j1) for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if tag != "equal")


NUMBER_TOKEN = re.compile(r"(?<!\w)[+\-]?\d+(?:[,./]\d+)*(?:st|nd|rd|th)?(?!\w)")


def number_tokens(text: str) -> list[str]:
    """The numbers of a text as tokens with their sign, "/", "," and "." kept ("+2", "1/2", "1,000", "10th"), the dashes of print and of the corpus alike."""
    return NUMBER_TOKEN.findall(text.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-"))


def squash_map(text: str) -> tuple[str, list[int]]:
    """The squashed text (letters and digits, lower case: `fp.squash`) and, for each of its characters, the place in the original text."""
    out, idx = [], []
    for i, ch in enumerate(text):
        for c in unicodedata.normalize("NFKD", ch).lower().replace("\u2019", "'"):
            if c.isascii() and c.isalnum():
                out.append(c)
                idx.append(i)
    return "".join(out), idx


def stands_in(sentence: str, written: str, sq_w: tuple[str, list[int]] | None = None) -> bool:
    """Whether the letters and digits of a printed sentence stand in the written text, on word boundaries, and the numbers of the stretch that matches are the
    numbers of the sentence, token by token, with sign, "/" and "," ("5" is not in "15", "1/2" is not "12", "+2" is not "-2")."""
    sq = fp.squash(sentence)
    if not sq:
        return True
    swq, idx = sq_w or squash_map(written)
    want = number_tokens(sentence)
    k = swq.find(sq)
    while k >= 0:
        a, b = idx[k], idx[k + len(sq) - 1] + 1
        left_ok = a == 0 or not written[a - 1].isalnum()
        right_ok = b >= len(written) or not written[b].isalnum()
        if left_ok and right_ok and number_tokens(written[a:b]) == want:
            return True
        k = swq.find(sq, k + 1)
    return False


def sentence_words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", unicodedata.normalize("NFKD", text).lower().replace("\u2019", "'"))


def one_misprint(a: str, b: str) -> bool:
    """Whether two words are one misprint apart: the same first letter and one letter replaced, left out, added, or two neighbours swapped ("anitpaladin",
    "elixer"). A change at the start of a word ("increase"/"decrease", "unable"/"enable", "either"/"neither") and two letters changed inside it ("minimum"/"maximum")
    make another word, not a misprint (review of #380, 2026-11-27)."""
    if a == b or a[:1] != b[:1]:
        return False
    if len(a) == len(b):
        diff = [i for i in range(len(a)) if a[i] != b[i]]
        return len(diff) == 1 or (len(diff) == 2 and diff[1] == diff[0] + 1 and a[diff[0]] == b[diff[1]] and a[diff[1]] == b[diff[0]])
    if abs(len(a) - len(b)) != 1:
        return False
    short, long_ = (a, b) if len(a) < len(b) else (b, a)
    return any(long_[:i] + long_[i + 1:] == short for i in range(len(long_)))


def near_exact(sentence: str, written: list[str]) -> bool:
    """Whether a printed sentence is one of the written sentences up to a misprint: the same words, the same numbers (as tokens), the same number of negations
    (not, no, never, cannot, neither, nor, n't), and one word that is one misprint apart (`one_misprint`), **in a word of six letters or more** (a misprint of
    print that the corpus corrected, a ligature). A change of word identity (his/her, may/can, able/unable, valid/invalid, increase/decrease, minimum/maximum) is a loss."""
    ws = sentence_words(sentence)
    nums, negs = number_tokens(sentence), len(NEGATIONS.findall(sentence))
    for w in written:
        ww = sentence_words(w)
        if len(ww) != len(ws):
            continue
        diff = [(a, b) for a, b in zip(ws, ww) if a != b]
        if (len(diff) == 1 and len(diff[0][0]) >= 6 and len(diff[0][1]) >= 6 and one_misprint(*diff[0])
                and number_tokens(w) == nums and len(NEGATIONS.findall(w)) == negs):
            return True
    return False


PUBLICATION_TITLES: list[str] = []


def citation_re() -> re.Pattern:
    """A parenthetical citation of a book of `publications.toml` and a page: "(Core Rulebook 443)", "(Pathfinder RPG Bestiary 305)". Nothing else is a citation."""
    if not PUBLICATION_TITLES:
        path = HERE.parent / "publications.toml"
        data = tomllib.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        PUBLICATION_TITLES.extend(sorted({x["title"] for x in data.get("publication", []) if x.get("title")}, key=len, reverse=True))
    alt = "|".join(re.escape(x).replace("\\'", "['\u2019]").replace("'", "['\u2019]") for x in PUBLICATION_TITLES) or "(?!)"           # the title with the apostrophe of the text layer ("Advanced Player\u2019s Guide")
    return re.compile(r"\s*\((?:Pathfinder RPG |Pathfinder Roleplaying Game |Pathfinder )?(?:" + alt + r") \d+(?:[-\u2013]\d+)?\)")


ERRATA_ROWS: dict[str, list[tuple[str, str]]] = {}


def errata_fixes(corpus: Path, entry_id: str) -> list[tuple[str, str]]:
    """The corrections of `scripts/errata.tsv` for an entry that the entry keeps (decision `misprint-fix` or `keep`): (printed value, kept value). The audit applies
    them to the printed text before it compares: a misprint that the corpus corrects on purpose (owner ruling 43) is no loss."""
    key = str(corpus)
    if key not in ERRATA_ROWS:
        rows: dict[str, list[tuple[str, str]]] = {}
        path = corpus / "scripts" / "errata.tsv"
        if path.exists():
            with path.open(encoding="utf-8", newline="") as f:
                for r in csv.DictReader(f, delimiter="\t"):
                    if r.get("decision") in ("misprint-fix", "keep") and r.get("kept_value") and r.get("printed_value"):
                        rows.setdefault(r["entry"], []).append((r["printed_value"], r["kept_value"]))
        ERRATA_ROWS[key] = rows
    return ERRATA_ROWS[key].get(entry_id, [])


def apply_fixes(text: str, fixes: list[tuple[str, str]]) -> str:
    """The printed text with the corrections of the errata file applied (the printed value is found up to blanks and curly quotes)."""
    text = text.replace("\u2019", "'")
    for old, new in fixes:
        pat = r"\s*".join(re.escape(c) for c in "".join(old.replace("\u2019", "'").split()))       # the layer breaks a word here and there ("Ref lex", "f lames")
        if old[-1:].isalnum():
            pat += r"\b"
        text = re.sub(pat, new.replace("\\", "\\\\"), text)
    return text


def print_lost(printed: str, written: str, fixes: list[tuple[str, str]] | None = None) -> list[str]:
    """Print-coverage check (review of #373, #384): the printed sentences of a power's span that the written text lacks. A sentence is there when
    its letters and digits stand in the written text, or when it is one written sentence up to noise (`near_exact`); runs of three numeric tokens in a printed
    sentence (cells of a table that the text layer set inside it) are not words of it; a short printed cross-reference is no difference; a citation of a book and
    a page in parentheses ("(Core Rulebook 443)") is no difference when the written sentence has a link in its place (owner ruling 26); the corrections of the
    errata file are applied to the printed text first (`fixes`). The words of the whole text give no allowance."""
    if fixes:
        printed = apply_fixes(printed, fixes)
    plain = strip_see(re.sub(r"[_*>]|^\s*[-\u2022]\s+", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", written), flags=re.M))
    have = fp.squash(plain)
    wsents = SENTENCE_END.split(" ".join(plain.split()))
    sq_w = squash_map(plain)
    linked: dict[str, list[str]] = {}                                  # a written sentence with links: its letters, and the texts of its links
    for x in SENTENCE_END.split(" ".join(re.sub(r"[_*>]", "", written).split())):
        if "](" in x:
            linked.setdefault(fp.squash(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", x)), []).extend(m.group(1) for m in re.finditer(r"\[([^\]]*)\]\([^)]*\)", x))
    citation = citation_re()
    out = []
    for s in SENTENCE_END.split(" ".join(strip_see(printed).split())):
        s = re.sub(r"^\((?:Ex|Su|Sp)(?:(?:, or |, and |, | or | and )(?:Ex|Su|Sp))*\):\s*", "", s)
        toks, kept, run = s.split(), [], []
        for x in toks + [""]:
            if x and CELL.match(x):
                run.append(x)
                continue
            if len(run) < 3:
                kept += run
            run = []
            if x:
                kept.append(x)
        s = " ".join(kept)
        if not any(not CELL.match(t) and re.search(r"[A-Za-z]", t) for t in s.split()):
            continue
        if re.fullmatch(r"(?:Spells|Extracts|Formulae|Powers)\s+(?:per\s+Day|Known)", s.strip(), re.I):
            continue                                        # the title of the spell columns of a class table, its cells gone
        if stands_in(s, plain, sq_w) or near_exact(s, wsents):
            continue
        m = citation.search(s)
        if m and fp.squash(citation.sub("", s)) in linked:
            near = [x.lower() for x in re.findall(r"[A-Za-z0-9']+", s[:m.start()])[-4:]]          # the citation followed these words
            if any(w in near for x in linked[fp.squash(citation.sub("", s))] for w in re.findall(r"[a-z0-9']+", x.lower())):
                continue                                    # ruling 26: the citation went where a link stands, on a word of the phrase that it followed
        out.append(s)
    return out


def tidy_print(text: str) -> str:
    """Typesetting of the text layer in a multi-power section (--variants): a spell list's "1st— shocking grasp" has no blank after the dash, and the comma
    or full stop that follows an italic name is no part of it ("_obscuring mist,_" is "_obscuring mist_,"); a label that a line break split
    ("Replacement" and "Domain Spells:") is one."""
    text = re.sub(r"(\d(?:st|nd|rd|th))\u2014[ \t]+", lambda m: m.group(1) + "\u2014", text)
    text = re.sub(r"(?<=\d)- (?=[a-z])", "-", text)                  # "30- foot": the hyphen of a line end
    text = re.sub(r"(?<=[A-Za-z\)])([,;.])_(?=\s|$)", r"_\1", text)
    return re.sub(r"\*\*Replacement:\*\*\s+\*\*Domain Spells:\*\*", "**Replacement Domain Spells:**", text)


def slug_match(a: str, b: str) -> bool:
    """Two heading keys name one section: equal, or one is the other plus a dash-joined tail ("extradimension-school" and its printed title
    "Extradimension School (Focused Arcane School)")."""
    return bool(a and b) and (a == b or a.startswith(b + "-") or b.startswith(a + "-"))


def trade_rows_outside(body: str, variants: list[tuple[str, str]]) -> bool:
    """Ruling 66: a trade row (`**Replaces:**`) of a subdomain or a bloodline variant that print sets as its own section is no trade: the
    section is print's text, with print's "replaces ..." sentence, and no trade record. `variants` is (title, printed text) of each variant
    section. True when a trade row stands outside them. A trade row is inside when a heading above it (the import's own, or an ancestor)
    carries the variant's key, or when the variant's printed text names what the row replaces (the corpus row is print's own sentence)."""
    slugs = {fp.anchor_of(t) for t, _ in variants}
    texts = [fp.squash(t) for _, t in variants]
    stack: list[tuple[int, str]] = []
    for ln in body.split("\n"):
        m = re.match(r"^(#{1,6})\s+(.*?)(?:\s*\{#[^}]+\})?\s*$", ln)
        if m:
            level = len(m.group(1))
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, fp.slugify(fp.ABILITY_TAG.sub("", m.group(2)))))
        elif TRADE_LABEL.match(ln):
            if any(slug_match(slug, v) for _, slug in stack for v in slugs):
                continue
            target = re.sub(r"^\*\*[^*]+:\*\*\s*", "", ln).strip().rstrip(".")
            target = re.sub(r"^(?:the|a|an)\s+", "", target, flags=re.I)
            target = re.sub(r"\s+(?:domain\s+)?(?:power|ability|bloodline power|domain power)\b.*$|\s+of the .*$", "", target, flags=re.I)
            key = fp.squash(target)
            if key and any(key in t for t in texts):
                continue
            return True
    return False


def source_pages(pg: str) -> list[int]:
    """The pages that a source row names for the print compare of a second source: "88" is one window; with --variants (ruling 66) a list
    "88, 97" is one window per page and a range "146-147" is the window of its first page (a window reads three pages on). Anything else, none."""
    if pg.isdigit():
        return [int(pg)]
    if not VARIANTS_ON:
        return []
    out = []
    for part in pg.split(","):
        m = re.fullmatch(r"\s*(\d+)\s*(?:[-\u2013]\s*\d+)?\s*", part)
        if not m:
            return []
        out.append(int(m.group(1)))
    return out


def chronicle_group_boundary(entry_id: str, text: str) -> str:
    """End the affected Chronicle p. 6–7 spans at their next printed group heading."""
    boundaries = {
        "ref/ninjatrick/spiritual-companion": "Slayer Advanced Talents The following advanced talents are available for slayers.",
        "ref/slayertalent/swallow-reversal": "Vigilante Social Talents The following social talents are available for vigilantes.",
        "ref/soctalent/morphic-mask": "Vigilante Talents The following talents are available for vigilantes.",
    }
    boundary = boundaries.get(entry_id)
    return text.split(boundary, 1)[0].strip() if boundary else text


def villain_codex_single_blocks(blocks: list, title: str) -> list:
    """Start at the unique run-in head, past the preceding stat block."""
    names = {fp.namekey(title), fp.namekey(inverted(title))}
    matches = [i for i, block in enumerate(blocks)
               if (head := fp.head_of_para(block)) and fp.namekey(head) in names]
    return blocks[matches[0]:] if len(matches) == 1 else []


def people_of_the_wastes_aquatic_action_blocks(blocks: list) -> list:
    """Aquatic Action appears under both Flood Flourisher and Vigilante Talents on p. 20."""
    starts = [i for i, block in enumerate(blocks)
              if block.kind == "title" and fp.squash(block.plain()) == "vigilantetalents"]
    return blocks[starts[0] + 1:] if len(starts) == 1 else []


def inner_sea_stunt(blocks, title):
    """Bound a run-in stunt by its Ex head and final training requirement on p. 16."""
    page = " ".join(" ".join(b.plain().split()) for b in blocks if b.page == 16)
    page = page.replace("[J", "g").replace("b e trained 1 n", "be trained in").replace("normal -s penalty", "normal -5 penalty")
    intro = re.findall(r"The following new rogue talents .*?same one twice\.", page)
    body = re.findall(re.escape(title) + r"\s*\(Ex\)\s*:\s*(.*?to select this talent\.)", page)
    if len(intro) != 1 or len(body) != 1 or "Stunt (Ex)" in body[0]:
        raise ValueError(f"{title}: ambiguous stunt or shared eligibility on Inner Sea Combat p. 16")
    return intro[0], [fp.Para("para", [(title + " (Ex): ", True, False), (body[0], False, False)], 16, 0)]


def demon_hunter_rage_blocks(blocks):
    """The scan joins the next section title to the last power on p. 9."""
    for block in blocks:
        if block.plain().startswith(("Feast of Blood (Su)", "Bloody Fist (Ex)")):
            block.runs = [(text.partition("OEMON-HUNT1NG FEATS")[0].replace("class level+", "class level +"),
                           bold, italic) for text, bold, italic in block.runs]
    return blocks


def rage_power_intro(book, entry_id, blocks):
    if not entry_id.startswith("ref/ragepower/"):
        return ""
    if book == "horror-adventures":
        page, pattern = 46, r"Any barbarian \(or other character that gains rage powers\).*?following new rage powers\."
        if "totem" in entry_id:
            pattern += r" A character can select from only one group of totem rage powers\."
    elif book == "qadira-jewel-of-the-east" and entry_id.endswith("sun-totem"):
        page, pattern = 29, r"A barbarian cannot select from more than one group of totem rage powers\."
    elif book == "pathfinder-139-the-dead-road":
        page, pattern = 67, r"The following rage powers are available to any barbarian or skald who meets their prerequisites\."
        if "totem" in entry_id:
            pattern += r" Barbarians who select the psychopomp totem seek to guide souls to their last rest\."
    else:
        return ""
    text = " ".join(" ".join(block.plain().split()) for block in blocks if block.page == page)
    intro, = re.findall(pattern, text)
    return intro


SPELLSTRIKE_ARCANA = {"ref/arcana/distant-spellstrike", "ref/arcana/reach-spellstrike"}
SPELLSTRIKE_CLARIFICATION = (
    "([Eldritch Archer](ref/arc-magus/eldritch-archer#ranged-spellstrike) or "
    "[Myrmidarch](ref/arc-magus/myrmidarch#ranged-spellstrike))"
)


def single_option_intro(book, entry_id, page, blocks, marked):
    family = entry_id.split("/")[1]
    patterns = {
        ("heroes-of-the-streets", "arcana", 11): r"The following magus arcana can be selected by any magus who meets their prerequisites\.",
        ("heroes-of-the-streets", "talent", 26): r"The new talents below especially suit the dark lurker, .*?Pathfinder Unchained\)\.",
        ("qadira-jewel-of-the-east", "hex", 15): r"Any witch can choose the following cruel hex\.",
        ("heroes-of-the-wild", "hex", 11): r"The following hex is available to all witches\.",
        ("heroes-of-the-wild", "talent", 21): r"These talents are often selected by rouges who act as scouts, .*?the wilderness\.",
        ("heroes-from-the-fringe", "shamanhex", 8): r"The following hexes are available to shamans\.",
        ("heroes-from-the-fringe", "ninjatrick", 30): r"The following ninja tricks are available to ratfolk, .*?their natural talents\.",
        ("monster-hunters-handbook", "discovery", 17): r"Any alchemist who meets the prerequisites can take the following discoveries\.",
        ("monster-hunters-handbook", "talent", 9): r"The following talents complement rogues seeking to ambush animals\.",
    }
    pattern = patterns.get((book, family, page))
    if pattern is None:
        return ""
    if marked and family == "discovery":
        pattern += r" Discoveries that modify bombs .*?an individual bomb\."
    if marked and family == "talent":
        pattern += r" A talent marked with an asterisk .*?before the attack roll\."
    text = " ".join(" ".join(block.plain().split()) for block in blocks if block.page == page)
    intro, = re.findall(pattern, text)
    return intro.replace("’", "'").replace("(*)", r"(\*)")


# Eligibility appears above each group, including the discoveries spanning pp. 10–11.
COURT_EVIL_INTROS = {
    ("agents-of-evil", "arcana"): (25, "The following arcana can be selected by any fetchling magus."),
    ("agents-of-evil", "discovery"): (25, "The following discovery is available to tiefling alchemists."),
    ("agents-of-evil", "ragepower"): (25, "The rage powers below are available to half-orc barbarians."),
    ("agents-of-evil", "talent"): (24, "The following rogue talent is available to drow rogues."),
    ("heroes-of-the-high-court", "hex"): (9, "These hexes are most often learned by witch-watchers, but any character capable of selecting witch hexes can learn them."),
    ("heroes-of-the-high-court", "discovery"): (10, "The following new discoveries can be taken by any character who can access discoveries and who meets the prerequisites."),
}


def court_evil_intro(book, entry_id, blocks):
    page, intro = COURT_EVIL_INTROS[(book, entry_id.split("/")[1])]
    text = " ".join(" ".join(block.plain().split()) for block in blocks if block.page == page)
    if text.count(intro) != 1:
        raise ValueError(f"{entry_id}: expected one eligibility sentence on p. {page}")
    return intro


def adventurers_guide_intro(entry_id, page, blocks):
    if entry_id == "ref/talent/silencing-strike":
        pattern = r"The talent marked with an asterisk .*?before the attack roll\."
    elif entry_id in {"ref/talent/founders-blessing", "ref/talent/shrinewalk"}:
        pattern = r"These talents can be selected only once .*?\(10th level for rogues\)\."
    else:
        return ""
    page_text = " ".join(" ".join(block.plain().split()) for block in blocks if block.page == page)
    matches = re.findall(pattern, page_text)
    if page != 53 or len(matches) != 1:
        raise ValueError(f"{entry_id}: expected one shared rule on Adventurer's Guide p. 53")
    return matches[0].replace("’", "'").replace("(*)", r"(\*)")


def class_option_pdf(books, title):
    adventure_paths = {
        "Pathfinder #80: Empty Graves": "80 - Empty Graves (Mummy's Mask 2 of 6)",
        "Pathfinder #98: Turn of the Torrent": "98 - Turn of the Torrent (Hell's Rebels 2 of 6)",
        "Pathfinder #107: Scourge of the Godclaw": "107 - Scourge of the Godclaw (Hell's Vengeance 5 of 6)",
    }
    if title in adventure_paths:
        return fp.find_pdf(books, title) or fp.find_pdf(books, adventure_paths[title])
    if title == "Pathfinder #88: Valley of the Brain Collectors":
        return fp.find_pdf(books, title) or fp.find_pdf(books, "88 - Valley of the Brain Collectors (Iron Gods 4 of 6)")
    if title == "Pathfinder #123: The Flooded Cathedral":
        title = "Pathfinder AP 123 The Flooded Cathedral Ruins of Azlant 3 of 6"
    return fp.find_pdf(books, title)


MARKETPLACE_HEADS = {
    4: ("Divinatory Strike (Su)", "Ki Arcana (Ex)", "Scroll Mastery (Su)"),
    18: ("Alchemical Affinity", "Infectious Charms", "Resilient Illusions"),
    20: ("Directed Bomb", "Elemental Mutagen", "Healing Bomb*"),
    26: ("Rogue Talent", "Sneaky Maneuver* (Ex)", "Advanced Rogue Talent", "Hamstring Strike* (Ex)"),
    28: ("Hex", "Discord (Su)", "Major Hex", "Pariah (Su)", "Grand Hex", "Abominate (Sp)"),
}


@lru_cache(maxsize=5)
def marketplace_column(books, page):
    pdf = class_option_pdf(books, "Magical Marketplace")
    folio = str(page + 2)
    raw = subprocess.check_output(["pdftotext", "-layout", "-f", folio, "-l", folio, "-x", "300",
                                   "-y", "0", "-W", "303", "-H", "783", str(pdf), "-"], text=True)
    text = " ".join(raw.split())
    # Repair this printing's OCR layer, including the image-only line on p. 26.
    for before, after in (
        ("K i Arcana", "Ki Arcana"), (" i ", " 1 "), ("by i.", "by 1."), ("an nth-level", "an 11th-level"),
        ("i5-foot", "15-foot"), ("id8", "1d8"), ("cold,Swim", "cold, Swim"), ("R.ogue Talent", "Rogue Talent"),
        ("Hamstrin11 Strike''", "Hamstring Strike*"), ("i/2", "1/2"), ("ioth", "10th"), ("i8th", "18th"),
        ("MaJ3ic", "Magic"), ("dirty trickAPG", "dirty trick"), ("stealAPG", "steal"),
        ("sneak attack on attempt", "sneak attack on her turn, she may take a -2 penalty on her attack roll and attempt"),
    ):
        text = text.replace(before, after)
    return re.split(r" MAG[1l] ?C [1l] ?TEMS", text)[0]


def marketplace_power(books, entry):
    page = int(entry.page)
    column = marketplace_column(books, page)
    heads = MARKETPLACE_HEADS[page]
    parts = re.split("(" + "|".join(re.escape(h + ":") for h in sorted(heads, key=len, reverse=True)) + ")", column)
    if tuple(h[:-1] for h in parts[1::2]) != heads:
        raise ValueError(f"unexpected Magical Marketplace headings on p. {page}")
    spans = dict(zip(heads, (s.strip() for s in parts[2::2])))
    head, = (h for h in heads if re.sub(r"\*| \(\w+\)$", "", h) == entry.title)
    intro = ""
    if "*" in head:
        pattern = (r"Discoveries that modify bombs.+?individual bomb\." if page == 20 else
                   r"Talents marked with an asterisk.+?attack roll is made\.")
        intro, = re.findall(pattern, parts[0])
        intro = intro.replace("(*)", r"(\*)")
    if page in (26, 28):
        group = heads[heads.index(head) - 1]
        label = group
        if group in ("Major Hex", "Grand Hex"):
            label = "[" + group + "](ref/class/witch#" + group.lower().replace(" ", "-") + ")"
        intro = prepend_intro(label + ": " + spans[group], intro)
    return intro, head.replace("*", ""), spans[head]


def marketplace_blocks(books, entry):
    intro, head, body = marketplace_power(books, entry)
    return intro, [fp.Para("para", [(head + ": ", True, False), (body, False, False)], int(entry.page), 0)]


DISCOVERY_SIDEBARS = {
    "dungeoneers-handbook": (27, ("Demolition Charge", "Grease Bomb", "Malignant Poison")),
    "undead-slayers-handbook": (21, ("Boneshard Bomb", "Ectoplasmic Bomb", "Phantom Limb", "Psychokinetic Tincture")),
    "pathfinder-123-the-flooded-cathedral": (52, ("Air Lung", "Gills", "Webbed Extremities", "Wet Coat")),
}


@lru_cache(maxsize=1)
def dungeon_discovery_text(books):
    """The printed p. 27 sidebar is an image. Read just that rectangle at 200 dpi."""
    pdf = fp.find_pdf(books, "Dungeoneer's Handbook")
    if pdf is None:
        raise ValueError("missing Dungeoneer's Handbook")
    image = subprocess.check_output(["pdftoppm", "-f", "29", "-l", "29", "-r", "200",
                                     "-x", "830", "-y", "50", "-W", "845", "-H", "1250",
                                     "-gray", "-singlefile", str(pdf)])
    ocr = subprocess.check_output(["tesseract", "stdin", "stdout", "--psm", "6"], input=image)
    return " ".join(ocr.decode().split())


@lru_cache(maxsize=2)
def sands_page(books, page):
    """The sidebar lettering is absent from this scan's text layer."""
    pdf = class_option_pdf(books, "People of the Sands")
    number = str(page + 2)
    image = subprocess.check_output(["pdftoppm", "-f", number, "-l", number, "-scale-to", "2200",
                                     "-png", "-singlefile", str(pdf)])
    ocr = subprocess.check_output(["tesseract", "stdin", "stdout"], input=image).decode()
    return " ".join(ocr.split()).replace("‘but", "but").replace("‘As", "As").replace("‘or", "or").replace("a-5", "a -5").replace("feet x ", "feet × ").replace("extract, If", "extract. If")


def sands_sidebar(entry, books):
    page = int(entry.page)
    text = sands_page(books, page)
    discovery = page == 23
    intro_pattern = (r"The following new alchemist discovery.*?meets the prerequisites\." if discovery
                     else r"The following new rogue talents.*?can use rogue talents\.")
    intro, = re.findall(intro_pattern, text)
    head = entry.title + (" (Su)" if discovery else "")
    end = {"Sandstone Solution": "reducing its hardness by double the level of the potion or extract.", "Last Ditch Effort": "result is lower.",
           "Philologist": "text encountered."}[entry.title]
    body, = re.findall(re.escape(head) + r": (.+?" + re.escape(end) + ")", text)
    return intro, [fp.Para("para", [(head + ": ", True, False), (body, False, False)], page, 0)]


def has_option_sidebar(book, entry_id):
    if book == "people-of-the-sands":
        return entry_id in {"ref/discovery/sandstone-solution", "ref/talent/last-ditch-effort", "ref/talent/philologist"}
    return book in DISCOVERY_SIDEBARS and entry_id.startswith("ref/discovery/")


def discovery_sidebar(book, entry, bk, books):
    """Read a single run-in entry and its applicable introduction from the printed sidebar."""
    if book == "people-of-the-sands":
        return sands_sidebar(entry, books)
    page, titles = DISCOVERY_SIDEBARS[book]
    if page == 27:
        text = dungeon_discovery_text(books)
        # Printed p. 27 marks only Demolition Charge and Grease Bomb.
        for title in titles:
            suffix = "*:" if title in ("Demolition Charge", "Grease Bomb") else ":"
            text = re.sub(re.escape(title) + r"[®*]?:", title + suffix, text)
    else:
        blocks = fp.read_blocks(bk, page + 2, page + 2)
        text = " ".join(" ".join(block.plain() for block in blocks).split())
    index = titles.index(entry.title)
    start = re.escape(entry.title) + r"(\*)?:\s*"
    stop = re.escape(titles[index + 1]) + r"\*?:" if index + 1 < len(titles) else (
        "Development:" if page == 52 else "$")
    (mark, body), = re.findall(start + r"(.+?)(?=" + stop + ")", text)
    intro = ""
    if mark and page == 27:
        intro, = re.findall(r"Discoveries marked with an asterisk.+?single bomb\.", text)
    elif mark:
        intro, = re.findall(r"Discoveries that modify bombs.+?individual bomb\.", text)
    elif page == 52:
        intro, = re.findall(r"Studying the machine.+?following discoveries\.", text)
    intro = intro.replace("(*)", r"(\*)")
    return intro, [fp.Para("para", [(entry.title + ": ", True, False), (body.strip(), False, False)], page, 0)]


def compare_one(e, book, bk, other=None, class_option_names: set[str] | None = None, books=None) -> list[dict]:
    """The rows of one entry: one per power, from the shared print comparison of the archetype pass."""
    if has_single_option_region(book, e.id):
        return compare_single_option_region(e, bk)
    shape, n = shape_of(e.body)
    base = {"entry": e.id, "shape": shape, "page": e.page, "span": "", "note": ""}
    if book == "ultimate-combat" and e.id in ULTIMATE_COMBAT_INQUISITIONS:
        section = ultimate_combat_inquisition_section(bk, e.id)
        return compare_ultimate_combat_inquisition(e, section, bk.vocab, base)
    powers = powers_of(e)
    if e.id in PRINTED_CLASS_OPTION_TABLES and book == PRINTED_CLASS_OPTION_TABLES[e.id][0]:
        (name, span), = powers
        printed, head = printed_class_option_table(bk, e.id, e.body, first_page(e.page))
        if name != head:
            raise ValueError(f"{e.id}: imported heading differs from the printed head")
        return [dict(base, feature=head, anchor=fp.anchor_of(head), book=book, section="", by="",
                     level_import="", level="", ability_tag=ability_tag_of(head), verdict="agree",
                     reviewed_537="", status="print", links_lost="", print=printed, span_sha256=span,
                     print_sha256=hashlib.sha256(printed.encode()).hexdigest(),
                     note=f"Verified the surrounding prose and all ordered table cells on p. {e.page}.")]
    if book == "ultimate-combat" and e.id == BLACK_MARKET_CONNECTIONS:
        (name, span), = powers
        printed, head = black_market_print(bk, e.body, first_page(e.page))
        if name != head:
            raise ValueError("Black Market Connections: the imported title or ability tag changed")
        return [dict(base, feature=head, anchor=fp.anchor_of(head), book=book, section="", by="",
                     level_import="", level="", ability_tag="Ex", verdict="agree", reviewed_537="",
                     status="print", links_lost="", print=printed, span_sha256=span,
                     print_sha256=hashlib.sha256(printed.encode()).hexdigest(),
                     note="Printed p. 69 preserves the full settlement rule and all eight ordered DC rows.")]
    if book == "adventurers-guide":
        deferred = {
            "ref/invtalent/chroniclers-insight": "Inline talent with seven skill groups; the printed head extraction lacks a tag.",
            "ref/spirit/twice-damned-prince": "Master Duelist is nested within the complete spirit.",
        }
        if e.id in deferred:
            return [dict(base, book=book, feature=name, anchor=fp.anchor_of(name), verdict="hold", status="hold",
                         level_import="", level="", span_sha256=span, note="Deferred to #419: " + deferred[e.id])
                    for name, span in powers]
    e0 = e                               # the entry as it is: its body is what the writer reads
    title = print_match_title(book, e.id, e.title)
    body = print_match_body(book, e.id, e.body)
    if book == "champions-of-purity" and e.id == "ref/ragepower/celestial-totem":
        # The printed 8th-level prerequisite has no lesser-tier requirement.
        body = body.replace(", [lesser celestial totem](ref/ragepower/lesser-celestial-totem)", "")
    if title != e.title or body != e.body:
        e = dataclasses.replace(e, title=title, body=body)
    if shape == "multi":                 # a heading of the import is a head that print sets ("Order Abilities"): its paragraph is its own, not the one above's
        e = dataclasses.replace(e, body=headings_as_names(e.body))
    _, feats = fp.parse_import(e.body, set())
    by_name: dict[str, list] = {}
    for f in feats:
        by_name.setdefault(re.sub(r":$", "", f.name), []).append(f)
    for name, _ in powers:
        print_name = print_match_title(book, e.id, name)
        if print_name != name and print_name in by_name:
            by_name[name] = by_name[print_name]
    bounded = bounded_named_option(book, e.id)
    domain_heading = ""
    domain_spells = None
    if bounded:
        head, *blocks = bounded_option_section(bk, e.id, book)
        page = head.page
        page_found = False
        base["page"] = str(page)
        if e.id.startswith("ref/druiddomain/"):
            domain_heading = e0.body.lstrip().splitlines()[0]
            match = re.fullmatch(r"## (.*?)(?: \{#[^}]+\})?", domain_heading)
            if not match or match[1] != head.plain().strip():
                raise ValueError("the imported domain heading differs from its printed title")
            domain_spells = linked_ultimate_magic_domain_spells(
                e.id, e0.body, blocks[-1].plain(), spell_targets_by_title(CORPUS_ROOT))
        elif book == "blood-of-shadows" and e.id == "ref/blrgbloodline/shadow":
            domain_heading = e0.body.lstrip().splitlines()[0]
            if domain_heading != "## Shadow Bloodline":
                raise ValueError("the imported Shadow Bloodline heading changed")
    elif not e.page.isdigit():
        # This batch’s missing-page recovery is scoped to the Advanced Class Guide.
        found = printed_page(e, bk) if book == "advanced-class-guide" else None
        if found is None:
            return [dict(base, feature=n_, anchor=fp.anchor_of(n_), verdict="nopage", status="hold", level_import="", level="",
                         note="no page is cited, and the head is not printed once in the book", span_sha256=sha) for n_, sha in powers]
        page = found
        page_found = True
    else:
        page = int(e.page)
        page_found = False
    if not bounded:
        last = page + (3 if shape == "multi" else 2)     # a power may continue on the next page
        blocks = fp.read_blocks(bk, max(1, page + fp.PAGE_OFFSET[0] - 1), min(last + fp.PAGE_OFFSET[0], max(bk.pages)), class_option_names)
    if book == "champions-of-purity" and e.id in PURITY_OPTIONS:
        blocks = purity_option_window(bk, e.id)
    if book == "ranged-tactics-toolbox" and e.id in RANGED_SINGLE_OPTIONS:
        blocks = scanned_option_window(bk, e.id, RANGED_SINGLE_OPTIONS)
    if book == "plane-hoppers-handbook" and e.id in PLANE_HOPPER_EXPLOITS:
        blocks = scanned_option_window(bk, e.id, PLANE_HOPPER_EXPLOITS)
    if book == "blood-of-the-moon" and e.id in BLOOD_MOON_OPTIONS:
        blocks = blood_moon_option_window(bk, e.id)
    if book == "demon-hunters-handbook" and e.id.startswith("ref/ragepower/"):
        blocks = demon_hunter_rage_blocks(blocks)
    blocks = curse_blocks(bk, book, e, blocks)
    sidebar_intro = ""
    if book == "magical-marketplace" and shape == "single":
        sidebar_intro, blocks = marketplace_blocks(books, e)
    elif has_option_sidebar(book, e.id):
        sidebar_intro, blocks = discovery_sidebar(book, e, bk, books)
    if book == "inner-sea-world-guide" and e.id.startswith("ref/hkdiscipline/"):
        blocks = world_guide_discipline_blocks(blocks, e.title, books, bk)
    if book == "inner-sea-combat" and shape == "single" and e.id.startswith("ref/talent/"):
        stunt_intro, blocks = inner_sea_stunt(blocks, e.title)
    if book == "cohorts-and-companions" and shape == "single":
        blocks = cohorts_blocks(bk, e.title, blocks)
    if book == "legacy-of-the-first-world" and e.id in LEGACY_FIRST_WORLD_CURSES:
        blocks = legacy_first_world_curse_blocks(bk, e.id)
    if book == "core-rulebook":
        blocks = core_rulebook_table_heads(blocks)
        if shape == "multi" and VARIANTS_ON:
            blocks = core_rulebook_class_tables(blocks)
    if book == "villain-codex" and shape == "single":
        blocks = villain_codex_single_blocks(blocks, e.title)
    if book == "people-of-the-wastes" and e.id == "ref/vigtalent/aquatic-action":
        blocks = people_of_the_wastes_aquatic_action_blocks(blocks)
    unanchored = False
    if shape == "multi" and not bounded:
        anchored = anchor_section(blocks, e.title, {fp.squash(fp.ABILITY_TAG.sub("", n_)) for n_, _ in powers}, group_kind(e))
        if anchored is None or not anchored[1]:
            unanchored = True                      # no title, or no end title: the window runs to the end of the pages
        if anchored is not None:
            blocks = anchored[0]
    section = [fp.Para("title", [(e.title, True, False)], page, 0, 20)] + blocks
    TABLE_HEADS.clear()
    TABLE_HEADS.update(fp.squash(" ".join(c.strip() for c in tab[0].strip().strip("|").split("|"))) for tab in corpus_tables(e0.body))
    res = fp.compare_entry(e, section, bk)
    override = PRINT_TEXT_OVERRIDES.get((book, e.id))
    if book == "blood-of-the-beast" and e.id in GRACEFUL_ATHLETE_CLASS_OPTIONS:
        override = graceful_athlete_special(bk)
    if override is not None and shape == "single":
        # Re-run the shared comparison with a page-reviewed transcription before tag, number,
        # link, decision, and completeness checks. This replaces only the damaged PDF text run.
        printed_row = next((row for row in res["rows"] if row.get("head") and row.get("span")), None)
        if printed_row is not None:
            head = printed_row["head"]
            head_run = head if head.rstrip().endswith(":") else head + ": "
            corrected_section = [
                section[0],
                fp.Para("para", [(head_run, True, False), *print_override_runs(override)], page, 0),
            ]
            corrected = fp.compare_entry(e, corrected_section, bk)
            expected_span = powers[0][1] if powers else ""
            corrected_row = next((row for row in corrected["rows"] if row.get("span") == expected_span), None)
            if corrected_row is None:
                raise ValueError(f"print-text correction for {e.id} did not match its imported power")
            res, section = corrected, corrected_section
    by_span = {r["span"]: r for r in res["rows"] if r["span"]}
    if page_found:
        for r_ in res["rows"]:
            r_["notes"] = list(r_.get("notes") or []) + [f"no page is cited; the head is printed on p. {page}"]
    where = {}                                       # span -> "Publication p. N" of a power that another source of the entry prints
    noend: set[str] = set()                          # spans found in a second-source window that has no end title: they hold
    variants: list[tuple[str, str, tuple]] = []      # (book, page, (title, text, replaced rows)) of a variant section (ruling 65)
    def not_printed(sp):                    # no row, or the print comparison found no head on the cited pages
        return sp not in by_span or any("head not printed" in n_ for n_ in by_span[sp]["notes"])
    for src in (e.data.get("sources") or [])[1:]:
        pub, pgs = src.get("publication"), str(src.get("page", ""))
        for pg in source_pages(pgs):                # a page list ("88, 97") is one window per page (ruling 66, with --variants)
            missing = [f for f in feats if not_printed(f.span_sha())]
            if not missing or other is None:
                break
            power_keys = {fp.namekey(n_) for n_, _ in powers}
            got = other(pub, pg, e, shape, [f for f in missing if fp.namekey(f.name) in power_keys], [f.name for f in feats])      # the variant is found by powers, not by section labels
            if got is None:
                continue
            got, var, ended2 = got
            for v in (var if isinstance(var, list) else [var] if var else []):
                variants.append((pub, str(pg), v))
                got = dict(got, **v[2])
            for sp, r2 in got.items():
                if not_printed(sp) and not any("head not printed" in n_ for n_ in r2["notes"]):
                    by_span[sp] = r2
                    where[sp] = (pub, str(pg))
                    if not ended2:
                        noend.add(sp)
    rows, seen = [], Counter()
    raw_text: dict[str, str] = {}
    if not unanchored:
        _, raw_pfs = fp.split_print(section, [f.name for f in feats])               # the printed span of each power, before the comparison cuts or joins anything
        for pf in raw_pfs:
            raw_text.setdefault(fp.namekey(fp.head_text(pf.head)), " ".join("".join(x[0] for x in para) for para in pf.paras))
        if book == "core-rulebook":
            raw_text = {key: clean_core_rulebook_print(e.id, value) for key, value in raw_text.items()}
    blocks_b = rw.parse_blocks(e0.body.split("\n"))
    cands = rw.candidates(blocks_b, True)
    promo = promoted(blocks_b, cands)
    info = {rw.span_sha(blocks_b[c.start:c.end]): (section_of(blocks_b, c.start), promo.get(c.start - 1)) for c in cands}
    problems = []                                       # what holds every power of the entry
    if unanchored:
        problems.append("the printed title of the entry is not on the cited pages, or its section has no end: the window is not anchored")
    outside = outside_rows(e0.body) if shape == "single" else []        # a multi-power entry's other sections are rows of their own (below)
    outside = [label for label in outside if label not in PRINTED_OUTSIDE_ROWS.get((book, e.id), set())]
    if outside:
        problems.append("import rows outside the powers (" + ", ".join(outside[:4]) + ") are not transcribed from print yet")
    trade_outside = (trade_rows_outside(e0.body, [(v[2][0], v[2][1]) for v in variants])
                     if VARIANTS_ON else TRADE_LABEL.search(e0.body))
    if trade_outside and not (domain_heading and serpent_venom_trade_in_print(e0, blocks)):
        problems.append("a trade row (Replaces/Alters): class-option trades are not written yet")
    taken = set(re.findall(r"\{#([^}]+)\}", e0.body))
    plinks = prereq_links(e0.body)
    if book == "people-of-the-wastes" and e.id == "ref/vigtalent/swamp-concoctions":
        # Ultimate Intrigue p. 14 prints Environment Weapon. Keep the published target.
        plinks = [("Environment weapon" if name == "Environmental weapon" else name, target)
                  for name, target in plinks]
    if book == "people-of-the-wastes" and e.id == "ref/hex/sink":
        plinks.append(("cackle", "ref/hex/cackle"))
    if book == "legacy-of-the-first-world" and e.id == "ref/oraclecurse/pranked":
        plinks += [("possessed oracle", "ref/arc-oracle/possessed-oracle"),
                   ("haunted", "ref/oraclecurse/haunted")]
    anchors_seen: Counter = Counter()
    for name, sha in powers:
        seen[name] += 1
        f = by_name.get(name, [None] * seen[name])[seen[name] - 1] if name in by_name else None
        r = by_span.get(f.span_sha()) if f is not None else None
        if r is not None and f.span_sha() in where:
            r = dict(r, notes=[f"printed in {where[f.span_sha()][0]} p. {where[f.span_sha()][1]}"] + list(r["notes"]))
        section, pr = info.get(sha, ("", None))
        src = where.get(f.span_sha()) if f is not None else None           # a power that another source of the entry prints has its own book and page
        # ruling 63: the tag is print's. The import's head may lack it (the alchemist discoveries of Ultimate Magic print "(Su)" over a name
        # the import wrote without a tag), so the printed head is read; a tag that print and the import both state must agree, else the power holds
        tag, disagree = ability_tag_for_option(book, name, (r or {}).get("head", "")) if shape == "single" else ("", False)
        notes_tag = [f"print's tag differs from the import's: {r.get('head', '')!r} against {name!r}"] if disagree else []
        common = dict(base, feature=name, section=section, book=src[0] if src else book, by="", ability_tag=tag,
                      reviewed_537="yes" if (e.id, sha) in REVIEWED else "", links_lost="", span_sha256=sha)
        if book == "advanced-class-guide" and (r is None or ("head not printed" in r.get("notes", []) and not r.get("print"))):
            rows.append(dict(common, anchor=fp.anchor_of(name), verdict="missing-head", status="hold", level_import="",
                             level="", note="head not printed on the cited page and the next ones", print="", print_sha256=""))
            continue
        if r is None:
            rows.append(dict(common, anchor=fp.anchor_of(name), verdict="missing-head", status="hold", level_import="",
                             level="", note="head not printed on the cited page and the next ones", print="", print_sha256=""))
            continue
        verdict = {"draft": "agree", "print": "differ", "hold": "hold"}[r["status"]]
        note_r = f"resolution of #537: {REVIEWED[(e.id, sha)]}" if (e.id, sha) in REVIEWED else ""
        notes = [n_ for n_ in r["notes"] if n_] + ([note_r] if note_r else []) + notes_tag
        complete_stat_block = printed_stat_block_is_complete(book, e.id, override or r.get("print", ""))
        if complete_stat_block:
            notes = [note for note in notes if not note.startswith("print text may be cut at a page or column break:")]
        if book == "demon-hunters-handbook" and e.id == "ref/ragepower/feast-of-blood":
            common["page"] = "8-9"
        if page_found:
            common["page"] = str(page)
        if book == "inner-sea-world-guide" and e.id in {"ref/hkdiscipline/censor", "ref/hkdiscipline/pentamic-faith"}:
            common["page"] = "278-279"
        status, printed = r["status"], clean_acg_print(e.id, r["print"])
        if book == "ranged-tactics-toolbox":
            printed = ranged_printed_text(e.id, printed)
        if e.id == "ref/arcana/intuitive-protection":
            for spell, target in (("protection from chaos", "protection-from-chaos-evil-good-law"),
                                  ("magic circle against chaos", "magic-circle-against-chaos-evil-good-law")):
                phrase = f"_{spell}_, _evil_, _good_, or _law_"
                printed = printed.replace(phrase, f"[{phrase}](ref/spell/{target})")
            notes = [n for n in notes if not n.startswith("link not placed:")]
        if book == "cohorts-and-companions" and e.id == "ref/discovery/syringe-stirge":
            # The Bestiary citation identifies the stat block, not the construct.
            printed = printed.replace("syringe [stirge](ref/monster/stirge)", "syringe stirge", 1)
            printed = printed.replace("statistics of a stirge", "statistics of a [stirge](ref/monster/stirge)", 1)
        if book == "chronicle-of-legends":
            printed = chronicle_group_boundary(e.id, printed)
            if e.id == "ref/ninjatrick/spiritual-companion":
                printed = printed.replace(" (Pathfinder Player Companion: Legacy of Dragons 26)", "")
        if book == "the-harrow-handbook" and e.id == "ref/hex/soothsayer":
            printed += ("\n\nHexes that affect the misfortune hex, such as cackle, also affect [distraction](ref/hex/distraction). "
                        "Hexes that affect the fortune hex, such as cackle, also affect [protective luck](ref/hex/protective-luck).")
        uw_key_mark = False
        if book == "ultimate-wilderness":
            printed, split_tag = strip_ultimate_wilderness_head_fragment(e.id, printed)
            if split_tag:
                common["ability_tag"] = split_tag
                uw_key_mark = True
                MARKED_HEAD_ENTRIES.add(e.id)
        if book == "core-rulebook":
            printed = clean_core_rulebook_print(e.id, printed)
        if book == "pathfinder-unchained":
            printed = pathfinder_unchained_links(e.id, clean_pathfinder_unchained_print(printed))
        if book == "core-rulebook":
            printed = fp.render_marks(printed)   # keep print's italic markers as TOML-safe Markdown, not internal control bytes
            if shape == "multi" and VARIANTS_ON:
                printed = tidy_print(printed)
        blood_intro = ""
        if book == "advanced-class-guide" and e.id.startswith("ref/ragepower/"):
            power = e.id.rsplit("/", 1)[-1]
            greater = power.startswith("greater-")
            suffix = power.removeprefix("greater-") if greater else power
            if suffix.endswith("-blood") and not suffix.startswith("lesser-"):
                blood_intro = BLOOD_PREREQUISITE_INTROS["greater" if greater else "middle"]
                target_name = suffix if greater else "lesser-" + suffix
                phrase = "middle blood rage power" if greater else "lesser blood rage power"
                target = f"ref/ragepower/{target_name}"
                printed = printed.replace(phrase, f"[{phrase}]({target})", 1)
                raw_key = fp.namekey(fp.head_text(r["head"])) if r.get("head") else ""
                if raw_key:
                    complete = raw_text.get(raw_key, "")
                    if incomplete_paragraph(printed):
                        complete = full_printed_head(bk, e.title, page) or complete
                    if incomplete_paragraph(printed) and complete and not incomplete_paragraph(complete):
                        printed = complete.replace(phrase, f"[{phrase}]({target})", 1)
                        notes = [note for note in notes if not note.startswith("print text may be cut at a page or column break:")]
                    raw_text[raw_key] = blood_intro + " " + (complete or raw_text.get(raw_key, ""))
                printed = blood_intro + "\n\n" + printed
        elemental = book == "blood-of-the-elements" and e.id.startswith("ref/ragepower/")
        if elemental:
            links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", e0.body)
            if e.id.rsplit("/", 1)[1].startswith("greater-"):
                links = [(name, target) for name, target in links if not target.startswith("ref/ragepower/")]
            printed, _ = elemental_totem_print(bk, e0, links)
            for label, target in plinks:
                if target.startswith("ref/ragepower/") and target not in printed:
                    phrase = "standard elemental totem of that type"
                    if phrase in printed:
                        printed = printed.replace(phrase, f"[{phrase}]({target})", 1)
        if notes_tag:
            status = "hold"
        # A corrected print head must not rename a historical class-option anchor.
        anchor = pr[1] if pr else r["anchor"]
        if book in {"blood-of-the-beast", "occult-origins", "legacy-of-the-first-world", "divine-anthology"} and (e.id, name) in fp.IMPORT_HEAD_FIXES:
            anchor = fp.anchor_of(name)
        if book == "horror-adventures" and e.id == "ref/ragepower/flight-response":
            anchor = fp.anchor_of(name)  # #291 keeps the historical spelling.
        anchors_seen[anchor] += 1
        hard = False                                    # an explicit print decision may settle a tag difference under ruling 63
        if anchors_seen[anchor] > 1 or (anchor in taken and not pr):
            notes.append(f"anchor collision: {anchor}")
            status, hard = "hold", True
        if shape == "single" and not single_name_matches_title(book, e.id, e.title, name):
            notes.append("the power's name differs from the title of the entry")
            status, hard = "hold", True
        if "dropped table" in " ".join(notes) and shape == "single":
            printed2, adopted = adopt_tables(printed, e0.body)
            only_table = not any(n_.startswith(("rule word", "number", "hand review")) for n_ in notes)
            if adopted and only_table:
                printed = printed2
                notes = [n_ for n_ in notes if not n_.startswith("dropped table")] + ["ruling 62: the table of the corpus is print's rows, cell by cell: kept as a table"]
                if status == "hold" and r["status"] == "hold" and not hard and not problems:
                    status = "print"
        cut = None if complete_stat_block else incomplete_paragraph(printed)
        if cut and book == "blood-of-the-coven" and e.id == "ref/patron/the-condition-of-all" and coven_spell_list_ends_at_next_patron(bk, printed):
            printed += "."  # Supply terminal punctuation after the verified final list item.
            cut = None
        if cut:
            notes.append(f"print text may be cut at a page or column break: ...{cut}")
            status, hard = "hold", True
        raw_region = raw_text.get(fp.namekey(fp.head_text(r["head"])), "") if (not unanchored and r.get("head")) else ""
        if book == "chronicle-of-legends":
            raw_region = chronicle_group_boundary(e.id, raw_region)
            if e.id == "ref/ninjatrick/spiritual-companion":
                raw_region = raw_region.replace(" (Pathfinder Player Companion: Legacy of Dragons 26)", "")
        if book == "blood-of-the-beast" and e.id in GRACEFUL_ATHLETE_CLASS_OPTIONS:
            raw_region = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", graceful_athlete_special(bk))
        if elemental:
            raw_region, _ = elemental_totem_print(bk, e0)
        lost_s = print_lost(raw_region, printed)
        if lost_s:
            notes.append(f"print sentences that the written text lacks ({len(lost_s)}): " + " | ".join(x[:60] for x in lost_s[:2]))
            status = "hold"
            if not (ruling8_progression_decision(book, e.id, anchor, DECISIONS.get((e.id, anchor)), lost_s, printed)
                    or ruling8_level_gate_decision(book, e.id, anchor, DECISIONS.get((e.id, anchor)), lost_s,
                                                   printed, e0.body)):
                hard = True
        if problems:
            notes += problems
            status = "hold"
        if src:
            common["page"] = src[1]
        if f is not None and f.span_sha() in noend:
            notes.append("the second-source window has no end title: the text may run into another option")
            status, hard = "hold", True
        intro = marked_head_intro(book, e.id) if shape == "single" and (uw_key_mark or r.get("marked") or e.id in MARKED_HEAD_ENTRIES) else ""
        intro_page = marked_head_page(book, e.id) if intro else 0
        if intro:
            printed = intro + "\n\n" + printed
            notes.append("opens with print's sentence about the mark (the section intro)")
            if intro_page and intro_page < page:
                common["page"] = f"{intro_page}-{page}"
        if shape == "single":
            if (book, e.id.split("/")[1]) in COURT_EVIL_INTROS:
                printed = prepend_intro(printed, court_evil_intro(book, e.id, blocks))
                if book == "heroes-of-the-high-court" and e.id.startswith("ref/discovery/"):
                    common["page"] = "10-11"
            printed = prepend_intro(printed, curse_intro(bk, book, e.id))
            if (book, e.id) == ("divine-anthology", "ref/exploit/obfuscated-spellcasting"):
                notes.append("Includes the printed introduction granting arcanists access to the exploit.")
            if e.id == "ref/oraclecurse/infested":
                common["page"] = "104-105"
            if e.id == "ref/oraclecurse/song-bound":
                common["page"] = "12-13"
            if (book, e.id) == ("dirty-tactics-toolbox", "ref/hex/steal-voice"):
                printed = printed.replace("major hex", "[major hex](ref/class/witch#major-hex)", 1)
            if (book, e.id) == ("monster-codex", "ref/discovery/void-bomb"):
                printed = printed.replace("Ifit", "If it")
            if (book, e.id) == ("monster-codex", "ref/oraclecurse/infested"):
                printed = printed.replace("ofinsect", "of insect")
            printed, lost = place_links(printed, plinks)
            if book == "people-of-the-river" and e.id == "ref/ragepower/gearbreaker":
                printed = printed.replace("stacks with hard hitter.", "stacks with [hard hitter](ref/arc-barbarian/numerian-liberator).")
            if book == "heroes-of-the-streets" and e.id in SPELLSTRIKE_ARCANA:
                printed = printed.replace("must have ranged spellstrike", f"must have ranged spellstrike {SPELLSTRIKE_CLARIFICATION}")
                lost = [label for label, target in plinks if f"({target}#ranged-spellstrike)" not in printed and f"({target})" not in printed]
            if e.id == "ref/talent/favored-terrain":
                printed = printed.replace("71_)_", "71)")
            if book == "ultimate-intrigue":
                printed = link_intrigue_class_prerequisites(printed)
                printed = repair_intrigue_italic_link_boundary(printed)
            if book == "core-rulebook":
                printed = core_rulebook_links(e.id, printed)
            if book == "people-of-the-wastes":
                if e.id == "ref/vigtalent/swamp-concoctions":
                    printed = printed.replace("the environment weapon vigilante talent",
                                              "the [environment weapon](ref/vigtalent/environmental-weapon) vigilante talent", 1)
                if e.id == "ref/hex/pollute-water":
                    printed = printed.replace("[blight](ref/spell/blight) hex curse",
                                              "[blight](ref/hex/blight) hex curse")
                printed = fp.final_citations(printed, e.id)
            crossed = option_link_kind_mismatches(book, printed)
            if crossed:
                notes.append("ruling 52: " + "; ".join(
                    f"\"{name}\" names a {target} ({group}) but print says {word}" for name, target, group, word in crossed))
                status, hard = "hold", True
            common["links_lost"] = "|".join(lost)
            printed = drop_unkeyed_link_marks(e.id, printed)
        if book == "blood-of-the-coven" and shape == "single" and e.id.startswith("ref/patron/"):
            printed = coven_patron_eligibility(bk) + "\n\n" + coven_theme_links(printed)
            common["page"] = "14-15"
        if (book == "advanced-race-guide" and e.id in ADVANCED_RACE_GUIDE_DISCOVERY_PAGES.get(page, (None, set()))[1]):
            intro, intro_page = advanced_race_guide_discovery_intro(bk, page)
            printed = intro + "\n\n" + printed
            if intro_page < page:
                common["page"] = f"{intro_page}-{page}"
        if elemental:
            common["page"] = "10-11"
            common["links_lost"] = "|".join(label for label, target in plinks if f"({target})" not in printed)
            if common["links_lost"]:
                status, hard = "hold", True
        if book == "path-of-the-hellknight" and e.id.startswith("ref/hkdiscipline/"):
            printed = hellknight_eligibility(bk) + "\n\n" + printed
        if blood_intro and not hard:
            prerequisite_only = ("number: corpus", "rule 3: the prerequisite row", "link not placed:")
            if notes and all(note.startswith(prerequisite_only) for note in notes):
                notes = ["opens with print's section-intro prerequisite (Advanced Class Guide p. 80)"]
                status = "print"
        if shape == "single" and (e.id.split("/")[1] in HEADING_FAMILIES or has_printed_group_line(book, e.id)):
            gh = ((purity_printed_context(bk, e.id), page)
                  if book == "champions-of-purity" and e.id.startswith("ref/evolution/")
                  else legacy_first_world_unchevolution_group(bk, e.id)
                  if book == "legacy-of-the-first-world" and e.id in LEGACY_FIRST_WORLD_UNCHEVOLUTIONS
                  else advanced_race_guide_evolution_group(bk) if book == "advanced-race-guide" and e.id in ADVANCED_RACE_GUIDE_EVOLUTIONS
                  else group_map(bk).of(e.title, page))
            if gh is None:
                notes.append("no group heading found above the head")
                status, hard = "hold", True
            elif gh[1] > page:
                notes.append(f"the group heading is on p. {gh[1]}, after the cited p. {page}")
                status, hard = "hold", True
            else:
                printed = gh[0] + "\n\n" + printed
                if gh[1] < page:
                    common["page"] = f"{gh[1]}-{page}"           # the sentence is on the page before: the entry cites both (ruling 61)
        if book == "legacy-of-the-first-world" and e.id in LEGACY_FIRST_WORLD_CURSES:
            notes.append("bounded by the printed curse heading and the next title")
        if (book == "champions-of-purity" and not e.id.startswith("ref/evolution/")
                and e.id != "ref/discovery/holy-bombs"):
            printed = prepend_intro(printed, purity_printed_context(bk, e.id))
            if e.id == "ref/discovery/greater-change-alignment":
                common["page"] = "24-25"
        if book == "blood-of-the-moon" and e.id in BLOOD_MOON_OPTIONS and e.id != "ref/discovery/psychoactive-bomb":
            printed = prepend_intro(printed, blood_moon_printed_context(bk, e.id))
            if e.id.startswith("ref/ragepower/"):
                notes = [note for note in notes if note.casefold() != "link not placed: wereboar-kin"]
            if e.id == "ref/arcanedisc/werewolf-shape":
                printed = printed.replace("the werewolf template", "the [werewolf](ref/template/lycanthrope) template")
                printed = printed.replace("natural [lycanthrope](ref/template/lycanthrope)", "natural lycanthrope")
        if book == "plane-hoppers-handbook" and e.id in PLANE_HOPPER_EXPLOITS:
            intro, intro_page = plane_hopper_context(bk, e.id)
            printed = prepend_intro(printed, intro)
            if intro_page < page:
                common["page"] = f"{intro_page}-{page}"
            notes.append(f"Includes the shared exploit introduction on p. {intro_page}.")
        if book == "cohorts-and-companions" and shape == "single":
            printed = prepend_intro(printed, cohorts_eligibility(bk, e.id))
            if not notes:
                notes.append(f"Includes the shared eligibility from Cohorts and Companions p. {page}.")
        if book == "inner-sea-combat" and shape == "single" and e.id.startswith("ref/talent/"):
            printed = prepend_intro(printed, stunt_intro)
        if shape == "single":
            intro = rage_power_intro(book, e.id, blocks)
            printed = prepend_intro(printed, intro)
            if intro and not notes:
                notes.append(f"Includes the shared rage power rules on p. {page}.")
        if book in {"heroes-from-the-fringe", "monster-hunters-handbook", "heroes-of-the-wild", "heroes-of-the-streets", "qadira-jewel-of-the-east"} and shape == "single":
            intro = single_option_intro(book, e.id, page, blocks, r.get("marked"))
            if book == "heroes-of-the-wild" and e.id.startswith("ref/talent/"):
                intro = intro.replace("rouges who act", "rogues who act")
            printed = prepend_intro(printed, intro)
            if intro and not notes:
                notes.append(f"Includes the printed section introduction on p. {page}.")
        if book == "adventurers-guide":
            printed = prepend_intro(printed, adventurers_guide_intro(e.id, page, blocks))
        printed = prepend_intro(printed, sidebar_intro)
        if sidebar_intro and not notes:
            rule = {"magical-marketplace": "section", "people-of-the-sands": "eligibility"}.get(book, "discovery")
            notes.append(f"Includes the shared {rule} rule on p. {page}.")
        if book == "magical-marketplace" and e.id == "ref/hex/discord":
            printed = printed.replace("the cackle hex", "the [cackle](ref/hex/cackle) hex")
        decided = DECISIONS.get((e.id, anchor))
        if print_decision_resolves(decided, status, r["status"], problems, hard):
            status = "print"
            notes.append(f"decision: {decided[1]}")
        elif decided and decided[0] == "print" and print_decision_may_settle(notes_tag, problems, {"notes": notes}):
            status = r["status"]                 # print's tag is the rule (ruling 63): the lead may settle a disagreement
            notes.append(f"decision: {decided[1]}")
        elif decided and decided[0] == "print" and status == "hold" and r["status"] == "hold" and not problems and not hard:
            status = "print"
            notes.append(f"decision: {decided[1]}")
        elif decided and decided[0] == "hold":
            status = "hold"                                  # held by decision, even after a print-text correction
            notes.append(f"held by decision: {decided[1]}")
        if book in {"champions-of-purity", "blood-of-the-moon"}:
            notes.append(f"Bounded to the printed run-in head on p. {page}.")
            if e.id == "ref/ragepower/celestial-totem":
                notes.append("The printed prerequisite is 8th level, with no Lesser Celestial Totem link.")
            if e.id in {"ref/hex/cursed-wound", "ref/hex/swamps-grasp"}:
                notes.append("The Hexes section permits any character capable of using hexes to select these options.")
        if book == "ranged-tactics-toolbox" and e.id in RANGED_SINGLE_OPTIONS:
            notes.append(f"Bounded to the printed run-in head on p. {page}.")
        if e.id.startswith("ref/oraclecurse/") and book in {"blood-of-angels", "blood-of-fiends"}:
            notes.append("Includes the shared first-level choice and restrictions on p. 26.")
        if e.id == "ref/oraclecurse/shattered-psyche":
            notes.append("Bounded by the curse sidebar on p. 57.")
        if e.id == "ref/oraclecurse/covetous":
            notes.append("Restores the multiplication sign and links the steal combat maneuver on p. 8.")
            printed = printed.replace("25 gp �", "25 gp ×").replace("[steal](ref/rule/steal) from", "steal from")
            printed = printed.replace("against steal combat", "against [steal](ref/rule/steal) combat")
        printed = prepend_intro(printed, marked_head_intro(book, e.id) if shape == "single" and (uw_key_mark or r.get("marked") or e.id in MARKED_HEAD_ENTRIES) else "")
        if book == "distant-realms" and shape == "single":
            intro = distant_realms_talent_intro(bk, e.id, bool(r.get("marked")))
            if intro:
                printed = intro + "\n\n" + printed
                notes.insert(0, "opens with print's shared talent eligibility")
        rows.append(dict(common, anchor=anchor, verdict=verdict, status=status,
                         level_import=r["level_import"] if r["level_import"] is not None else "",
                         level=level_of(r["print"]) or "", note="; ".join(notes)[:400].rstrip(), print=printed,
                         print_sha256=hashlib.sha256(printed.encode()).hexdigest()))
    if shape == "multi":
        rows = add_sections(e0, rows, res, feats, powers, by_name, base, book, problems, anchors_seen, variants,
                            domain_heading=domain_heading, domain_spells=domain_spells)
        rows = apply_multi_decisions(rows, e0.id)
        if bounded and e0.id == "ref/inquisition/anger" and not problems:
            link_anger_rage(rows)
    if bounded:
        for row in rows:
            if not row["note"]:
                row["note"] = f"Matched within {head.plain().strip()} ({book}, p. {page})."
            if (e0.id == "ref/blrgbloodline/shadow" and row["anchor"] == "shadow-vision"
                    and row["status"] in SETTLED and not row["level"] and str(row["level_import"]) == "1"):
                row["level"] = 1
                row["note"] += " The bloodrager's class rule gives the first bloodline power at 1st level."
    return fence(rows, shape)


VARIANTS_ON = False                  # ruling 65 variants stay held until a reviewer has read the first settled one (`--variants` turns this on)
PRINT_ONLY_OK = {"classskill", "classskills", "bonusspells", "bonusfeats", "deities"}      # the sections that print sets for every class option of a kind
PRINT_ONLY_OK_DOMAIN = PRINT_ONLY_OK | {"deity", "grantedpower", "grantedpowers", "domainspells"}      # and for a cleric domain of the Core Rulebook (--variants)


def discipline_bonus_spells(body: str, printed: str) -> str | None:
    """Link the printed list only when every imported level and spell agrees in order."""
    sections = re.split(r"(?m)^### Bonus Spells\s*$", body)
    if len(sections) != 2:
        return None
    source = re.split(r"(?m)^(?:\*\*Discipline Powers\*\*|#{2,6} )", sections[1], maxsplit=1)[0].strip()
    pairs = re.split(r"\n\s*\n", source)
    items = printed.removesuffix(".").split(", ")
    if len(pairs) != 18 or len(items) != 9 or not printed.endswith("."):
        return None
    linked = []
    for index, level in enumerate(("1st", "4th", "6th", "8th", "10th", "12th", "14th", "16th", "18th")):
        if pairs[2 * index] != f"**{level} Level**":
            return None
        original = re.fullmatch(r"\*\*Details:\*\* \[([^\]]+)\]\((ref/spell/[\w-]+)\)(.*)", pairs[2 * index + 1])
        spell = re.fullmatch(r"_([^_]+)_(.*?) \(" + level + r"\)", items[index])
        if not original or not spell or original[1].casefold() != spell[1].casefold() or original[3] != spell[2]:
            return None
        linked.append(f"_[{spell[1]}]({original[2]})_{spell[2]} ({level})")
    return ", ".join(linked) + "."


def linked_deity_list(entry_id: str, body: str, printed: str) -> str | None:
    """Link the standalone deity list only when all names match in order."""
    original = re.search(r"(?ms)^(?:\*\*Associated Deities\*\*\n\n\*\*Details:\*\*|\*\*Deities:\*\*) (.*?)(?=\n\n|\Z)", body)
    if not original or not printed.endswith("."):
        return None
    source_names = " ".join(original[1].split()).removesuffix(".").split(", ")
    printed_names = printed.removesuffix(".").split(", ")
    if len(source_names) != len(printed_names):
        return None
    if source_names == printed_names == ["Any deity"]:
        return printed

    # Order is the only one of these named lists with plain text in the import.
    order_targets = {"Abadar": "ref/faith/abadar", "Iomedae": "ref/faith/iomedae", "Sarenrae": "ref/faith/sarenrae"}
    targets, linked = set(), []
    for previous, name in zip(source_names, printed_names):
        match = re.fullmatch(r"\[([^\]]+)\]\((ref/faith/[\w-]+)\)", previous)
        if match:
            label, target = match.groups()
        elif entry_id == "ref/inquisition/order" and previous in order_targets:
            label, target = previous, order_targets[previous]
        else:
            return None
        if label.casefold() != name.casefold() or target in targets:
            return None
        targets.add(target)
        linked.append(f"[{name}]({target})")
    return ", ".join(linked) + "."


def shadow_bloodline_spells(body, printed, spell_targets):
    imported = re.findall(r"(?m)^\*\*Spells:\*\* (.*)$", body)
    spells = printed.removesuffix(".").split(", ")
    result = []
    if not printed.endswith(".") or len(spells) != 4 or len(imported) != 4:
        return None
    for level, before, after in zip(("7th", "10th", "13th", "16th"), imported, spells):
        match = re.fullmatch(r"_([^_]+)_ \(" + level + r"\)", after)
        if not match or norm(before).casefold() != after.replace("_", "").casefold():
            return None
        name = match[1]
        candidates = spell_targets.get(domain_spell_key(name), set())
        if len(candidates) != 1:
            return None
        target, = candidates
        result.append(f"_[{name}]({target})_ ({level})")
    return ", ".join(result) + "."


def add_sections(e, power_rows: list[dict], res: dict, feats: list, powers: list, by_name: dict, base: dict, book: str,
                 problems: list[str], anchors_seen: Counter, variants: list | None = None, *,
                 domain_heading: str = "", domain_spells: str | None = None) -> list[dict]:
    """A multi-power entry is its opening, the sections that print sets (Class Skill, Bonus Spells, Bonus Feats, a section label like
    "Bloodline Powers") and its powers, in print order: the rows of the print comparison that no power owns are rows of their own
    (`shape` "section", `anchor` "opening" for the opening text), and the converted body is those rows in order."""
    by_sha = {sha: r for (name, sha), r in zip(powers, power_rows)}
    f_spans = {}
    seen: Counter = Counter()
    for name, sha in powers:
        seen[name] += 1
        f = by_name.get(name, [None] * seen[name])[seen[name] - 1] if name in by_name else None
        if f is not None:
            f_spans[f.span_sha()] = sha
    ordered: list[dict] = []
    opening = "\n\n".join(res.get("opening") or [])
    if domain_heading:
        opening = "\n\n".join(part for part in (domain_heading, opening) if part)
    sec = dict(base, shape="section", book=book, by="", ability_tag="", reviewed_537="", links_lost="", level_import="", level="", section="")
    if opening:
        ocut = incomplete_paragraph(opening)
        opening_title = re.sub(r" \{#[^}]+\}$", "", domain_heading[3:]) if domain_heading else "(opening)"
        ordered.append(dict(sec, feature=opening_title, anchor="opening", verdict="agree", status="hold" if ocut else "print", span_sha256="",
                            note="the opening text of print" + (f"; print text may be cut at a page or column break: ...{ocut}" if ocut else ""),
                            print=opening, print_sha256=hashlib.sha256(opening.encode()).hexdigest()))
    used = set()
    for r_ in res["rows"]:
        sha = f_spans.get(r_["span"]) if r_["span"] else None
        if sha is not None and sha in by_sha:
            ordered.append(by_sha[sha])
            used.add(sha)
            continue
        if "head not printed" in r_["notes"] and not r_["print"]:
            continue                                                   # an import head that print lacks: no section to write
        anchors_seen[r_["anchor"]] += 1
        status = r_["status"] if not problems and anchors_seen[r_["anchor"]] == 1 else "hold"
        notes = list(r_["notes"]) + ([f"anchor collision: {r_['anchor']}"] if anchors_seen[r_["anchor"]] > 1 else []) + problems
        hard = anchors_seen[r_["anchor"]] > 1
        label = r_["head"]
        if "head printed, not in the import" in " ".join(r_["notes"]) and fp.squash(re.sub(r"\s*\(.*$", "", label)) not in (PRINT_ONLY_OK_DOMAIN if VARIANTS_ON else PRINT_ONLY_OK):
            notes.append("a section that print sets and the import lacks: not settled (a bold head of a table or of another option can read as one)")
            status = "hold"
        if re.search(r"[a-z][A-Z]", label):
            notes.append("the label has capitals inside a word (OCR small capitals): not settled")
            status = "hold"
        cut = incomplete_paragraph(r_["print"])
        if cut:
            notes.append(f"print text may be cut at a page or column break: ...{cut}")
            status, hard = "hold", True
        if re.match(r"^(?:- |\* |\||\d+[.)] )", r_["print"].lstrip()):
            notes.append("the section opens with a list or a table: not settled (the run-in label cannot lead it)")
            status, hard = "hold", True
        if re.search(r"[a-z][A-Z]", label):
            hard = True
        decided = DECISIONS.get((getattr(e, "id", ""), r_["anchor"]))
        if decided and decided[0] == "print" and status == "hold" and not problems and not hard:
            status = "print"                      # a reviewed decision settles the reader's number, rule-word and link holds of a section (ruling 3)
            notes.append(f"decision: {decided[1]}")
        printed_s = tidy_print(r_["print"]) if VARIANTS_ON else r_["print"]
        if domain_heading and label == "Domain Spells":
            if domain_spells is None:
                status = "hold"
                notes.insert(0, "the nine printed spell levels, names, qualifiers and existing targets could not be matched")
            elif not problems and not hard:
                printed_s, status = domain_spells, "print"
                notes = ["Nine printed spell levels and qualifiers match. Links carry the spell identities marked by the source key on p. 33."]
        if label == "Deities" and (getattr(e, "id", "").startswith("ref/inquisition/") or getattr(e, "id", "") == "ref/blessing/shadow") and bounded_named_option(book, e.id):
            linked = linked_deity_list(e.id, e.body, printed_s)
            if linked is None:
                status = "hold"
                notes.insert(0, "the printed deity list does not match the complete imported list in order")
            else:
                printed_s = linked
                notes.append("The standalone printed deity list matches the imported names in order.")
        if book == "blood-of-shadows" and getattr(e, "id", "") == "ref/blrgbloodline/shadow" and label == "Bonus Spells":
            linked = shadow_bloodline_spells(e.body, printed_s, spell_targets_by_title(CORPUS_ROOT))
            if linked is None:
                status = "hold"
                notes.insert(0, "the four printed spells, levels or canonical targets differ from the import")
            else:
                printed_s = linked
                notes.append("All four levels match the import. Bonus Spells links darkvision to the spell.")
        if getattr(e, "id", "").startswith("ref/discipline/") and label == "Bonus Spells":
            linked = discipline_bonus_spells(e.body, printed_s)
            if linked is None:
                status = "hold"
                notes.append("the imported bonus spell list differs from print")
            elif not problems and not hard and all(n.startswith("number: corpus - / print ") for n in r_["notes"]):
                printed_s, status = linked, "print"
                notes = ["All nine imported spell names and levels match print in order."]
            else:
                status = "hold"
        ordered.append(dict(sec, feature=r_["head"], anchor=r_["anchor"], verdict={"draft": "agree", "print": "differ", "hold": "hold"}[r_["status"]],
                            status=status, span_sha256=r_["span"], note="; ".join(notes)[:400], print=printed_s,
                            print_sha256=hashlib.sha256(printed_s.encode()).hexdigest()))
    ordered += [r for sha, r in by_sha.items() if sha not in used]       # a power that print has nowhere on the pages (a hold)
    olds = old_heading_levels(e.body)
    for pub, pg, (vtitle, vtext, _, vpage, vended) in variants or []:             # ruling 65: the variant is its own unlisted section, with its book and the printed page
        theirs = [r for r in ordered if r["shape"] == "multi" and r["book"] == pub]
        if VARIANTS_ON:
            theirs = [r for r in theirs if r["print"] and norm(r["print"]) in norm(vtext)]       # ruling 66: the powers of this window that lie in its text (a book can print two variants of an entry)
            for r in theirs:
                if r["status"] == "hold" and not r["note"].startswith("head not printed"):
                    r["status"] = "print"         # the power is written as part of the variant section: print's text, with its own differences from the corpus noted
                    r["note"] = (r["note"] + "; " if r["note"] else "") + f"ruling 66: the text is the variant section's ({vtitle})"
        inside = bool(theirs) and all(norm(r["print"]) in norm(vtext) for r in theirs if r["print"])        # every power that it holds lies inside its text (and it holds one)
        vslug = fp.anchor_of(vtitle)
        # the import has a heading for it ("### Seaborn (Wildblooded Mutation)"): the section keeps that heading's key, written out
        old = next((s for s in olds if slug_match(s, vslug)), vslug)
        ordered.append(dict(sec, shape="variant", feature=vtitle, anchor=old, book=pub, page=str(vpage), verdict="agree",
                            status="hold" if (any(r["status"] == "hold" for r in theirs) or problems or not inside or not vended or not VARIANTS_ON or incomplete_paragraph(vtext)) else "print",
                            span_sha256="",
                            note=f"a variant that {pub} p. {vpage} prints under its own title" + ("" if inside else "; no power of the entry is inside its text, or one is not")
                            + ("" if vended else "; its section has no end title") + ("" if VARIANTS_ON else "; variants are held until a reviewer has read the first settled one (--variants)")
                            + (f"; print text may be cut: ...{incomplete_paragraph(vtext)}" if incomplete_paragraph(vtext) else ""), print=vtext,
                            print_sha256=hashlib.sha256(vtext.encode()).hexdigest()))
    if VARIANTS_ON:
        vslugs = {fp.anchor_of(v[2][0]) for v in variants or []}
        for r in ordered:          # an import power that print has no head for, in the import's section of a variant that print sets: the section is print's text (ruling 66)
            sec_slug = fp.slugify(fp.ABILITY_TAG.sub("", r.get("section", ""))) if r.get("section") else ""
            if (r["shape"] == "multi" and r["status"] == "hold" and r["note"].startswith("head not printed") and not r["print"]
                    and sec_slug and any(slug_match(sec_slug, v) for v in vslugs)):
                r["status"] = "print"
                r["note"] = r["note"] + "; ruling 66: it is part of the import's section of a variant that print sets; the text is the section's"
        texts = [norm(v[2][1]) for v in variants or []]
        for r in ordered:      # a power that another book prints must lie in a variant section: the writer leaves it out of the body (it is the section's text)
            if r["shape"] == "multi" and r["book"] != book and r["status"] in SETTLED and not any(r["print"] and norm(r["print"]) in t for t in texts):
                r["status"] = "hold"
                r["note"] = (r["note"] + "; " if r["note"] else "") + f"printed in {r['book']} p. {r['page']}, but no variant section holds its text"
    have = {fp.slugify(fp.ABILITY_TAG.sub("", r["feature"])) for r in ordered} | {r["anchor"] for r in ordered if r["shape"] == "variant"}
    have |= {SECTION_ALIASES[x] for x in list(have) if x in SECTION_ALIASES}
    for slug in olds:
        if slug not in have:
            for r in ordered:
                r["status"] = "hold"
                r["note"] = (r["note"] + "; " if r["note"] else "") + f"the heading `{slug}` of the import has no row in print: its key would move"
            break
    return ordered


DECISIONS: dict[tuple[str, str], tuple[str, str]] = {}


def run_audit(args) -> int:
    """The print-coverage check over the class options of a book that are written already (the rule of #380 on #364's and later conversions): for each
    written entry the printed span of each of its heads, read again from the pages, against the entry's body. Prints the sentence and its printed head for every
    entry that the check holds. Read only."""
    corpus = Path(args.corpus).resolve()
    book = args.book
    fp.configure_book(book)
    sentence_audit = _load("written_sentence_audit_for_class_options", "class-options/check-written-sentences.py")
    pdf = class_option_pdf(Path(args.books), fp.publication_title(corpus, book))
    bk = fp.load_book(fp.book_xml(pdf, Path(args.cache)))
    install_split([x.title for x in load_class_options(corpus)] + (["Master Strike (Ex)"] if book == "core-rulebook" else []), book)
    class_option_names = reader_names_for_book(corpus, book)
    held, n, skipped = 0, 0, 0
    others = [print_match_title(book, x.id, x.title) for x in load_class_options(corpus, book)]  # a printed head of another option ends the span
    rows = read_tsv(tsv_file(corpus, book))
    written = {eid for eid in {r["entry"] for r in rows} if all(r["status"] == LEDGER for r in rows if r["entry"] == eid)}
    for e in load_class_options(corpus, book):
        page = first_page(e.page)
        if e.id not in written or page is None:
            continue
        if has_single_option_region(book, e.id) or book == "plane-hoppers-handbook" and e.id in PLANE_HOPPER_EXPLOITS:
            if has_single_option_region(book, e.id):
                links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", e.body)
                printed, head = single_option_region_print(bk, e.id, page, links)
            else:
                printed, head = plane_hopper_printed_single(bk, e.id, last_page(e.page))
            n += 1
            plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", printed)
            missing = print_lost(plain, e.body)
            if missing:
                held += 1
                print(f"{head}: missing {missing}")
            continue
        if e.id in PRINTED_CLASS_OPTION_TABLES and book == PRINTED_CLASS_OPTION_TABLES[e.id][0]:
            printed, head = printed_class_option_table(bk, e.id, e.body, page)
            n += 1
            prose = "\n".join(line for line in printed.splitlines() if not line.startswith(("|", "#")))
            plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", prose)
            missing = print_lost(plain, e.body)
            if missing:
                held += 1
                print(f"{head}: missing {missing}")
            continue
        if book == "ultimate-combat" and e.id == BLACK_MARKET_CONNECTIONS:
            printed, head = black_market_print(bk, e.body, page)
            n += 1
            prose, _, _ = printed.partition("\n\n")
            prose = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", prose)
            missing = print_lost(prose, e.body)
            if missing:
                held += 1
                print(f"{head}: missing {missing}")
            continue
        if book == "champions-of-purity" and e.id in PURITY_OPTIONS:
            printed, head = purity_printed_single(bk, e.id, page)
            n += 1
            plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", printed)
            missing = print_lost(plain, e.body)
            if missing:
                held += 1
                print(f"{head}: missing {missing}")
            continue
        if book == "ranged-tactics-toolbox" and e.id in RANGED_SINGLE_OPTIONS:
            printed, head = ranged_printed_single(bk, e.id, page)
            n += 1
            missing = print_lost(printed, e.body)
            if missing:
                held += 1
                print(f"{head}: missing {missing}")
            continue
        if book == "blood-of-the-moon" and e.id in BLOOD_MOON_OPTIONS:
            printed, head = blood_moon_printed_single(bk, e.id, page)
            n += 1
            plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", printed)
            missing = print_lost(plain, e.body)
            if missing:
                held += 1
                print(f"{head}: missing {missing}")
            continue
        if book == "magical-marketplace":
            intro, head, body = marketplace_power(Path(args.books), e)
            n += 1
            plain_intro = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", intro)
            missing = print_lost(prepend_intro(body, plain_intro), e.body)
            if missing:
                held += 1
                print(f"{head}: missing {missing}")
            continue
        if book == "blood-of-the-elements" and e.id.startswith("ref/ragepower/"):
            n += 1
            printed, _ = elemental_totem_print(bk, e)
            missing = print_lost(printed, e.body)
            if missing:
                held += 1
                print(f"{e.id}: {len(missing)} missing printed sentences")
            continue
        if book == "blood-of-the-beast" and e.id in GRACEFUL_ATHLETE_CLASS_OPTIONS:
            n += 1
            printed = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", graceful_athlete_special(bk))
            lost = print_lost(printed, e.body, errata_fixes(corpus, e.id))
            if lost:
                held += 1
                print(f"{e.id} (blood-of-the-beast p. 6), shared Graceful Athlete Special: {len(lost)} printed sentences that the entry lacks")
                for sentence in lost[:4]:
                    print("    " + sentence[:240])
            continue
        head_page = last_page(e.page) or page
        print_title = print_match_title(book, e.id, e.title)
        heads = [print_title] + re.findall(r"^#{2,6}\s+(.*?)(?:\s*\{#[^}]*\})?\s*$", e.body, re.M) + re.findall(r"^\*\*([^*\n]{2,60}?):?\*\*", e.body, re.M)
        multi = len(re.findall(r"^#{2,6}\s+", e.body, re.M)) > 1
        last = head_page + (3 if multi else 2)
        blocks = fp.read_blocks(bk, max(1, page + fp.PAGE_OFFSET[0] - 1), min(last + fp.PAGE_OFFSET[0], max(bk.pages)), class_option_names)
        if book == "demon-hunters-handbook" and e.id.startswith("ref/ragepower/"):
            blocks = demon_hunter_rage_blocks(blocks)
        blocks = curse_blocks(bk, book, e, blocks)
        sidebar_intro = ""
        if has_option_sidebar(book, e.id):
            sidebar_intro, blocks = discovery_sidebar(book, e, bk, Path(args.books))
        if book == "inner-sea-world-guide" and e.id.startswith("ref/hkdiscipline/"):
            blocks = world_guide_discipline_blocks(blocks, e.title, Path(args.books), bk)
        if book == "inner-sea-combat" and e.id.startswith("ref/talent/"):
            _, blocks = inner_sea_stunt(blocks, e.title)
        if book == "cohorts-and-companions":
            blocks = cohorts_blocks(bk, e.title, blocks)
        if book == "legacy-of-the-first-world" and e.id in LEGACY_FIRST_WORLD_CURSES:
            blocks = legacy_first_world_curse_blocks(bk, e.id)
        if book == "core-rulebook":
            blocks = core_rulebook_table_heads(blocks)
        if book == "villain-codex" and not multi:
            blocks = villain_codex_single_blocks(blocks, e.title)
        if book == "people-of-the-wastes" and e.id == "ref/vigtalent/aquatic-action":
            blocks = people_of_the_wastes_aquatic_action_blocks(blocks)
        if bounded_named_option(book, e.id):
            try:
                head, *blocks = bounded_option_section(bk, e.id, book)
            except ValueError as error:
                held += 1
                print(f"{e.id}: {error}")
                continue
            if head.page != page:
                held += 1
                print(f"{e.id}: cites p. {page}, printed title is on p. {head.page}")
                continue
            if e.id.startswith("ref/druiddomain/"):
                listed = domain_spell_list(e.body)
                expected = linked_ultimate_magic_domain_spells(
                    e.id, e.body, blocks[-1].plain(), spell_targets_by_title(corpus))
                if listed is None or expected is None or listed[1] != [line[3:] for line in expected.splitlines()]:
                    held += 1
                    print(f"{e.id}: the written domain spell list differs from its printed levels, names, qualifiers or targets")
                    continue
                blocks = blocks[:-1]
        elif book == "ultimate-combat" and e.id in ULTIMATE_COMBAT_INQUISITIONS:
            try:
                head, *blocks = ultimate_combat_inquisition_section(bk, e.id)
            except ValueError as error:
                held += 1
                print(f"{e.id}: {error}")
                continue
            if head.page != page:
                held += 1
                print(f"{e.id}: cites p. {page}, printed title is on p. {head.page}")
                continue
        elif multi:
            anchored = anchor_section(blocks, e.title, {fp.squash(fp.ABILITY_TAG.sub("", h)) for h in heads}, group_kind(e))
            if anchored is not None:
                blocks = anchored[0]
        _, pfs = fp.split_print([fp.Para("title", [(print_title, True, False)], page, 0, 20)] + blocks, heads + others)
        if e.id == "ref/oraclecurse/elemental-imbalance":
            # The p. 29 right-column heading is split across two printed lines; use the
            # reviewed region transcription instead of requiring a synthetic single-line head.
            n += 1
            printed = sentence_audit.PRINT_REGION_TEXT[(book, e.id)]
            lost = print_lost(printed, e.body, errata_fixes(corpus, e.id))
            if lost:
                held += 1
                print(f"{e.id} ({book} p. {e.page}), split printed head 'ELEMENTAL IMBALANCE (ORACLE CURSE)': {len(lost)} printed sentences that the entry lacks")
                for sentence in lost[:4]:
                    print("    " + sentence[:240])
            continue
        want = {fp.namekey(fp.ABILITY_TAG.sub("", h)) for h in heads} | {fp.namekey(inverted(h)) for h in heads}
        mine, seen = [], set()
        for pf in pfs:
            k = fp.namekey(fp.ABILITY_TAG.sub("", fp.head_text(pf.head)))
            if k in want and k not in seen:                  # the first head of each name: the next entry's "Edicts" is not this one's
                seen.add(k)
                mine.append(pf)
        n += 1
        if not mine:
            skipped += 1
            print(f"  {e.id}: no printed head found on the cited pages")
            continue
        for pf in mine:
            printed = " ".join("".join(x[0] for x in para) for para in pf.paras)
            if book == "chronicle-of-legends":
                printed = chronicle_group_boundary(e.id, printed)
                if e.id == "ref/ninjatrick/spiritual-companion":
                    printed = printed.replace(" (Pathfinder Player Companion: Legacy of Dragons 26)", "")
            if book == "distant-realms":
                intro = distant_realms_talent_intro(bk, e.id, pf.marked)
                if intro:
                    printed = intro + "\n\n" + printed
            printed = sentence_audit.printed_region_text(book, e.id, printed)
            if book == "core-rulebook":
                printed = clean_core_rulebook_print(e.id, printed)
            if book == "pathfinder-unchained":
                printed = pathfinder_unchained_links(e.id, clean_pathfinder_unchained_print(printed))
            if book == "blood-of-the-coven" and e.id.startswith("ref/patron/"):
                printed = coven_patron_eligibility(bk) + " " + printed
            printed = prepend_intro(printed, curse_intro(bk, book, e.id))
            printed = prepend_intro(printed, sidebar_intro)
            body = e.body
            if book == "heroes-of-the-streets" and e.id in SPELLSTRIKE_ARCANA:
                body = " ".join(body.split()).replace(" " + SPELLSTRIKE_CLARIFICATION, "")
            lost = print_lost(printed, body, errata_fixes(corpus, e.id))
            if lost:
                held += 1
                print(f"{e.id} ({book} p. {e.page}), head {fp.head_text(pf.head)!r}: {len(lost)} printed sentences that the entry lacks")
                for s in lost[:4]:
                    print("    " + s[:240])
    print(f"audit of {book}: {n} written entries read, {skipped} with no printed head found on the pages, {held} heads held by the check")
    return 0


def select_entries(entries, ids):
    if not ids:
        return entries
    missing = set(ids) - {entry.id for entry in entries}
    if missing:
        raise SystemExit("class options outside the selected book or families: " + ", ".join(sorted(missing)))
    return [entry for entry in entries if entry.id in ids]


def run_compare(args) -> int:
    global CORPUS_ROOT
    corpus = Path(args.corpus).resolve()
    CORPUS_ROOT = corpus
    GROUP_OF_TARGET.clear()
    book = args.book
    title = fp.publication_title(corpus, book)
    fp.configure_book(book)
    pdf = class_option_pdf(Path(args.books), title)
    if not pdf:
        raise SystemExit(f"no copy of {title!r} under {args.books}")
    bk = fp.load_book(fp.book_xml(pdf, Path(args.cache)))
    FAMILY_OF_TITLE.clear()
    FAMILY_OF_TITLE.update({fp.namekey(x.title): x.id.split("/")[1] for x in load_class_options(corpus)})
    INTRO_MARK["by"] = {}
    if book in INTRO_MARKS_BOOKS:
        INTRO_MARK["by"] = IntroMarkMap(bk).by_family
    INTRO_MARK_TEXT.clear()
    for family, (marker, prefer) in INTRO_MARK_SPECS.get(book, {}).items():
        intro = IntroMarkMap(bk, marker, prefer)
        INTRO_MARK_TEXT[(book, family)] = (intro.text, intro.page)
        if book == "ultimate-wilderness" and family == "discovery" and not intro.text:
            INTRO_MARK_TEXT[(book, family)] = ("Discoveries marked with a dagger (†) modify bombs and do not stack.", 34)
    families = set(args.families.split(",")) if args.families else None
    everything = load_class_options(corpus, book)
    class_option_names = reader_names_for_book(corpus, book)
    MARKED_HEAD_ENTRIES.clear()
    if book == "champions-of-purity":
        read_purity_bomb_mark(bk)
    if book == "blood-of-the-moon":
        read_blood_moon_bomb_mark(bk)
    for entry in everything:
        family = entry.id.split("/")[1]
        if family not in INTRO_MARK_SPECS.get(book, {}):
            continue
        page_match = re.match(r"\d+", entry.page)
        if not page_match:
            continue
        page = int(page_match.group())
        blocks = fp.read_blocks(bk, max(1, page + fp.PAGE_OFFSET[0] - 1), min(page + 2 + fp.PAGE_OFFSET[0], max(bk.pages)), class_option_names)
        section = [fp.Para("title", [(entry.title, True, False)], page, 0, 20)] + blocks
        _, printed_heads = fp.split_print(section, [entry.title])
        title_key = fp.namekey(entry.title)
        if any((pf.marked or re.search(r"[*†‡]", fp.head_text(pf.head))) and fp.namekey(fp.ABILITY_TAG.sub("", re.sub(r"[*†‡]", "", fp.head_text(pf.head)))) == title_key
               for pf in printed_heads):
            MARKED_HEAD_ENTRIES.add(entry.id)
    # Re-check marked heads already written in earlier runs; the imported head may no
    # longer be available to the print-head scan after the entry has been rewritten.
    MARKED_HEAD_ENTRIES.update(
        row["entry"] for row in read_tsv(tsv_file(corpus, book))
        if row.get("status") == LEDGER and "opens with print's sentence about the mark" in row.get("note", "")
    )
    names: list[str] = []
    acg_written: dict[str, list[str]] = {}
    acg_ids = {x.id for x in load_class_options(corpus, "advanced-class-guide")}
    for row in read_tsv(tsv_file(corpus, "advanced-class-guide")):
        if row["entry"] in acg_ids and row["status"] == LEDGER:
            acg_written.setdefault(row["entry"], []).append(row["feature"])
    for x in load_class_options(corpus):
        names.append(x.title)                      # a converted option has no import row left, but its italic head still ends the text above it
        if shape_of(x.body)[0] != "none":
            for f in fp.parse_import(x.body, set())[1]:
                names += [f.name, fp.tail_name(f.name)]
        elif x.book == "advanced-class-guide":
            # Written ACG entries no longer expose imported feature names in the body. Keep them
            # in the same order as before conversion so this batch does not change other books.
            for feature in acg_written.get(x.id, []):
                names += [feature, fp.tail_name(feature)]
    install_split(names + (["Master Strike (Ex)"] if book == "core-rulebook" else []), book)
    STOP_TITLES.clear()
    STOP_TITLES.update(fp.squash(re.sub(r"\s*\((?:[A-Z]{2,4}|HotW)\)\s*$", "", x.title)) for x in load_class_options(corpus))
    if book == "core-rulebook" and VARIANTS_ON:      # the title that opens the next chapter of the book ends the last option of a class (the Weather domain, the Undead bloodline, the Universalist school)
        STOP_TITLES.update(fp.squash(x) for x in ("Barbarian", "Bard", "Cleric", "Druid", "Fighter", "Monk", "Paladin", "Ranger", "Rogue", "Sorcerer", "Wizard", "Familiars",
                                                  "Class Skills", "Class Features"))
    fp.KNOWN_OPTIONS[:] = [fp.item_tokens(x.title) for x in load_class_options(corpus)]      # ruling 60: a sentence that names a longer option holds
    REVIEWED.update(reviewed_spans(corpus))
    DECISIONS.clear()
    DECISIONS.update(read_decisions(decisions_file(corpus, book)))
    books_seen: dict[str, object] = {}

    def other(pub: str, pg: int, e, shape: str, missing: list, expected: list[str]):
        """The comparison of an entry against another book that prints some of its powers (an elemental bloodline is in Advanced Player's
        Guide p. 136 and Ultimate Magic p. 72): its rows by span, or None when there is no copy of that book."""
        if pub not in books_seen:
            fp.configure_book(pub)
            pdf2 = fp.find_pdf(Path(args.books), fp.publication_title(corpus, pub))
            books_seen[pub] = fp.load_book(fp.book_xml(pdf2, Path(args.cache))) if pdf2 else None
            fp.configure_book(book)                  # the book at hand again: a source with no copy must not leave its switches on
        bk2 = books_seen[pub]
        if bk2 is None:
            return None
        fp.configure_book(pub)
        try:
            last2 = pg + (3 if shape == "multi" else 1)
            blocks2 = fp.read_blocks(bk2, max(1, pg + fp.PAGE_OFFSET[0] - 1), min(last2 + fp.PAGE_OFFSET[0], max(bk2.pages)),
                                     class_option_names if pub == book else None)
            if VARIANTS_ON and pub in TABLE_ENDS:
                blocks2 = core_rulebook_class_tables(blocks2, pub)
            anchored2 = anchor_section(blocks2, e.title, {fp.squash(fp.ABILITY_TAG.sub("", n_)) for n_ in expected}, group_kind(e))
            win = anchored2[0] if anchored2 is not None else blocks2          # the second source's section of the same title, else the whole window (a variant has its own title)
            res2 = fp.compare_entry(e, [fp.Para("title", [(e.title, True, False)], pg, 0, 20)] + win, bk2)
            linked = {fp.namekey(fp.head_text(r["head"])): r["print"] for r in res2["rows"] if r.get("head") and r.get("print")}
            return ({r["span"]: r for r in res2["rows"] if r["span"]}, variant_section(blocks2, bk2, e, missing, expected, linked),
                    anchored2[1] if anchored2 is not None else True)           # a window with no end title holds
        finally:
            fp.configure_book(book)
    entries = [x for x in everything if not families or x.id.split("/")[1] in families]
    if book == "ranged-tactics-toolbox":
        entries = [x for x in entries if x.id in RANGED_SINGLE_OPTIONS]
    entries = select_entries(entries, args.entries)
    ledger_before = read_tsv(tsv_file(corpus, book))
    pending_ids = {r["entry"] for r in ledger_before if r["status"] != LEDGER}
    preserved = {r["entry"] for r in ledger_before
                 if r["entry"] in pending_ids and r["status"] == LEDGER
                 and (book, r["entry"], r["anchor"]) in PARTIAL_VARIANTS}
    for entry in entries:
        if entry.id in preserved:
            print(f"held: {entry.id}: preserving the reviewed partial variant ledger")
    entries = [entry for entry in entries if entry.id not in preserved]
    cen = census(entries)
    rows, props = [], {}
    for e in entries:
        if shape_of(e.body)[0] == "none":
            continue
        try:
            if book == "advanced-class-guide" and e.id == ALCHEMIST_DISCOVERY:
                anthology_pdf = class_option_pdf(Path(args.books), fp.publication_title(corpus, "arcane-anthology"))
                if not anthology_pdf:
                    raise ValueError("Arcane Anthology is required to verify supplemental Anointings access")
                fp.configure_book("arcane-anthology")
                try:
                    anthology = fp.load_book(fp.book_xml(anthology_pdf, Path(args.cache)))
                finally:
                    fp.configure_book(book)
                compared_rows = compare_alchemist_discovery(e, bk, anthology)
            else:
                compared_rows = compare_one(e, book, bk, other, class_option_names, Path(args.books))
        except ValueError as error:
            if not (bounded_named_option(book, e.id)
                    or e.id in PRINTED_CLASS_OPTION_TABLES and book == PRINTED_CLASS_OPTION_TABLES[e.id][0]
                    or book == "champions-of-purity" and e.id in PURITY_OPTIONS
                    or book == "ultimate-combat" and e.id == BLACK_MARKET_CONNECTIONS
                    or book == "advanced-class-guide" and e.id == ALCHEMIST_DISCOVERY
                    or book == "ranged-tactics-toolbox" and e.id in RANGED_SINGLE_OPTIONS
                    or book == "plane-hoppers-handbook" and e.id in PLANE_HOPPER_EXPLOITS
                    or book == "blood-of-the-moon" and e.id in BLOOD_MOON_OPTIONS
                    or book == "ultimate-combat" and e.id in ULTIMATE_COMBAT_INQUISITIONS):
                raise
            print(f"error: {e.id}: {error}")
            return 1
        for r in compared_rows:
            if r.get("print"):
                r["print"] = proposal_print(book, r["print"])
                corrected = class_option_errata(corpus, e.id, r["print"])
                if corrected != r["print"]:
                    r["print_sha256"] = hashlib.sha256(corrected.encode()).hexdigest()
                props.setdefault(e.id, {"id": e.id, "feature": []})["feature"].append(
                    {"anchor": r["anchor"], "print": corrected})
            rows.append(r)
    twice: dict[tuple[str, str, str, str], set[str]] = {}
    ledger_props = read_props(proposals_file(corpus, book))
    entries_by_id = {entry.id: entry for entry in everything}
    compared = {r["entry"] for r in rows}
    selected = {e.id for e in entries}
    # Preserve pending reviews outside a scoped comparison.
    kept = [r for r in ledger_before if r["entry"] not in compared and
            (r["entry"] in preserved or r["status"] == LEDGER or ((args.entries or (families and r["entry"] in entries_by_id)) and r["entry"] not in selected))]
    kept_keys = {(eid, f["anchor"]) for eid, features in ledger_props.items() for f in features if f["print"]}
    for r in kept:
        if counts_for_duplicate_check(r) and (r["entry"], r["anchor"]) in kept_keys:
            twice.setdefault(printed_claim_key(r), set()).add(r["entry"])
    for r in rows:                                  # one printed paragraph claimed by two entries holds both: an owner decides whose it is
        if r.get("print") and counts_for_duplicate_check(r):
            twice.setdefault(printed_claim_key(r), set()).add(r["entry"])
    for r in rows:
        if r.get("print") and counts_for_duplicate_check(r) and len(twice[printed_claim_key(r)]) > 1:
            if ruling69_shared_class_talent(book, twice[printed_claim_key(r)]):
                continue
            r["note"] = (r["note"] + "; " if r["note"] else "") + "the print head matches more than one entry: " + ", ".join(sorted(twice[printed_claim_key(r)]))[:120]
            r["status"] = "hold" if r["status"] in SETTLED else r["status"]
    bounded_families_only = (book == "ultimate-magic" and families and families <= ULTIMATE_MAGIC_OPTION_FAMILIES.keys()
                             or (book == "ultimate-combat" or book in INTRIGUE_INQUISITIONS) and families == {"inquisition"}
                             or book == "blood-of-shadows" and families and families <= {"blessing", "blrgbloodline", "discipline"})
    props.update(retained_proposals(corpus, book, [row for row in kept if row["entry"] not in preserved],
                                    ledger_props, bk, entries_by_id,
                                    refresh_written=not (args.entries or bounded_families_only)))
    props.update({eid: {"id": eid, "feature": ledger_props[eid]} for eid in preserved if eid in ledger_props})
    if book == "inner-sea-world-guide":
        for row in (rows if args.entries else kept + rows):
            if row["entry"].startswith("ref/hkdiscipline/") and not row["note"] and row["status"] in (*SETTLED, LEDGER):
                row["note"] = f"The Inner Sea World Guide p. {row['page'].split('-')[0]} gives the order in the discipline heading."
    write_tsv(tsv_file(corpus, book), sorted(kept + rows, key=lambda r: r["entry"]))
    write_props(proposals_file(corpus, book), dict(sorted(props.items())))
    print(report(rows, cen))
    print(f"ledger: {len({r['entry'] for r in kept})} previously recorded entries retained")
    return 0


def report(rows: list[dict], cen: dict) -> str:
    verdicts = Counter(r["verdict"] for r in rows)
    per_entry: dict[str, list[dict]] = {}
    for r in rows:
        per_entry.setdefault(r["entry"], []).append(r)
    held = sum(1 for rs in per_entry.values() if any(r["status"] == "hold" for r in rs))
    reach = sum(1 for r in rows if "resolution of #537" in r.get("note", ""))
    lines = [f"resolutions of #537 that reach these powers: {reach}",
             f"entries: {cen['single']} single-power, {cen['multi']} multi-power, {cen['none']} without import rows (out of the rewrite)",
             f"powers: {len(rows)}; verdicts: " + ", ".join(f"{k} {v}" for k, v in sorted(verdicts.items())),
             f"entries with a hold: {held} of {len(per_entry)}"]
    if cen["none"]:
        lines.append("without import rows by family: " + ", ".join(f"{k} {v}" for k, v in sorted(cen["none_by_family"].items(), key=lambda kv: -kv[1])))
    return "\n".join(lines)


def counts_for_duplicate_check(row: dict) -> bool:
    """An unanchored multi-power window is held and cannot claim a head from its whole citation range. With --variants (ruling 66) a section, a variant
    section and a power that a variant section holds are no claim: two domains print one subdomain, and the deity line of two domains can be equal."""
    if VARIANTS_ON and (row.get("shape") in {"section", "variant"} or (row.get("shape") == "multi" and str(row.get("note", "")).startswith("printed in "))):
        return False
    if row.get("shape") == "section" and row.get("anchor") == "deities":
        if (row.get("book") == "ultimate-combat" and row.get("entry") in ULTIMATE_COMBAT_INQUISITIONS
                or row.get("book") in INTRIGUE_INQUISITIONS and row.get("entry", "").startswith("ref/inquisition/")):
            return False  # these deity lists have been checked within their own printed title boundaries
    ultimate_intrigue_unanchored = (row.get("book") == "ultimate-intrigue" and row.get("shape") in {"multi", "section", "variant"}
                                    and row.get("status") == "hold" and "window is not anchored" in row.get("note", ""))
    chronicle_unanchored = (row.get("book") == "chronicle-of-legends" and row.get("shape") == "section"
                            and row.get("status") == "hold" and row.get("entry") in {
                                "ref/vigtalent/morphic-weaponry", "ref/vigtalent/volatile-arrows"
                            } and "window is not anchored" in row.get("note", ""))
    return not (ultimate_intrigue_unanchored or chronicle_unanchored)


def write_atomic(path: Path, text: str) -> None:
    """A temp file, then a rename: a crash leaves the old file, never half of a new one."""
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def write_tsv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["\t".join(HEADER)]
    for r in rows:
        lines.append("\t".join(str(r.get(k, "")).replace("\t", " ").replace("\n", " ") for k in HEADER))
    write_atomic(path, "\n".join(lines) + "\n")                  # a crash leaves the old ledger, not half of one


def read_tsv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").split("\n")
    assert lines[0].split("\t") == HEADER, f"{path}: header is not {HEADER}"
    return [dict(zip(HEADER, ln.split("\t"))) for ln in lines[1:] if ln]


def write_props(path: Path, props: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    out = ["# The printed text of the powers of the class options of the book, written ones included (the check reads an entry against it). Generated: never edit by hand.", ""]
    for e in props.values():
        for f in e["feature"]:
            out += ["[[entry]]", f"id = {fp.toml_str(e['id'])}", f"anchor = {fp.toml_str(f['anchor'])}", f"print = {fp.toml_str(f['print'])}", ""]
    write_atomic(path, "\n".join(out))


def read_props(path: Path) -> dict[str, list[dict]]:
    by_entry = {}
    if path.exists():
        for row in tomllib.loads(path.read_text(encoding="utf-8")).get("entry", []):
            by_entry.setdefault(row["id"], []).append({"anchor": row["anchor"], "print": row["print"]})
    return by_entry


def unique_proposals(eid, rows, features):
    for source, records in (("ledger", rows), ("proposal", features)):
        for anchor, count in Counter(r["anchor"] for r in records).items():
            if count > 1:
                raise ValueError(f"{eid}: duplicate {source} anchor {anchor}")
    return {(eid, f["anchor"]): f["print"] for f in features}


def retained_proposals(corpus, book, kept, proposals, bk, entries_by_id, *, refresh_written=True):
    by_entry = {}
    for row in kept:
        by_entry.setdefault(row["entry"], []).append(row)
    retained = {}
    for eid, rows in by_entry.items():
        features = proposals.get(eid, [])
        written = {r["anchor"]: r for r in rows if r["status"] == LEDGER}
        if written:
            unique_proposals(eid, rows, features)
            kept_anchors = {r["anchor"] for r in rows}
            features = [
                {"anchor": f["anchor"], "print": refresh_written_proposal(
                    corpus, book, written[f["anchor"]], f["print"], bk, entries_by_id)}
                if refresh_written and f["anchor"] in written else f for f in features if f["anchor"] in kept_anchors
            ]
        if features:
            retained[eid] = {"id": eid, "feature": features}
    return retained


def apply_errata_text(text: str, fixes: list[tuple[str, str]]) -> str:
    """Apply only exact, reviewed print corrections; leave unmatched near misses unchanged."""
    for printed, corrected in fixes:
        pattern = re.escape(printed) + (r"\b" if printed[-1:].isalnum() else "")
        text, count = re.subn(pattern, lambda _: corrected, text)
        if count > 1:
            raise ValueError(f"errata text occurs {count} times")
    return text


def class_option_errata(corpus: Path, entry_id: str, text: str) -> str:
    path = corpus / "scripts" / "errata.tsv"
    if not path.exists():
        return text
    with path.open(encoding="utf-8", newline="") as f:
        fixes = [(r["printed_value"], r["kept_value"]) for r in csv.DictReader(f, delimiter="\t")
                 if r["entry"] == entry_id and r["decision"] in ("misprint-fix", "keep") and r["printed_value"] and r["kept_value"]]       # a kept Paizo errata is written as the errata has it
    return apply_errata_text(text, fixes)


# ---- writing -------------------------------------------------------------------------------------

def convert_body(e, texts: dict[str, str], levels: dict[str, int | None], anchors: dict[str, str],
                 shape: str | None = None) -> tuple[str, list[tuple[str, int | None]]]:
    """The converted body and the `features` of a multi-power entry. `texts` maps the span hash of each power to its printed
    text, `levels` to its level, `anchors` to its anchor. The path goes by the shape of the entry: one power is the single-power form
    (no head, no features) whatever else the body holds; several powers get a head each, at the level of the section they stand in,
    and a power before the first section takes the level of that section (it must not nest the section inside it)."""
    lines = e.body.split("\n")
    blocks = rw.parse_blocks(lines)
    cands = rw.candidates(blocks, True)
    shape = shape or ("single" if len(cands) == 1 else "multi")
    if shape == "single":
        c = cands[0]
        text = texts[rw.span_sha(blocks[c.start:c.end])]
        printed_key = prose_key(text)
        data = getattr(e, "data", {}) or {}
        dropped_rows = PRINTED_OUTSIDE_ROWS.get(((data.get("sources") or [{}])[0].get("publication", ""), getattr(e, "id", "")), set())
        dropped_name = e.title if dropped_rows else ""
        if getattr(e, "id", "") == "ref/ragepower/hissing-rage":
            dropped_name = "Hissing Rage Poison"
        keep_before = [b.text for b in blocks[:c.start] if not (b.text.startswith("|") and b.text in text)
                       and not ((b.kind == "row" and b.label in dropped_rows) or (b.kind == "name" and b.label == dropped_name))
                       and not duplicate_print_block(b.text, printed_key)]
        after = blocks[c.end:]
        # The bounded Linnorm proposals already include the printed curse save and effect.
        curse_name = ACG_LINNORM_CURSE_NAMES.get(getattr(e, "id", ""))
        if curse_name and prose_key(curse_name) in printed_key:
            duplicate = [("name", curse_name), ("row", "Type"), ("row", "Save"), ("row", "Effect")]
            if [(block.kind, block.label) for block in after[:len(duplicate)]] == duplicate:
                after = after[len(duplicate):]
        keep_after = [b.text for b in after if not (b.text.startswith("|") and b.text in text)
                      and not ((b.kind == "row" and b.label in dropped_rows) or (b.kind == "name" and b.label == dropped_name))
                      and not duplicate_print_block(b.text, printed_key)]
        return "\n" + "\n\n".join(keep_before + [text] + keep_after).strip("\n") + "\n", []
    out, features, i = [], [], 0
    by_start = {c.start: c for c in cands}
    promo = promoted(blocks, cands)
    levels_of_sections = [len(b.text) - len(b.text.lstrip("#")) for b in blocks if b.kind == "boundary" and b.text.startswith("#")]
    first_section = levels_of_sections[0] if levels_of_sections else 0
    heading = 0                                          # the level of the section that the block stands in (0: before the first)
    while i < len(blocks):
        b = blocks[i]
        if i in promo:
            i += 1                                       # the heading becomes the head of the power below it
            continue
        if b.kind == "boundary" and b.text.startswith("#"):
            heading = len(b.text) - len(b.text.lstrip("#"))
        c = by_start.get(i)
        if c:
            sha = rw.span_sha(blocks[c.start:c.end])
            name = re.sub(r"[:]$", "", c.name)
            anchor = anchors[sha]
            if i - 1 in promo:
                level_h = promo[i - 1][0]
            elif heading:
                level_h = heading + 1
            else:
                level_h = first_section if first_section else 2
            out.append("#" * level_h + f" {name} {{#{anchor}}}")
            out.append(texts[sha])
            features.append((anchor, levels.get(sha)))
            i = c.end
            continue
        out.append(b.text)
        i += 1
    return "\n" + "\n\n".join(out).strip("\n") + "\n", features


def features_front(front: str, features: list[tuple[str, int | None]]) -> str:
    items = "".join("  { anchor = \"%s\"%s },\n" % (a, f", level = {l}" if l else "") for a, l in features)
    out, n = re.subn(r"(^group = \"[^\"]*\")(\n|\Z)", lambda m: m.group(1) + "\nfeatures = [\n" + items + "]\n", front, count=1, flags=re.M)
    assert n == 1, "an entry with features has a group row to put them after"
    return out


def with_page(text: str, page: str) -> str:
    """Set the page on the first source row, adding the field when absent."""
    lines = text.splitlines(keepends=True)
    start = next((i for i, line in enumerate(lines) if line.strip() == "[[sources]]"), None)
    if start is None:
        return text
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("[[sources]]") or lines[i].startswith("[fields]")), len(lines))
    for i in range(start + 1, end):
        if re.match(r"page\s*=", lines[i]):
            lines[i] = f'page = "{page}"\n'
            return "".join(lines)
    publication = next((i for i in range(start + 1, end) if lines[i].startswith("publication = ")), start)
    lines.insert(publication + 1, f'page = "{page}"\n')
    return "".join(lines)


def first_page(page: str) -> int | None:
    """The start folio of a single page or intro-to-head range."""
    match = re.match(r"\d+", page)
    return int(match.group()) if match else None


def last_page(page: str) -> int | None:
    """The last folio in a single page or intro-to-head range."""
    match = re.search(r"(?:^|-)\s*(\d+)\s*$", page)
    return int(match.group(1)) if match else None


def clean_acg_print(entry_id: str, text: str) -> str:
    """Clean ACG extraction artifacts and apply reviewed option-link corrections."""
    if entry_id == "ref/exploit/arcane-weapon":
        text = re.sub(r"_spell_\s*Table 1[–-]1:.*?Magical supremacy\s*_storing_", "_spell storing_", text, flags=re.S)
    if entry_id in {"ref/exploit/see-magic", "ref/exploit/spell-tinkerer"}:
        text = re.sub(r"\s*\n\s*", " ", text).strip()
    if entry_id in {"ref/exploit/greater-spell-resistance", "ref/exploit/resistance-drain"}:
        text = text.replace("[spell resistance](ref/spell/spell-resistance) exploit",
                            "[spell resistance](ref/exploit/spell-resistance) exploit", 1)
    if (not any(line.lstrip().startswith("|") for line in text.splitlines())
            and len(re.findall(r"[ \t]{2,}", text)) >= 4):
        text = clean_full_printed_head(text)
    return text


def core_rulebook_table_heads(blocks: list) -> list:
    """Separate the CRB bard table from Suggestion and terminate Feat at Master Strike."""
    want = {fp.namekey(name) for name in EXTRA_NAMES}
    out = []
    for block in blocks:
        if block.kind != "para":
            out.append(block)
            continue
        split_at = None
        for i, (text, bold, italic) in enumerate(block.runs):
            head = text.strip().rstrip(":").strip()
            if (bold or italic) and fp.namekey(head) == fp.namekey("Master Strike (Ex)"):
                split_at = i
                break
            if ("spells known" in block.plain().casefold() and (bold or italic)
                    and fp.namekey(head) in want and ability_tag_of(head)):
                split_at = i
                break
        if split_at is None:
            out.append(block)
            continue
        head = block.runs[split_at][0].strip().rstrip(":").strip()
        if fp.namekey(head) == fp.namekey("Master Strike (Ex)"):
            if split_at:
                out.append(fp.Para("para", list(block.runs[:split_at]), block.page, block.col, block.size))
            out.append(fp.Para("para", list(block.runs[split_at:]), block.page, block.col, block.size))
        else:
            if out and out[-1].kind == "title" and re.match(r"Table 3[–-]4:\s*Bard Spells Known", out[-1].plain(), re.I):
                out.pop()
            # Everything before the embedded option head is the table title and its cells, not option prose.
            out.append(fp.Para("para", list(block.runs[split_at:]), block.page, block.col, block.size))
    return out


CELL_TOKEN = re.compile(r"^(?:[+\-\u2013\u2014]?\d+(?:/[+\-\u2013\u2014]?\d+)*(?:st|nd|rd|th)?|[\u2014\u2013-])$")
TABLE_HEADER_WORDS = {"level", "base", "attack", "bonus", "fort", "ref", "will", "save", "special", "spells", "per", "day", "known"}
TABLE_SPECIALS = ("Bonus feat", "Arcane apotheosis", "Bloodline feat", "Bonus Feat")


def cut_runs(runs: list, offset: int) -> list:
    """The runs of a paragraph from the character `offset` of its plain text on."""
    out, at = [], 0
    for text, bold, italic in runs:
        end = at + len(text)
        if end > offset:
            out.append((text[max(0, offset - at):], bold, italic))
        at = end
    return out


def table_tail(text: str) -> int | None:
    """Where the prose begins in the text of a table paragraph, or None when the paragraph is the table alone. The CRB text layer glues the
    sentence that a table interrupts (Table 3-16 sits inside the abjurer's Resistance) to the end of the table: after the 20th-level row of a
    class table, or after the run of cells that opens the paragraph (the last "Spells per Day" row)."""
    last = None
    for m in re.finditer(r"\b20th\b(?:\s+(?:[+\-\u2013\u2014]?\d+(?:/[+\-\u2013\u2014]?\d+)*|[\u2014\u2013-]))+", text):
        last = m
    if last is not None:
        end = last.end()
        m = re.match(r"\s+(?:%s)\b" % "|".join(re.escape(x) for x in TABLE_SPECIALS), text[end:])
        return end + (m.end() if m else 0)
    tokens = list(re.finditer(r"\S+", text))
    n = 0
    while n < len(tokens) and (CELL_TOKEN.match(tokens[n].group()) or tokens[n].group().casefold() in TABLE_HEADER_WORDS):
        n += 1
    return tokens[n - 1].end() if n >= 6 and n < len(tokens) else None


TABLE_ENDS = {"advanced-players-guide": {"Table 2\u201311": "Weather Seasons, Storms"},
              "core-rulebook": {"Table 3\u20136": "", "Domains Favored Weapon": "greataxe"}}
# The start of a printed table that no cell test reads (a title, or the head of a sidebar table) and the last words of its last row, where the text
# layer glues the sentence that the table interrupts ("" when the table is one paragraph and the sentence goes on after it).


def text_after_cells(text: str) -> str | None:
    """The prose that follows a leading run of cells (6 or more) in a table paragraph, or None when the paragraph does not open with such a run."""
    end = table_tail(text)
    return None if end is None else text[end:]


def core_rulebook_class_tables(blocks: list, book: str = "core-rulebook") -> list:
    """The CRB class tables (3-15 Sorcerer, 3-16 Wizard, "Spells per Day") and the other tables that the text layer sets inside the prose of an
    option (`TABLE_ENDS`) are no text of the option: dropped, and a sentence that a table interrupted is joined again (a multi-power window only)."""
    out: list = []
    in_table = False
    skip_until: str | None = None
    ends = TABLE_ENDS.get(book, {})

    def join_tail(b, at: int):
        tail = cut_runs(b.runs, at)
        while tail and not tail[0][0].strip():
            tail.pop(0)                                          # the blank that ends the row
        if tail:
            tail[0] = (tail[0][0].lstrip(), tail[0][1], tail[0][2])
            b = fp.Para("para", tail, b.page, b.col, b.size)
            if out and out[-1].kind == "para" and not paragraph_complete(out[-1].plain()) and b.plain()[:1].islower():
                prev = out.pop()
                b = fp.Para("para", list(prev.runs) + [(" ", False, False)] + list(b.runs), prev.page, prev.col, prev.size)
            out.append(b)

    for b in blocks:
        plain0 = b.plain()
        if skip_until is not None:
            if skip_until == "":                                  # a one-paragraph table: this paragraph is the table
                skip_until = None
                if b.kind == "para":
                    continue
            else:
                at = plain0.find(skip_until)
                if at < 0:
                    continue
                join_tail(b, at + len(skip_until))
                skip_until = None
                continue
        hit = next((v for k, v in ends.items() if plain0.startswith(k)), None)
        if hit is not None:
            skip_until = hit
            continue
        if b.kind == "title" and re.match(r"^Table\s+\d+[\u2013-]\d+", b.plain()):
            in_table = True
            continue
        if b.kind != "para":
            in_table = False
            out.append(b)
            continue
        plain = b.plain()
        text = " ".join(plain.split())
        words = text.split()
        cellish = sum(1 for w in words if CELL_TOKEN.match(w) or w.strip(",").casefold() in TABLE_HEADER_WORDS)
        starts_table = bool(re.match(r"^(?:Spells per Day|Spells Known|Base\s+Attack)", text))
        if starts_table:
            in_table = True
        if in_table and words and (starts_table or cellish / len(words) >= 0.5 or CELL_TOKEN.match(words[0])):
            end = table_tail(plain)
            if end is not None and end < len(plain.rstrip()):
                join_tail(b, end)
                in_table = False
                continue
            continue                                              # the table alone
        in_table = False
        out.append(b)
    return out


def clean_core_rulebook_print(entry_id: str, text: str) -> str:
    """Remove only the two Bard tables that the CRB text layer interleaves with these power spans."""
    if entry_id == "ref/performance/countersong":
        text = re.sub(r"\s*Spells per Day\b.*?(?=\s*\(including\s+the\s+bard\s+himself\s*\))", " ", text, flags=re.S)
    if entry_id == "ref/performance/inspire-competence":
        text = re.sub(r"\s*Table 3[–-]4:\s*Bard Spells Known\b.*?(?=\s*_?Suggestion \(Sp\)_?)", " ", text, flags=re.S)
    if entry_id == "ref/talent/feat":
        text = re.sub(r"\s*Master Strike\s+_?\(Ex\)_?\s*:\s*.*$", "", text, flags=re.S)
    if entry_id == "ref/ragepower/animal-fury":
        text = text.replace("base attack bonus -5", "base attack bonus –5")
    if entry_id == "ref/performance/fascinate":
        text = text.replace("takes a -4 penalty", "takes a –4 penalty")
    return "\n\n".join(re.sub(r"\s+", " ", par).strip() for par in text.split("\n\n") if par.strip())      # one line per paragraph: a multi-power section keeps its run-in paragraphs


def clean_pathfinder_unchained_print(text: str) -> str:
    """Preserve print's en dash for negative numeric values, without changing fractional notation."""
    return re.sub(r"(?<!\S)-(?=\d)", "–", text)


CRB_PRINT_LINKS = {
    "ref/performance/soothing-performance": [("fatigued", "ref/misc/fatigued"), ("sickened", "ref/misc/sickened"), ("shaken", "ref/misc/shaken")],
    "ref/ragepower/internal-fortitude": [("sickened", "ref/misc/sickened"), ("nauseated", "ref/misc/nauseated")],
    "ref/ragepower/intimidating-glare": [("Intimidate", "ref/skill/intimidate")],
    "ref/performance/deadly-performance": [("perform", "ref/skill/perform-any")],
    "ref/ragepower/night-vision": [("racial trait", "ref/rule/low-light-vision")],
}


def core_rulebook_links(entry_id: str, text: str) -> str:
    links = CRB_PRINT_LINKS.get(entry_id, [])
    return fp.apply_links(text, links)[0] if links else text


def proposal_print(book: str, text: str) -> str:
    """Store Core Rulebook italics as Markdown instead of the print reader's internal markers."""
    return fp.render_marks(text) if book == "core-rulebook" else text


def refresh_written_proposal(corpus: Path, book: str, row: dict, original: str, bk=None, entries_by_id=None) -> str:
    """Refresh a retained written proposal from print while preserving its group and marked-head intros."""
    entry_id = row["entry"]
    printed = clean_acg_print(entry_id, drop_unkeyed_link_marks(entry_id, original))
    split_tag = ""
    if book == "ultimate-wilderness":
        printed, split_tag = strip_ultimate_wilderness_head_fragment(entry_id, printed)
        if split_tag:
            row["ability_tag"] = split_tag
    if book == "core-rulebook":
        printed = clean_core_rulebook_print(entry_id, printed)
        printed = core_rulebook_links(entry_id, printed)
    if book == "pathfinder-unchained":
        printed = pathfinder_unchained_links(entry_id, clean_pathfinder_unchained_print(printed))
    printed = class_option_errata(corpus, entry_id, printed)
    if (book == "advanced-players-guide" and entry_id == APG_DISTRACTING_ATTACK
            or book == "champions-of-balance" and entry_id in BALANCE_MARKED_BOMBS):
        return printed  # Retain the reviewed keyed paragraph.
    if book == "advanced-players-guide" and entry_id == APG_ACID_BOMB and bk is not None:
        # Keep p. 29 as the option folio while refreshing the keyed rule from p. 28.
        return prepend_intro(printed, read_apg_bomb_mark(bk))
    if has_printed_group_line(book, entry_id) and bk is not None and entries_by_id is not None:
        entry = entries_by_id.get(entry_id)
        page_match = re.match(r"\d+", row["page"])
        group = group_map(bk).of(entry.title, int(page_match.group())) if entry and page_match else None
        if group:
            if not printed.startswith(group[0]):
                printed = group[0] + "\n\n" + printed
            head_page = int(page_match.group())
            if group[1] < head_page:
                row["page"] = f"{group[1]}-{head_page}"
    claims_marked_intro = "opens with print's sentence about the mark" in row["note"] or bool(split_tag)
    intro = marked_head_intro(book, entry_id) if entry_id in MARKED_HEAD_ENTRIES or claims_marked_intro else ""
    if intro:
        printed = prepend_intro(printed, intro)
        intro_page = marked_head_page(book, entry_id)
        head_page = int(re.match(r"\d+", row["page"]).group()) if re.match(r"\d+", row["page"]) else 0
        if intro_page and head_page and intro_page < head_page:
            row["page"] = f"{intro_page}-{head_page}"
        if "opens with print's sentence about the mark" not in row["note"]:
            row["note"] = (row["note"] + "; " if row["note"] else "") + "opens with print's sentence about the mark (the section intro)"
    elif book != "monster-hunters-handbook":
        printed = drop_marked_intro(printed)
    if book == "adventurers-guide" and entry_id == "ref/talent/silencing-strike":
        page = int(row["page"])
        blocks = fp.read_blocks(bk, page + fp.PAGE_OFFSET[0], page + fp.PAGE_OFFSET[0], set())
        printed = prepend_intro(printed, adventurers_guide_intro(entry_id, page, blocks))
    row["print_sha256"] = hashlib.sha256(printed.encode()).hexdigest()
    return proposal_print(book, printed)


def run_headings(args) -> int:
    """Ruling 61 for the entries that are converted already: each evolution entry opens with the printed sentence of its group heading
    (it is idempotent: an entry that has the sentence is left). An entry whose heading is on another page than the cited one is reported."""
    corpus = Path(args.corpus).resolve()
    book = args.book
    title = fp.publication_title(corpus, book)
    fp.configure_book(book)
    pdf = class_option_pdf(Path(args.books), title)
    if not pdf:
        raise SystemExit(f"no copy of {title!r} under {args.books}")
    bk = fp.load_book(fp.book_xml(pdf, Path(args.cache)))
    done = skipped = 0
    for e in load_class_options(corpus, book):
        if (e.id.split("/")[1] not in HEADING_FAMILIES and e.id not in GROUP_LINE_ENTRIES) or shape_of(e.body)[0] != "none" or not e.page.isdigit():
            continue
        page = int(e.page)
        gh = group_map(bk).of(e.title, page)
        if gh is None or gh[1] > page:
            print(f"  {e.id}: " + ("no group heading found above the head" if gh is None else f"the group heading is on p. {gh[1]}, after the cited p. {page}"))
            skipped += 1
            continue
        if gh[0] in e.body:
            if gh[1] < page and e.page != f"{gh[1]}-{page}":
                write_atomic(e.path, "+++\n" + with_page(e.front, f"{gh[1]}-{page}").strip("\n") + "\n+++\n" + e.body)
                done += 1
            continue
        body = "\n" + gh[0] + "\n\n" + e.body.lstrip("\n")
        text = e.path.read_text(encoding="utf-8").replace(e.body, body, 1)
        if gh[1] < page:
            text = with_page(text, f"{gh[1]}-{page}")           # the sentence is on the page before: the entry cites both (ruling 61)
        write_atomic(e.path, text)
        done += 1
    print(f"group headings: {done} entries changed, {skipped} not changed")
    return 0


def old_heading_levels(body: str) -> dict[str, int]:
    """The headings of an import body that have no explicit key: derived slug -> level. Their keys must stay."""
    out = {}
    for ln in body.split("\n"):
        m = re.match(r"^(#{1,6})\s+(.*?)\s*$", ln)
        if m and "{#" not in m.group(2):
            out[fp.slugify(fp.ABILITY_TAG.sub("", m.group(2)))] = len(m.group(1))
    return out


SECTION_ALIASES = {
    "deity": "deities",                                         # print's "Deity: Erastil." for a domain with one god is the import's `### Deities`
    "intermediate-spirit-power": "lesser-spirit-power",         # Psomeira: print has an intermediate power where the import has a lesser one (owner, 2026-12-22)
}


def convert_multi(eid: str, rows: list[dict], props: dict, old_keys: frozenset | set = frozenset(), old_levels: dict | None = None,
                  entry_book: str = "") -> tuple[str, list[tuple[str, int | None]]]:
    """The body of a multi-power entry from its rows, in print order (rulings 64 and 65):
    - the opening text as paragraphs;
    - a **power** of the entry's own book as a `##` head with its explicit key; `features` lists these, with the level that print gives;
    - any other **section** that print sets as a paragraph that opens with the bold printed label ("**Edicts:** The cavalier must ..."), with
      no head, no key and no `features` entry; a section that was a heading in the import (`### Bloodline Powers`) stays that heading at its
      level, so its key does not move (rule 3 of AGENTS.md);
    - a **variant** that another book prints under its own title is its own unlisted `##` section, whose paragraphs are print's, each power
      of the variant a run-in paragraph; the import powers that it holds are not written twice.
    A power or heading that had a key before keeps it (`sec-<slug>`, written out)."""
    old_levels = old_levels or {}
    has_variant = any(r["shape"] == "variant" for r in rows)
    parts: list[str] = []
    features: list[tuple[str, int | None]] = []
    for r in rows:
        if r["shape"] == "multi" and (eid, r["anchor"]) not in props:
            continue                                            # an import power that print has no head for (inside a variant section, ruling 66, or a sentence of print's Granted Powers): the text is print's
        text = props[(eid, r["anchor"])]
        if r["shape"] == "section" and r["anchor"] == "opening":
            parts.append(text)
            continue
        head = re.sub(r"(?<!\\)([*_])", r"\\\1", r["feature"])
        if r["shape"] == "multi" and has_variant and entry_book and r["book"] != entry_book:
            continue                                            # held by the variant section
        if r["shape"] == "section":
            slug = fp.slugify(fp.ABILITY_TAG.sub("", r["feature"]))
            level = old_levels.get(slug)
            alias = SECTION_ALIASES.get(slug) if not level and SECTION_ALIASES.get(slug) in old_levels else None
            if alias:
                level = old_levels[alias]
                head += f" {{#sec-{alias}}}"             # print's label ("Deity") is not the import's heading ("Deities"): the key stays
            if level:
                parts += ["#" * level + " " + head] + ([text] if text else [])      # a spirit's tier heading has no text of its own
            elif entry_book == "ultimate-magic" and eid.startswith("ref/druiddomain/") and r["anchor"] == "domain-spells":
                parts += [f"**{head}:**", text]
            else:
                first, *rest = text.split("\n\n")
                parts += [f"**{head}:** {first}"] + rest
            continue
        key = "sec-" + r["anchor"] if ("sec-" + r["anchor"]) in old_keys and r["anchor"] not in old_keys else r["anchor"]
        depth = "###" if entry_book == "ultimate-magic" and eid.startswith("ref/druiddomain/") else "##"
        if eid.startswith(("ref/spirit/", "ref/shamanspirit/")):
            depth = "####"                                      # the power stands under a `###` heading (`Lesser Spirit Power`, `Hexes`), whose key must not move
        parts += [f"{depth} {head} {{#{key}}}", text]
        if r["shape"] == "multi":
            features.append((key, int(r["level"]) if r["level"] else None))
    return "\n" + "\n\n".join(parts).strip("\n") + "\n", features


def heading_keys(body: str) -> set[str]:
    """The URL keys of the headings of a body: an explicit `{#key}`, else the derived key of the heading text."""
    keys = set()
    for ln in body.split("\n"):
        m = re.match(r"^#{1,6}\s+(.*?)(?:\s*\{#([^}]+)\})?\s*$", ln)
        if m:
            keys.add(m.group(2) or "sec-" + fp.slugify(m.group(1)))              # a heading without a key has the derived key `sec-<slug>`
    return keys


def run_neighbours(args) -> int:
    """A report before a book batch: for each multi-power entry of the book, the printed titles and bold heads that its window holds and that are
    not its own (its powers and sections are), and whether the window found an end. A lead reads it to check the printed neighbours."""
    corpus = Path(args.corpus).resolve()
    book = args.book
    title = fp.publication_title(corpus, book)
    fp.configure_book(book)
    pdf = class_option_pdf(Path(args.books), title)
    if not pdf:
        raise SystemExit(f"no copy of {title!r} under {args.books}")
    bk = fp.load_book(fp.book_xml(pdf, Path(args.cache)))
    everything = load_class_options(corpus)
    STOP_TITLES.clear()
    STOP_TITLES.update(fp.squash(re.sub(r"\s*\((?:[A-Z]{2,4}|HotW)\)\s*$", "", x.title)) for x in everything)
    install_split([x.title for x in everything], book)
    families = set(args.families.split(",")) if args.families else None
    bad = 0
    for e in load_class_options(corpus, book, families):
        shape, _ = shape_of(e.body)
        if shape != "multi" or not e.page.isdigit():
            continue
        page = int(e.page)
        blocks = fp.read_blocks(bk, max(1, page + fp.PAGE_OFFSET[0] - 1), min(page + 3 + fp.PAGE_OFFSET[0], max(bk.pages)))
        _, feats = fp.parse_import(headings_as_names(e.body), set())
        own = {fp.squash(fp.ABILITY_TAG.sub("", f.name)) for f in feats} | PRINT_ONLY_OK
        if bounded_named_option(book, e.id):
            try:
                head, *window = bounded_option_section(bk, e.id, book)
            except ValueError as error:
                print(f"{e.id}: {error}")
                return 1
            page = head.page
            anch = window, True
        else:
            anch = anchor_section(blocks, e.title, own, group_kind(e))
        if anch is None:
            print(f"{e.id} (p. {page}): the printed title is not on the pages")
            bad += 1
            continue
        win, ended = anch
        others = []
        for b in win:
            if b.kind == "title":
                label = b.plain().strip()
            else:
                label = (fp.head_of_para(b) or "") if b.kind == "para" else ""
            if label and fp.squash(fp.ABILITY_TAG.sub("", label)) not in own:
                others.append(("title " if b.kind == "title" else "head ") + re.sub(r"\s+", " ", label))
        bad += 0 if ended else 1
        print(f"{e.id} (p. {page}): {len(win)} blocks, end {'found' if ended else 'NOT FOUND'}; not its own: " + ("; ".join(others) if others else "none"))
    print(f"neighbours: {bad} entries without a title or an end")
    return 0


def existing_unchained_evolution_intro(entry_id: str, body: str) -> str:
    """Retain the ruling 61 cost sentence when refreshing a written evolution from its option prose."""
    if entry_id.split("/")[1] != "unchevolution":
        return ""
    match = re.match(r"^([1-4]-Point Evolutions: The following evolutions cost [1-4] points? from the eidolon's evolution pool\.)\n\n", body.lstrip("\n"))
    return match.group(1) if match else ""


def run_write(args) -> int:
    """Writes the entries whose rows are all settled, marks their rows `written` (the ledger), and runs the corpus formatter when
    `--checker` is given. An entry that is written has no import row, so a second run changes nothing."""
    corpus = Path(args.corpus).resolve()
    book = args.book
    families = set(args.families.split(",")) if args.families else None
    rows = read_tsv(tsv_file(corpus, book))
    proposals = read_props(proposals_file(corpus, book))
    by_entry: dict[str, list[dict]] = {}
    for r in rows:
        by_entry.setdefault(r["entry"], []).append(r)
    entries = select_entries(load_class_options(corpus, book, families), args.entries)
    props = {}
    for e in entries:
        mine = by_entry.get(e.id, [])
        if mine and (all(r["status"] == LEDGER for r in mine) or all(r["status"] in SETTLED for r in mine)):
            try:
                props.update(unique_proposals(e.id, mine, proposals.get(e.id, [])))
            except ValueError as error:
                print(f"error: {error}")
                return 1
    converted = 0
    for e in entries:
        mine = by_entry.get(e.id)
        shape = shape_of(e.body)[0]
        if shape == "none" and mine and all(r["status"] == LEDGER for r in mine):
            proposal = props.get((e.id, mine[0]["anchor"]), "")
            if book == "pathfinder-unchained" and mine[0]["shape"] == "single":
                # This book's print cleanup may refine a retained written span; use the refreshed proposal on rerun.
                group_intro = existing_unchained_evolution_intro(e.id, e.body)
                body = drop_unkeyed_link_marks(e.id, proposal)
                claims_marked_intro = any("opens with print's sentence about the mark" in r.get("note", "") for r in mine)
                if claims_marked_intro:
                    intro = proposal.split("\n\n", 1)[0]
                    assert re.match(r"^(?:Discoveries|Talents|Tricks|Investigator talents).*marked with .*asterisk", intro), (
                        f"{e.id}: ledger claims a marked-head intro but proposal lacks it"
                    )
                    body = prepend_intro(body, intro)
                if group_intro:
                    body = group_intro + "\n\n" + body.lstrip("\n")
                body = class_option_errata(corpus, e.id, body)
            else:
                intro = proposal.split("\n\n", 1)[0]
                has_intro = bool(re.match(r"^(?:Discoveries|Talents|Tricks|Investigator talents).*marked with .*asterisk", intro)) or any(
                    "opens with print's sentence about the mark" in r.get("note", "") for r in mine
                )
                apg_distracting_intro = (book == "advanced-players-guide" and e.id == APG_DISTRACTING_ATTACK
                                        and intro.startswith("Note that rogue talents marked with a double asterisk"))
                has_intro = has_intro or apg_distracting_intro
                has_group_intro = has_printed_group_line(book, e.id) and (
                    major_amplifications_group_line(intro)
                    or (book == "occult-realms" and intro.startswith(("Mesmerist Tricks: ", "Masterful Tricks: ")))
                )
                if book == "monster-hunters-handbook" and "marked with an asterisk" in intro:
                    body = e.body if norm(e.body).startswith(norm(intro)) else prepend_intro(e.body, intro)
                elif (book in {"champions-of-purity", "blood-of-the-moon"}
                      or (book == "advanced-players-guide" and e.id == APG_ACID_BOMB)
                      or apg_distracting_intro
                      or (book == "champions-of-balance" and e.id in BALANCE_MARKED_BOMBS)
                      ) and has_intro and keyed_intro_present(e.body, intro):
                    body = e.body
                elif has_intro or has_group_intro:
                    assert proposal.startswith(intro), f"{e.id}: proposal lacks the printed intro for its marked head or group line"
                    if book == "ultimate-wilderness" and any("opens with print's sentence about the mark" in r.get("note", "") for r in mine):
                        body = proposal
                    else:
                        body = prepend_intro(e.body, intro)
                else:
                    body = drop_marked_intro(e.body)
                body = drop_unkeyed_link_marks(e.id, body)
                body = class_option_errata(corpus, e.id, body)
            front = e.front
            own = [r for r in mine if r["book"] == book]
            if own and own[0]["shape"] == "single":
                front = with_ability_type(front, own[0]["ability_tag"])
            page_numbers = re.findall(r"\d+", e.page)
            keeps_intro_range = (e.id.split("/")[1] == "unchevolution" and len(page_numbers) > 1
                                 and own and own[0]["page"] == page_numbers[-1])
            if own and own[0]["page"] and own[0]["page"] != e.page and not keeps_intro_range:
                front = with_page(front, own[0]["page"])
            if body != e.body or front != e.front:
                write_atomic(e.path, "+++\n" + front.strip("\n") + "\n+++\n" + body)
                converted += 1
            continue
        if shape == "none" or not mine or any(r["status"] not in SETTLED for r in mine):
            continue
        blocks = rw.parse_blocks(e.body.split("\n"))
        texts, levels, anchors = {}, {}, {}
        for r in mine:
            if r["shape"] == "section":
                continue
            texts[r["span_sha256"]] = props.get((e.id, r["anchor"]), "")
            levels[r["span_sha256"]] = int(r["level"]) if r["level"] else None
            anchors[r["span_sha256"]] = r["anchor"]
        if shape == "multi" or e.id == ALCHEMIST_DISCOVERY or (book == "ultimate-combat" and e.id in ULTIMATE_COMBAT_INQUISITIONS):
            body, features = convert_multi(e.id, mine, props, heading_keys(e.body), old_heading_levels(e.body), book)
        elif e.id in PRINTED_CLASS_OPTION_TABLES and book == PRINTED_CLASS_OPTION_TABLES[e.id][0]:
            body, features = "\n" + texts[mine[0]["span_sha256"]] + "\n", []
        else:
            body, features = convert_body(e, texts, levels, anchors, shape)
        keep = heading_keys(e.body)
        new_keys = heading_keys(body)
        lost = keep - new_keys
        assert not lost, f"{e.id}: the keys {sorted(lost)} would move"                  # rule 3 of AGENTS.md: the keys of the headings stay
        front = features_front(e.front, features) if features else e.front
        if book == "ultimate-magic" and e.id == "ref/druiddomain/serpent":
            proposal = props.get((e.id, "venom-immunity"), "")
            assert proposal.rstrip().endswith("This replaces venom immunity.")
            assert ("venom-immunity", 6) in features
            trade = '{ replaces = "Venom immunity", feature = "venom-immunity" }'
            assert e.data["fields"].get("trades") == [SERPENT_VENOM_TRADE] and front.count(trade) == 1
            front = front.replace(trade, trade[:-2] + ', by = ["venom-immunity"] }')
        if WRITE_ABILITY_TYPE and shape == "single":
            tag = mine[0]["ability_tag"]
            if book != "ultimate-combat":
                tag = tag or ability_tag_of(mine[0]["feature"])
            front = with_ability_type(front, tag)
        own = [r for r in mine if r["book"] == book]
        if own and own[0]["page"] and own[0]["page"] != e.page:
            front = with_page(front, own[0]["page"])
        write_atomic(e.path, "+++\n" + front.strip("\n") + "\n+++\n" + body)
        for r in mine:
            r["status"] = LEDGER
        write_tsv(tsv_file(corpus, book), rows)               # per entry: a failure on a later entry leaves the ledger as true as the entries
        converted += 1
    print(f"converted {converted} entries")
    if converted and args.checker:
        import subprocess
        subprocess.run([args.checker, "fmt", str(corpus)], check=True)
    return 0


def run_ability_type(args) -> int:
    """Ruling 63 for the written single-power entries: `[fields] ability_type = "Su"` from the ledger's `ability_tag`. Off until the app
    reads the key (`WRITE_ABILITY_TYPE`): data CI fails on a key that the reader does not know."""
    if not WRITE_ABILITY_TYPE:
        print("ability_type is off: the app does not read the key yet (WRITE_ABILITY_TYPE)")
        return 0
    corpus = Path(args.corpus).resolve()
    rows = read_tsv(tsv_file(corpus, args.book))
    done = untagged = 0
    for e in load_class_options(corpus, args.book):
        mine = [r for r in rows if r["entry"] == e.id and r["status"] == LEDGER and r["shape"] == "single"]
        tag = mine[0]["ability_tag"] if mine else ""
        if mine and args.book != "ultimate-combat":
            tag = tag or ability_tag_of(mine[0]["feature"])
        if mine and not tag:
            untagged += 1
        if mine:
            new = with_ability_type(e.front, tag)
            current = e.path.read_text(encoding="utf-8")
            canonical = "+++\n" + new.strip("\n") + "\n+++\n" + e.body
            if new != e.front or (not tag and current != canonical):
                if current != canonical:
                    write_atomic(e.path, canonical)
                    done += 1
    print(f"ability_type: {done} entries changed, {untagged} written single-power entries have no printed tag (no key)")
    return 0


# ---- the check -----------------------------------------------------------------------------------

def norm(text: str) -> str:
    text = text.replace(r"\*", "*")
    return re.sub(r"\s+", " ", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)).strip()



def prose_key(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFKD", text).casefold())


def duplicate_print_block(block: str, printed_key: str) -> bool:
    key = prose_key(block)
    return len(key) >= 80 and key in printed_key


def written_tag_error(entry_id: str, expected: str, actual: str) -> str | None:
    return f"{entry_id}: ability_type {actual!r} differs from the printed tag {expected!r}" if actual != expected else None


RULING61_LINE_RE = re.compile(r"^[1-4]-Point Evolutions: The following evolutions cost [1-4] points? from the eidolon's evolution pool\.\s*")


def single_body_matches_proposal(entry_id: str, proposal: str, body: str) -> bool:
    """Whether a written single-power entry's plain text matches its complete print proposal (ignoring Markdown links, whitespace, and a retained ruling 61 group line on unchevolution)."""
    family = entry_id.split("/")[1] if "/" in entry_id else ""
    body_text = body.lstrip("\n")
    if family in HEADING_FAMILIES and not RULING61_LINE_RE.match(proposal.lstrip()):
        body_text = RULING61_LINE_RE.sub("", body_text, count=1)
    return norm(proposal) == norm(body_text)

# These reviewed second-source variants may be audited while their parent stays held.
PARTIAL_VARIANTS = {
    ("core-rulebook", "ref/sorcbloodline/draconic", "sec-linnorm-wildblooded-mutation"): ("ultimate-magic", "71"),
    ("core-rulebook", "ref/sorcbloodline/fey", "sec-sylvan-wildblooded-mutation"): ("ultimate-magic", "73"),
}
LEGACY_PARTIAL_VARIANT = ("core-rulebook", "ref/domain/law", "loyalty-subdomain")
VARIANT_HEADING = re.compile(r"^(#{1,6})[ \t]+([^\n]+)$", re.M)


def partial_variant_body(entry, book, rows, proposals, anchor):
    """Validate one explicitly supported written variant in a still-held parent."""
    source = PARTIAL_VARIANTS.get((book, entry.id, anchor))
    if source is None:
        raise ValueError(f"{entry.id}#{anchor}: no approved partial variant")
    selected = [row for row in rows if row["anchor"] in {anchor, anchor.removeprefix("sec-")}]
    if len(selected) != 1:
        raise ValueError(f"{entry.id}#{anchor}: expected one variant ledger row")
    row, = selected
    others = [item for item in rows if item is not row]
    if (row["anchor"] != anchor or row["shape"] != "variant" or row["status"] != LEDGER or row["span_sha256"]
            or (row["book"], row["page"]) != source or not others
            or any(item["status"] != "hold" for item in others)):
        raise ValueError(f"{entry.id}#{anchor}: expected a written second-source variant and a held parent")
    matching = [proposal["print"] for proposal in proposals if proposal["anchor"] == anchor]
    if any(proposal["anchor"] == anchor.removeprefix("sec-") for proposal in proposals):
        raise ValueError(f"{entry.id}#{anchor}: old variant proposal remains")
    if (len(matching) != 1 or not matching[0].strip()
            or hashlib.sha256(matching[0].encode()).hexdigest() != row["print_sha256"]):
        raise ValueError(f"{entry.id}#{anchor}: expected one proposal matching the ledger hash")
    headings = list(VARIANT_HEADING.finditer(entry.body))
    found = [heading for heading in headings if heading_keys(heading[0]) == {anchor}]
    if len(found) != 1:
        raise ValueError(f"{entry.id}#{anchor}: expected one heading with key {anchor}")
    heading, = found
    if len(heading[1]) != 3:
        raise ValueError(f"{entry.id}#{anchor}: expected the existing level-3 variant heading")
    end = next((other.start() for other in headings
                if other.start() > heading.start() and len(other[1]) <= len(heading[1])), len(entry.body))
    body = entry.body[heading.end():end].strip()
    labels = LABEL_ROW.findall(body)
    printed_labels = {"Associated Bloodline", "Bloodline Arcana", "Bloodline Powers"}
    if not body or shape_of(body)[0] != "none" or any(label not in printed_labels and not ability_tag_of(label) for label in labels):
        raise ValueError(f"{entry.id}#{anchor}: expected a nonempty variant without import rows")
    # The existing candidate hashes must still cover all import spans of the parent.
    live = Counter(item["span_sha256"] for item in others if item["shape"] not in ("section", "variant"))
    if live != Counter(sha for _, sha in powers_of(entry)):
        raise ValueError(f"{entry.id}#{anchor}: remaining ledger spans differ from the parent's imports")
    return matching[0], body


def run_check(args) -> int:
    corpus = Path(args.corpus).resolve()
    books = [args.book] if args.book else sorted(p.name[len("540-"):-len(".tsv")] for p in (corpus / "scripts" / DIR).glob("540-*.tsv")
                                                  if not p.name.endswith((".decisions.tsv",)))
    errors: list[str] = []
    for book in books:
        rows = read_tsv(tsv_file(corpus, book))
        proposals = read_props(proposals_file(corpus, book))
        entries = {e.id: e for e in load_class_options(corpus, book)}
        by_entry: dict[str, list[dict]] = {}
        for r in rows:
            by_entry.setdefault(r["entry"], []).append(r)
        written = {eid for eid, rs in by_entry.items() if all(r["status"] == LEDGER for r in rs)}
        cen = census([e for eid, e in entries.items() if eid not in written])
        pending = 0
        for eid, e in entries.items():
            shape, _ = shape_of(e.body)
            mine = by_entry.get(eid)
            if eid in written:
                try:
                    props = unique_proposals(eid, mine, proposals.get(eid, []))
                except ValueError as error:
                    errors.append(str(error))
                    continue
                # a section is a run-in paragraph with its printed label (ruling 64), a variant section holds run-in paragraphs of print's own:
                # those labels are print's; any other bold label is an import row
                allowed = {r["feature"] for r in mine if r["shape"] == "section"}
                for r in mine:
                    if r["shape"] == "variant":
                        allowed |= set(LABEL_ROW.findall(props.get((eid, r["anchor"]), "")))
                stray = [m for m in LABEL_ROW.findall(e.body) if m not in allowed]
                if shape != "none" or stray:
                    errors.append(f"{eid}: written, but the entry still holds an import row or label" + (f" ({stray[0]})" if stray else ""))
                for par in e.body.strip().split("\n\n"):
                    if not paragraph_complete(par) and not printed_stat_block_is_complete(book, eid, par):
                        errors.append(f"{eid}: written, but a paragraph ends mid-sentence (a page or column break?): ...{' '.join(par.split())[-50:]}")
                claims_keyed = any("opens with print's sentence about the mark" in r["note"] for r in mine)
                claimed_intro = next((props.get((eid, r["anchor"]), "").split("\n\n", 1)[0] for r in mine
                                      if "opens with print's sentence about the mark" in r["note"]), "")
                if claims_keyed and (not claimed_intro or not keyed_intro_present(e.body, claimed_intro)):
                    errors.append(f"{eid}: the ledger marks this entry as key-marked but its printed intro is missing")
                if leaked_head_fragment(e.body, claimed_intro if claims_keyed else "", section_labels=allowed):
                    errors.append(f"{eid}: written body starts with a leaked key mark or ability-tag fragment")
                body = norm(e.body)
                for r in mine:
                    text = props.get((eid, r["anchor"]))
                    if text is not None and norm(text) not in body:
                        errors.append(f"{eid}: written, but the printed text of `{r['anchor']}` is not in the entry")
                singles = [r for r in mine if r["shape"] == "single"]
                if singles:
                    proposal = props.get((eid, singles[0]["anchor"]))
                    if not proposal or not proposal.strip():
                        errors.append(f"{eid}: written single-power entry has no print proposal")
                    elif not single_body_matches_proposal(eid, proposal, e.body):
                        errors.append(f"{eid}: written single-power body differs from its complete print proposal")
                    expected_tag = singles[0]["ability_tag"]
                    actual_tag = (e.data.get("fields") or {}).get("ability_type", "")
                    tag_error = written_tag_error(eid, expected_tag, actual_tag)
                    if tag_error:
                        errors.append(tag_error)
                # ruling 63: the ability tag is print's, so a written single-power entry whose printed head has one carries it
                single = [r for r in mine if r["shape"] == "single"]
                continue
            if shape == "none":
                if mine and any(r["status"] != LEDGER for r in mine):
                    errors.append(f"{eid}: no import row is left, but the table has a row that is not `written`")
                continue
            if not mine:
                pending += 1                  # a part of the book that no batch has compared yet: reported, not an error
                continue
            partial = [r for r in mine if r["status"] == LEDGER]
            if partial:
                row = partial[0]
                variant = (book, eid, row["anchor"])
                if len(partial) != 1 or row["shape"] != "variant" or any(r is not row and r["status"] != "hold" for r in mine):
                    errors.append(f"{eid}: mixed written statuses outside a single variant")
                elif variant != LEGACY_PARTIAL_VARIANT:
                    try:
                        reviewed, actual = partial_variant_body(e, book, mine, proposals.get(eid, []), row["anchor"])
                        if norm(reviewed) != norm(actual):
                            errors.append(f"{eid}#{row['anchor']}: written variant differs from its complete proposal")
                    except ValueError as error:
                        errors.append(str(error))
            have = {r["span_sha256"] for r in mine if r["shape"] not in ("section", "variant")}
            if have != {sha for _, sha in powers_of(e)}:
                errors.append(f"{eid}: the table is stale (the spans of the import rows changed)")
            elif all(r["status"] in SETTLED for r in mine):
                errors.append(f"{eid}: settled but not written (run --write)")
        print(f"{book}: {len(entries)} class options: {len(written)} written (ledger), {cen['single']} single-power and {cen['multi']} multi-power "
              f"not converted, {cen['none']} without import rows (reported, not rewritten); {pending} with import rows not compared yet")
    for line in errors:
        print("error:", line)
    return 1 if errors else 0


# ---- self-test -----------------------------------------------------------------------------------

def self_test() -> int:
    global CORPUS_ROOT
    ok, bad = 0, []

    def eq(a, b, what):
        nonlocal ok
        if a == b:
            ok += 1
        else:
            bad.append(f"{what}: {a!r} != {b!r}")

    def rejects(read, what):
        try:
            read()
        except ValueError:
            eq(True, True, what)
        else:
            eq(False, True, what)

    invoke = "ref/hkdiscipline/invoke-glyph"
    invoke_page = [(356, 473, 1, "An Order of the Glyph Hellknight gains the discipline.", 200),
                   (410, 473, 1, "Invoke Glyph (Sp and Ex): The Hellknight creates a glyph.", 200),
                   (416, 108, 1, "A neighboring stat block occupies the same lines.", 200),
                   (427, 788, 1, "A margin caption.", 80),
                   (536, 459, 1, "He resists glyphs or symbol spells.", 200)]
    invoke_book = fp.Book({"1": 12}, {49: invoke_page}, {49: 47}, set())
    eq(single_option_region_print(invoke_book, invoke, 47),
       ("An Order of the Glyph Hellknight gains the discipline.\n\n"
        "The Hellknight creates a glyph. He resists glyphs or symbol spells.", "Invoke Glyph (Sp and Ex)"),
       "a bounded sidebar keeps its introduction and excludes neighbors and captions")
    rejects(lambda: single_option_region_print(invoke_book, invoke, 46), "a different cited folio cannot bind the sidebar")
    truncated_book = dataclasses.replace(invoke_book, pages={49: invoke_page[:-1]})
    rejects(lambda: single_option_region_print(truncated_book, invoke, 47), "a truncated sidebar cannot settle")

    apg_intro = [(960, 468, 1, "as uncovering other discoveries. Discoveries that modify", 332),
                 (978, 468, 1, "bombs that are marked with an asterisk (*) do not stack.", 332),
                 (996, 468, 1, "Only one such discovery can be applied to an individual", 332),
                 (1014, 468, 1, "bomb. The DC of any saving throw called for by a discovery", 332)]
    apg_option = [(618, 122, 1, "<i>Acid bomb*</i>: The alchemist creates a bomb.", 318),
                   (636, 468, 1, "Delayed bomb belongs to the other column.", 332),
                   (672, 108, 1, "It deals more damage 1 round later.", 332),
                   (690, 122, 1, "Combine extracts begins here.", 318)]
    apg = fp.Book({"1": 12}, {29: apg_intro, 30: apg_option}, {29: 28, 30: 29}, set())
    eq(single_option_region_print(apg, APG_ACID_BOMB, 29),
       ("Discoveries that modify bombs that are marked with an asterisk (\\*) do not stack. "
        "Only one such discovery can be applied to an individual bomb.\n\n"
        "The alchemist creates a bomb. It deals more damage 1 round later.", "Acid Bomb"),
       "APG Acid bomb preserves the exact two keyed sentences and excludes both neighboring spans")
    unmarked = [(top, left, font, raw.replace("bomb*", "bomb"), width)
                for top, left, font, raw, width in apg_option]
    rejects(lambda: single_option_region_print(dataclasses.replace(apg, pages={29: apg_intro, 30: unmarked}),
                                                APG_ACID_BOMB, 29),
            "APG Acid bomb requires the printed star before applying the keyed rule")
    eq(marked_head_intro("advanced-players-guide", "ref/discovery/precise-bombs"), "",
       "the APG Acid bomb rule does not attach to an unrelated option")
    INTRO_MARK_TEXT.pop(("advanced-players-guide", APG_ACID_BOMB))

    linnorm = fp.Book({"1": 12}, {115: [
        (312, 108, 1, "The following new rage powers can be taken by any", 332),
        (330, 108, 1, "barbarian or skald who meets the prerequisites.", 332),
        (1032, 121, 1, "<i>Linnorm Death Curse, Ice (Su)</i>: The power", 318),
        (114, 468, 1, "continues in the other column.", 332),
        (204, 468, 1, "The target gains vulnerability to cold.", 332),
        (222, 481, 1, "Taiga starts here.", 319),
        (564, 481, 1, "<i>Linnorm Death Curse, Tor (Su)</i>: The power begins here.", 319),
        (654, 468, 1, "A character must be at least 8th level to select this rage power.", 332),
        (672, 468, 1, "Curse of Boiling Blood: save Will; effect deals pain from its", 332),
        (726, 468, 1, "boiling blood (this is a pain effect).", 332),
        (744, 481, 1, "Raging Flier starts here.", 319),
    ]}, {115: 114}, set())
    linnorm_intro = "The following new rage powers can be taken by any barbarian or skald who meets the prerequisites."
    eq(single_option_region_print(linnorm, "ref/ragepower/ice-linnorm-death-curse", 114),
       (linnorm_intro + "\n\nThe power continues in the other column. The target gains vulnerability to cold.",
        "Linnorm Death Curse, Ice (Su)"),
       "Ice Linnorm retains the verified cross-column continuation")
    eq(single_option_region_print(linnorm, "ref/ragepower/tor-linnorm-death-curse", 114),
       (linnorm_intro + "\n\nThe power begins here. A character must be at least 8th level to select this rage power. "
        "Curse of Boiling Blood: save Will; effect deals pain from its boiling blood (this is a pain effect).",
        "Linnorm Death Curse, Tor (Su)"),
       "Tor Linnorm includes its save and effect and stops before Raging Flier")

    def um_block(label, prose="", page=34):
        runs = [(label, True, False)]
        if prose:
            runs.append((": " + prose, False, False))
        return fp.Para("para" if prose else "title", runs, page, 0)

    domain_blocks = []
    familiars = {"Eagle": "hawk", "Serpent": "viper"}
    for name in ULTIMATE_MAGIC_OPTION_FAMILIES["druiddomain"][4]:
        domain_blocks += [um_block(f"{name} Domain"), um_block("Granted Powers", f"{name} introduction.")]
        if name in familiars:
            domain_blocks.append(um_block("Familiar", f"You gain a {familiars[name]} familiar."))
        if name == "Wolf":
            domain_blocks.append(um_block("Pack Tactics (Ex)", "Wolf power."))
        domain_blocks.append(um_block("Domain Spells", "1st—mount."))
    ending = um_block("Vermin Companions", page=36)
    domain_blocks.extend((ending, um_block("Trip", "Vermin rules.", page=36)))
    domains = split_named_options(domain_blocks, "druiddomain")
    eq([domains[name][2].plain() for name in ("eagle", "serpent")],
       ["Familiar: You gain a hawk familiar.", "Familiar: You gain a viper familiar."],
       "identical Familiar headings retain the bodies from their own domains")
    eq([name for name, section in domains.items() if any(fp.head_of_para(block) == "Pack Tactics (Ex)" for block in section)],
       ["wolf"], "only Wolf claims Pack Tactics")
    eq(domains["wolf"][-1].plain(), "Domain Spells: 1st—mount.", "Wolf ends before Vermin Companions")
    mountain = "ref/druiddomain/mountain"
    printed_list = ("Domain Spells: 1st—fist of stone**, 2nd—stone call**, 3rd—cloak of winds**, "
                    "4th—stoneskin, 5th—geyser**, 6th—suffocate**, 7th—flesh to stone, "
                    "8th—animal shapes (canines only), 9th—clashing rocks**.")
    spell_names = ("stone fist", "stone call", "cloak of winds", "stoneskin", "geyser",
                   "suffocation", "flesh to stone", "animal shapes", "clashing rocks")
    spell_targets = {name: {"ref/spell/" + name.replace(" ", "-")} for name in spell_names}
    spell_list = "**Domain Spells**\n\n" + "\n".join(f"1. {n}" + (" (canines only)" if i == 7 else "")
                                                     for i, n in enumerate(spell_names))
    linked = linked_ultimate_magic_domain_spells(mountain, spell_list, printed_list, spell_targets)
    eq(linked.splitlines()[0], "1. [fist of stone](ref/spell/stone-fist)", "Mountain preserves the printed name and links Stone Fist")
    eq(linked.splitlines()[5], "1. [suffocate](ref/spell/suffocation)", "Mountain links Suffocation")
    eq(linked.splitlines()[7], "1. [animal shapes](ref/spell/animal-shapes) (canines only)", "qualifier sits outside the spell link")
    eq(linked_ultimate_magic_domain_spells(mountain, spell_list, printed_list.replace("canines", "felines"), spell_targets),
       None, "changed domain spell restriction holds")
    eq(linked_ultimate_magic_domain_spells(mountain, spell_list, printed_list.replace("8th—", "9th—"), spell_targets),
       None, "the domain list must contain levels one through nine in order")
    eq(linked_ultimate_magic_domain_spells(mountain, spell_list, printed_list,
                                          {**spell_targets, "stone fist": {"ref/spell/stone-fist", "ref/spell/unrelated"}}),
       None, "ambiguous spell targets hold")
    eq(linked_ultimate_magic_domain_spells(mountain, spell_list.replace("1. stone fist", "1. [stone fist](ref/spell/stone-call)"),
                                          printed_list, spell_targets), None, "an existing spell link cannot change targets silently")
    rejects(lambda: split_named_options(domain_blocks[1:], "druiddomain"), "missing start is rejected")
    rejects(lambda: split_named_options(domain_blocks + domain_blocks[:1], "druiddomain"), "duplicate start is rejected")
    rejects(lambda: split_named_options(domain_blocks[:-2], "druiddomain"), "missing terminal title is rejected")
    rejects(lambda: split_named_options([um_block("Aquatic Domain", "A mention in prose."), *domain_blocks[1:]], "druiddomain"),
            "a run-in name is not an entry title")
    rejects(lambda: split_named_options([block for block in domain_blocks if block.plain() != "Cave Domain"], "druiddomain"),
            "a missing sibling is not merged into the preceding domain")
    with_unexpected_title = domain_blocks[:2] + [um_block("Unrelated section")] + domain_blocks[2:]
    rejects(lambda: split_named_options(with_unexpected_title, "druiddomain"),
            "an unknown intervening title is not appended to the preceding domain")

    shadow_titles = ["Shadow (Bloodrager Bloodline)", "Shadow Subdomain (Cleric Subdomain)",
                     "Shadow (Psychic Discipline)", "Shadow Blessing (Warpriest Blessing)",
                     "Dusk Knight (Paladin Archetype)"]
    shadow_blocks = []
    for title in shadow_titles:
        shadow_blocks += [um_block(title), um_block("Deities", f"{title} example.")]
    eq([section[0].plain() for section in verified_title_windows(shadow_blocks, shadow_titles, "fixture")],
       shadow_titles[:-1], "each Shadow option is bounded by its full title")
    rejects(lambda: verified_title_windows(shadow_blocks[:2] + shadow_blocks[4:], shadow_titles, "fixture"),
            "a missing Shadow subdomain boundary cannot merge it into the bloodline")
    shadow_spell_import = "\n".join("**Spells:** " + text for text in (
        "Ray of enfeeblement (7th)", "[Darkvision](ref/rule/darkvision) (10th)",
        "Deeper darkness (13th)", "Shadow conjuration (16th)"))
    shadow_spell_print = "_Ray of enfeeblement_ (7th), _darkvision_ (10th), _deeper darkness_ (13th), _shadow conjuration_ (16th)."
    shadow_spell_targets = {name: {"ref/spell/" + name.replace(" ", "-")} for name in (
        "ray of enfeeblement", "darkvision", "deeper darkness", "shadow conjuration")}
    eq("_[darkvision](ref/spell/darkvision)_ (10th)" in shadow_bloodline_spells(
        shadow_spell_import, shadow_spell_print, shadow_spell_targets), True, "the bonus spell links to darkvision's spell")
    eq(shadow_bloodline_spells(shadow_spell_import, shadow_spell_print.replace("10th", "9th"), shadow_spell_targets),
       None, "an unexpected Shadow bloodline bonus spell level is held")

    for publication, (first, last, _, terminal, names) in INTRIGUE_INQUISITIONS.items():
        intrigue_blocks = []
        for name in names:
            intrigue_blocks += [um_block(f"{name} Inquisition", page=first),
                                um_block("Deities", "A deity.", page=first),
                                um_block("Granted Powers", f"{name} introduction.", page=first)]
        intrigue_blocks.append(um_block(terminal, page=last))
        matched = split_named_options(intrigue_blocks, "inquisition", publication)
        eq([section[-1].plain() for section in matched.values()],
           [f"Granted Powers: {name} introduction." for name in names],
           "each Intrigue inquisition owns its own introduction")
        rejects(lambda: split_named_options(intrigue_blocks[:-1], "inquisition", publication),
                "a missing terminal heading holds the Intrigue comparison")

    black_powder, spellkiller = ULTIMATE_COMBAT_INQUISITIONS
    shared_deity = um_block("Deities", "Any (with GM approval).", page=52)
    firearms = um_block("Granted Powers", "You gain Gunsmithing as a bonus feat.", page=52)
    disrupt = um_block("Granted Powers", "You gain Disruptive as a bonus feat.", page=52)
    uc_blocks = [um_block(ULTIMATE_COMBAT_INQUISITIONS[black_powder], page=52), shared_deity, firearms,
                 um_block(ULTIMATE_COMBAT_INQUISITIONS[spellkiller], page=52), shared_deity, disrupt,
                 um_block("ICONOCLAST (ARCHETYPE)", page=52)]
    uc_sections = split_ultimate_combat_inquisitions(uc_blocks)
    original = fp.Entry(Path("black-powder.md"), black_powder, "Black Powder", "class_option", "",
                        "**Associated Deities**\n\n**Details:** Any (with GM approval)\n\n"
                        "**Granted Powers**\n\n**Ability:** You gain [Gunsmithing](ref/feat/gunsmithing) as a bonus feat.",
                        {}, "ultimate-combat", "52", [])
    eq([r["print"] for r in compare_ultimate_combat_inquisition(original, uc_sections[black_powder], set(), {})],
       ["Any (with GM approval).", "You gain [Gunsmithing](ref/feat/gunsmithing) as a bonus feat."],
       "the bounded inquisition retains its own Granted Powers and printed deity line")
    rejects(lambda: compare_ultimate_combat_inquisition(original, uc_sections[spellkiller], set(), {}),
            "neighboring Granted Powers text fails comparison with the original entry")
    rejects(lambda: split_ultimate_combat_inquisitions(uc_blocks[:-1]), "the last inquisition must have a verified end")
    rejects(lambda: split_ultimate_combat_inquisitions(uc_blocks[:3] + [firearms] + uc_blocks[3:]),
            "a repeated Granted Powers label cannot claim another section")

    def um_line(col, top, text):
        return {"col": col, "top": top, "runs": [(text, False, False)]}

    table_left = [um_line(0, 0, "Table 1–2: Inquisitions for Golarion Deities"), um_line(0, 1, "Deity AL Portfolio")]
    for i in range(2, 22):
        name = {2: "Erastil", 21: "Rovagug"}.get(i, f"Deity {i}")
        table_left.append(um_line(0, i, f"{name} LG Portfolio" if i == 2 else f"{name} CE Portfolio"))
    table_right = [um_line(1, 1, "Inquisitions")]
    table_right.extend(um_line(1, i, "Conversion, Heresy") for i in range(2, 22) if i != 5)
    left_prose = um_line(0, 23, "Fervor Inquisition")
    right_prose = um_line(1, 23, "Righteous Infiltration (Ex): You use your Wisdom modifier.")
    table_page = table_left + [left_prose] + table_right + [right_prose]
    eq(without_ultimate_magic_deity_table(42, table_page), [left_prose, right_prose],
       "neither column contributes deity table cells to inquisition prose")
    rejects(lambda: without_ultimate_magic_deity_table(42, table_page[1:]), "table without caption is rejected")
    rejects(lambda: without_ultimate_magic_deity_table(42, table_page[:-2] + [right_prose]), "partial right-hand table is rejected")
    rejects(lambda: without_ultimate_magic_deity_table(42, table_page[:-1]), "missing resumption of right-hand prose is rejected")

    fate_id = "ref/inquisition/fate"
    fate_source = "**Associated Deities**\n\n**Details:** [Nethys](ref/faith/nethys),\n[Pharasma](ref/faith/pharasma)\n\n### Granted Powers"
    eq(linked_deity_list(fate_id, fate_source, "Nethys, Pharasma."),
       "[Nethys](ref/faith/nethys), [Pharasma](ref/faith/pharasma).", "ordered deity names preserve both original targets")
    eq(linked_deity_list(fate_id,
                                  "**Deities:** [Nethys](ref/faith/nethys), [Pharasma](ref/faith/pharasma).",
                                  "Nethys, Pharasma."),
       "[Nethys](ref/faith/nethys), [Pharasma](ref/faith/pharasma).", "the written deity line can be matched again")
    eq(linked_deity_list(fate_id, fate_source, "Pharasma, Nethys."), None, "reordered deity list stays held")
    eq(linked_deity_list(fate_id, fate_source, "Nethys."), None, "missing deity stays held")
    eq(linked_deity_list(fate_id, fate_source.replace("ref/faith/pharasma", "ref/faith/nethys"),
                                          "Nethys, Pharasma."), None, "duplicate deity link target stays held")
    order_source = "**Associated Deities**\n\n**Details:** Abadar, Iomedae, Sarenrae\n\n### Granted Powers"
    eq(linked_deity_list("ref/inquisition/order", order_source, "Abadar, Iomedae, Sarenrae."),
       "[Abadar](ref/faith/abadar), [Iomedae](ref/faith/iomedae), [Sarenrae](ref/faith/sarenrae).",
       "Order's plain names use the verified targets")
    pronoun_fix = [("to it", "to its")]
    for apply in (apply_errata_text, apply_fixes):
        eq(apply("A bonus to it checks.", pronoun_fix), "A bonus to its checks.", "replace the exact printed pronoun")
        eq(apply("A bonus to its checks.", pronoun_fix), "A bonus to its checks.", "do not amend an already corrected pronoun")

    talent_page = fp.Book({}, {29: [
        (906, 108, 1, "Rogues can select these talents.", 300),
        (942, 108, 1, "Investigators can select acrobatic assist and demand attention.", 300),
        (996, 108, 1, "Slayers can take demand attention.", 300),
    ]}, {29: 27}, set())
    for slug, investigator, slayer in (("demand-attention", True, True),
                                      ("acrobatic-assist", True, False), ("heads-up", False, False)):
        eligibility = cohorts_eligibility(talent_page, "ref/talent/" + slug)
        eq(("Rogues" in eligibility, "Investigators" in eligibility, "Slayers" in eligibility),
           (True, investigator, slayer), f"shared eligibility for {slug}")

    for entry_id, heading, adjacent in (
        ("ref/ninjatrick/spiritual-companion", "Slayer Advanced Talents The following advanced talents are available for slayers.", "Armored Marauder"),
        ("ref/slayertalent/swallow-reversal", "Vigilante Social Talents The following social talents are available for vigilantes.", "Always Prepared"),
        ("ref/soctalent/morphic-mask", "Vigilante Talents The following talents are available for vigilantes.", "Leap and Bound"),
    ):
        span = f"Printed rule text. {heading} {adjacent} remains available to its own entry."
        clipped = chronicle_group_boundary(entry_id, span)
        eq(clipped, "Printed rule text.", f"{entry_id} ends before the next group and retains adjacent prose for its own entry")
        eq(chronicle_group_boundary("ref/vigtalent/adjacent-entry", span), span,
           f"a neighboring entry keeps its complete Chronicle prose after {entry_id}")

    graceful_blocks = [
        fp.Para("title", [("Graceful Athlete", False, False)], 6, 1),
        fp.Para("para", [("Benefit: unrelated feat text", True, False)], 6, 1),
        fp.Para("para", [("Special", True, False), (": Investigators, rogues (including unchained rogues), and slayers can select this feat" + fp.SUPERSCRIPT + "PU.", False, False)], 6, 1),
        fp.Para("title", [("Lucky", False, False)], 6, 1),
    ]
    eq(extract_graceful_athlete_special(graceful_blocks),
       "Investigators, rogues (including unchained rogues), and slayers can select [Graceful Athlete](ref/feat/graceful-athlete).",
       "Graceful Athlete extraction reads only its following Special paragraph and normalizes its self-reference")
    for bad_blocks, label in (
        ([graceful_blocks[0], graceful_blocks[1], graceful_blocks[3]], "missing Special paragraph"),
        ([*graceful_blocks[:1], *graceful_blocks[:1], *graceful_blocks[1:]], "ambiguous feat heading"),
        ([graceful_blocks[0], fp.Para("para", [("Special", True, False), (": Investigators and rogues can select this feat.", False, False)], 6, 1)], "missing class evidence"),
    ):
        try:
            extract_graceful_athlete_special(bad_blocks)
        except ValueError:
            eq(True, True, f"Graceful Athlete extraction fails closed on {label}")
        else:
            eq(False, True, f"Graceful Athlete extraction fails closed on {label}")

    stat_head = fp.Para("para", [("STATISTICS:", True, False)], 140, 0)
    totem_head = fp.Para("para", [("Atavism Totem, Lesser (Su)", True, False), (": A bite.", False, False)], 140, 0)
    eq(villain_codex_single_blocks([stat_head, totem_head], "Lesser Atavism Totem"), [totem_head],
       "Villain Codex starts the single-power window at its inverted run-in head")
    eq(villain_codex_single_blocks([totem_head, totem_head], "Lesser Atavism Totem"), [],
       "Villain Codex rejects ambiguous printed heads")
    aquatic = fp.Para("para", [("Aquatic Action (Ex)", True, False)], 20, 1)
    vigilante_talents = fp.Para("title", [("VIGILANTE TALENTS", True, False)], 20, 1)
    eq(people_of_the_wastes_aquatic_action_blocks([aquatic, vigilante_talents, aquatic]), [aquatic],
       "People of the Wastes uses the talent after the Vigilante Talents heading")
    eq(people_of_the_wastes_aquatic_action_blocks([aquatic]), [],
       "People of the Wastes does not fall back to the archetype's Aquatic Action")
    eq(inverted("Greater Beast Totem (Su)"), "Beast Totem, Greater (Su)", "print sets the variant behind the name")
    eq(norm(r"Talents marked with an asterisk (\*)"), "Talents marked with an asterisk (*)",
       "proposal comparison normalizes escaped literal asterisks")
    eq(norm(r"A literal \_ mark"), r"A literal \_ mark",
       "proposal comparison leaves unrelated escaped marks unchanged")
    eq(inverted("Beast Totem"), "Beast Totem", "a name without a variant stays")
    _arg_group_page = [
        (452, 108, 59, "New Evolutions", 116),
        (474, 108, 41, "The following evolutions are available to all summoners.", 321),
        (509, 108, 61, "2-Point Evolutions", 110),
    ]
    _arg_group_bk = fp.Book({}, {112: _arg_group_page}, {112: 111}, set())
    eq(advanced_race_guide_evolution_group(_arg_group_bk),
       ("## New Evolutions\n\nThe following evolutions are available to all summoners.\n\n## 2-Point Evolutions", 111),
       "Advanced Race Guide p. 111 reads its ordered left-column evolution group")
    try:
        advanced_race_guide_evolution_group(fp.Book({}, {112: _arg_group_page + [_arg_group_page[0]]}, {112: 111}, set()))
        _arg_duplicate = False
    except ValueError:
        _arg_duplicate = True
    eq(_arg_duplicate, True, "Advanced Race Guide p. 111 rejects duplicate group boundaries")
    _lfw_intro = "Any eidolon that serves a twinned summoner and meets the prerequisites can take the following new evolutions. These evolutions cannot be selected with the aspect ability."
    _lfw_blocks = [fp.Para("title", [("EVOLUTIONS", False, False)], 19, 0, 20),
                   fp.Para("para", [(_lfw_intro, False, False)], 19, 0),
                   fp.Para("title", [("1-point evolution", False, False)], 19, 0, 20),
                   fp.Para("para", [("The following evolution costs 1 point from the eidolon’s evolution pool.", False, False)], 19, 0),
                   fp.Para("title", [("2-point evolutions", False, False)], 19, 0, 20),
                   fp.Para("para", [("The following evolutions cost 2 points from the eidolon’s evolution pool.", False, False)], 19, 0),
                   fp.Para("title", [("Next section", False, False)], 19, 0, 20)]
    _lfw_read_blocks = fp.read_blocks
    fp.read_blocks = lambda _book, _first, _last: _lfw_blocks
    _lfw_book = fp.Book({}, {}, {}, set())
    eq(legacy_first_world_unchevolution_group(_lfw_book, "ref/unchevolution/shared-evolution"),
       (f"## Evolutions\n\n{_lfw_intro}\n\n## 1-Point Evolution\n\nThe following evolution costs 1 point from the eidolon’s evolution pool.", 19),
       "Legacy of the First World p. 19 extracts the 1-point group and cost from print")
    eq(legacy_first_world_unchevolution_group(_lfw_book, "ref/unchevolution/extra-feat"),
       (f"## Evolutions\n\n{_lfw_intro}\n\n## 2-Point Evolutions\n\nThe following evolutions cost 2 points from the eidolon’s evolution pool.", 19),
       "Legacy of the First World p. 19 extracts the 2-point group and cost from print")
    _lfw_blocks.append(fp.Para("title", [("EVOLUTIONS", False, False)], 19, 0, 20))
    try:
        legacy_first_world_unchevolution_group(_lfw_book, "ref/unchevolution/shared-slot")
        _lfw_duplicate = False
    except ValueError:
        _lfw_duplicate = True
    eq(_lfw_duplicate, True, "Legacy of the First World p. 19 rejects ambiguous source headings")
    fp.read_blocks = _lfw_read_blocks
    _arg_intro_bk = fp.Book({}, {117: [(148, 122, 40, "The following discoveries can be taken by", 300),
                                       (166, 122, 40, "alchemists. Discoveries marked with a single", 300),
                                       (184, 122, 40, "asterisk (*) do not stack.", 300),
                                       (202, 135, 56, "<i>First Bomb (Su)</i>: The alchemist", 300)]}, {117: 116}, set())
    eq(advanced_race_guide_discovery_intro(_arg_intro_bk, 116),
       ("The following discoveries can be taken by alchemists. Discoveries marked with a single asterisk (*) do not stack.", 116),
       "Advanced Race Guide discovery intro reads contiguous print lines and stops at the styled option")
    _arg_intro_bk.pages[117][-1] = (220, 496, 56, "<i>First Bomb (Su)</i>: The alchemist", 300)
    try:
        advanced_race_guide_discovery_intro(_arg_intro_bk, 116)
        _arg_boundary_rejected = False
    except ValueError:
        _arg_boundary_rejected = True
    eq(_arg_boundary_rejected, True, "Advanced Race Guide discovery intro rejects a changed source boundary")
    eq(counts_for_duplicate_check({"book": "ultimate-intrigue", "shape": "section", "status": "hold", "note": "window is not anchored"}), False, "Ultimate Intrigue's unanchored held multi-power section cannot claim a single head")
    eq(counts_for_duplicate_check({"book": "chronicle-of-legends", "entry": "ref/vigtalent/morphic-weaponry", "shape": "section", "status": "hold", "note": "window is not anchored"}), False, "Chronicle of Legends Morphic Weaponry unanchored held section cannot claim a single head")
    eq(counts_for_duplicate_check({"book": "chronicle-of-legends", "entry": "ref/vigtalent/volatile-arrows", "shape": "section", "status": "hold", "note": "window is not anchored"}), False, "Chronicle of Legends Volatile Arrows unanchored held section cannot claim a single head")
    eq(counts_for_duplicate_check({"book": "chronicle-of-legends", "entry": "ref/vigtalent/morphic-weaponry", "shape": "section", "status": "print", "note": "window is not anchored"}), True, "a settled Chronicle section still claims its print text")
    eq(counts_for_duplicate_check({"book": "chronicle-of-legends", "entry": "ref/vigtalent/other", "shape": "section", "status": "hold", "note": "window is not anchored"}), True, "other Chronicle sections keep their prior duplicate-window behavior")
    eq(counts_for_duplicate_check({"book": "chronicle-of-legends", "entry": "ref/vigtalent/morphic-weaponry", "shape": "single", "status": "hold", "note": "window is not anchored"}), True, "a Chronicle single-power hold still participates in duplicate checks")
    eq(counts_for_duplicate_check({"shape": "multi", "status": "hold", "note": "a printed window is anchored"}), True, "an anchored multi-power hold still claims its print text")
    eq(counts_for_duplicate_check({"book": "ultimate-magic", "shape": "section", "status": "hold", "note": "window is not anchored"}), True, "other books keep their prior duplicate-window behavior")
    eq(counts_for_duplicate_check({"shape": "single", "status": "hold", "note": "window is not anchored"}), True, "a single-power hold still participates in duplicate checks")
    eq(fp.import_name("ref/vigtalent/expose-weaknesses", "Expose Weaknesses (Ex)"), "Expose Weakness (Ex)", "Ultimate Intrigue p. 14: printed singular head matches its entry title")
    eq(fp.import_name("ref/vigtalent/environmental-weapon", "Environmental Weapon (Ex)"), "Environment Weapon (Ex)", "Ultimate Intrigue p. 14: the misspelled import head matches the entry title")
    eq(fp.import_name("ref/phrenicamp/complex-countermeasures", "Complex Countermeasures (Ex)"), "Complex Countermeasure (Ex)", "Occult Adventures p. 60: printed singular head matches its entry title")
    eq(fp.import_name("ref/invtalent/iconclastic-strike", "Iconclastic Strike (Ex)"), "Iconoclastic Strike (Ex)", "Inner Sea Intrigue p. 31: the legacy head spelling maps only for this stable entry id")
    eq(PRINT_TEXT_OVERRIDES["occult-adventures", "ref/phrenicamp/mimic-metamagic"].startswith("When the psychic gains this amplification"), True,
       "Occult Adventures p. 63 table interruption is replaced with the printed prose")
    eq("Table 1–8" in PRINT_TEXT_OVERRIDES["occult-adventures", "ref/phrenicamp/mimic-metamagic"], False,
       "the Psychic Spells Known table is not part of Mimic Metamagic")
    eq("Table 1–7" in PRINT_TEXT_OVERRIDES["occult-adventures", "ref/phrenicamp/ongoing-defense"], False,
       "the Psychic class table is not part of Ongoing Defense")
    eq("see page 144" in PRINT_TEXT_OVERRIDES["occult-adventures", "ref/phrenicamp/undercast-surge"], True,
       "Occult Adventures p. 62 keeps the printed page reference")
    eq(PRINT_TEXT_OVERRIDES.get(("ultimate-magic", "ref/phrenicamp/mimic-metamagic")), None,
       "the Occult Adventures table correction does not affect another book")
    eq(print_override_runs("_mind thrust III_ quicken [Quicken Spell](ref/feat/quicken-spell)"),
       [("mind thrust III", False, True), (" quicken ", False, False), ("Quicken Spell", False, False)],
       "a reviewed print transcription keeps its actual italics and leaves the roman word quicken unitalicized")
    eq(GROUP_LINE_ENTRIES, {
        "ref/phrenicamp/dispelling-pulse", "ref/phrenicamp/dual-amplification", "ref/phrenicamp/mimic-metamagic",
        "ref/phrenicamp/space-rending-spell", "ref/phrenicamp/subordinate-spell", "ref/phrenicamp/synaptic-shock",
        "ref/phrenicamp/turning-shield",
    }, "the seven major amplifications require their printed group line")
    eq(MAJOR_AMPLIFICATIONS_LINE,
       "At 11th level and every 4 levels thereafter, a psychic can choose one of the following major amplifications in place of a phrenic amplification.",
       "the Major Amplifications group line keeps the printed 11th-level gate")
    eq(single_name_matches_title("ultimate-intrigue", "ref/vigtalent/expose-weaknesses", "Expose Weakness", "Expose Weaknesses (Ex)"), True, "a printed singular head can match the exact entry title through its import-head correction")
    eq(single_name_matches_title("ultimate-intrigue", "ref/vigtalent/environmental-weapon", "Environment Weapon", fp.import_name("ref/vigtalent/environmental-weapon", "Environmental Weapon (Ex)")), True, "Ultimate Intrigue p. 14: the printed title matches after the import-head correction")
    eq(print_match_title("spymasters-handbook", "ref/ninjatrick/breath-of-the-ancestors", "Breath of the Ancestors (Su)"),
       "Breath of the Ancestor (Su)", "Spymaster's Handbook p. 22: the singular printed head matches the plural corpus title")
    eq(single_name_matches_title("spymasters-handbook", "ref/ninjatrick/breath-of-the-ancestors", "Breath of the Ancestors", "Breath of the Ancestors (Su)"), True,
       "Spymaster's Handbook p. 22: the printed singular head can match the permanent plural entry id")
    eq("1d4 ability damage (see above)" in PRINT_TEXT_OVERRIDES["martial-arts-handbook", "ref/ninjatrick/ki-venom"], True,
       "Martial Arts Handbook pp. 20–21: the poison statistics continue across the page break")
    eq("[negative energy affinity](ref/umr/negative-energy-affinity)" in PRINT_TEXT_OVERRIDES["spymasters-handbook", "ref/soctalent/guise-of-life"], True,
       "Spymaster's Handbook p. 26: the printed racial-trait link is placed in the printed sentence")
    eq("[Expert Sniper](ref/feat/expert-sniper)" in PRINT_TEXT_OVERRIDES["magic-tactics-toolbox", "ref/talent/superior-sniper"], True,
       "Magic Tactics Toolbox p. 27: the printed feat name links to its matching feat")
    eq(printed_stat_block_is_complete("martial-arts-handbook", "ref/ninjatrick/ki-venom", "**Cure:** 1 save"), True,
       "Martial Arts Handbook p. 20: a printed poison stat block may end without prose punctuation")
    eq(printed_stat_block_is_complete("martial-arts-handbook", "ref/ninjatrick/ki-venom", "**Cure:** 1 save extra"), False,
       "the poison-stat exception does not accept trailing unprinted words")
    eq(PRINTED_OUTSIDE_ROWS[("martial-arts-handbook", "ref/ninjatrick/ki-venom")], {"Cure", "Effect", "Frequency", "Save", "Type"},
       "Martial Arts Handbook p. 20: imported poison-stat rows belong to the printed Ki Venom entry")
    eq(INVERTED_HEAD.match("Beast Totem, Greater (Su)").groups(), ("Beast Totem", "Greater", " (Su)"), "the inverted head is read")
    eq(INVERTED_HEAD.match("Pool Strike, Arcing (Su)").groups(), ("Pool Strike", "Arcing", " (Su)"), "an inverted Pool Strike head is read")
    eq(inverted("Arcing Pool Strike (Su)"), "Pool Strike, Arcing (Su)", "the title's variant moves behind its base name")
    eq(inverted("Weapon Training (Ex)"), "Weapon Training (Ex)", "a non-variant title remains unchanged")
    eq(ability_tag_for_option("core-rulebook", "Fast Stealth", "Fast Stealth (Ex)"), ("Ex", False),
       "Core Rulebook ability tag comes from print's head")
    eq(ability_tag_for_option("core-rulebook", "Fast Stealth (Ex)", "Fast Stealth"), ("", False),
       "Core Rulebook does not inherit an unprinted tag")
    eq(ability_tag_for_option("pathfinder-unchained", "Bite", "Bite (Ex)"), ("Ex", False),
       "Pathfinder Unchained ability tag comes from print's head")
    eq(ability_tag_for_option("pathfinder-unchained", "Bite (Su)", "Bite (Ex)"), ("Ex", True),
       "Pathfinder Unchained printed tag disagrees with an imported tag")
    pu_claim = {"book": "pathfinder-unchained", "page": "35", "feature": "Climb (Ex)", "print_sha256": "same"}
    eq(printed_claim_key(pu_claim) == printed_claim_key({**pu_claim, "page": "31"}), False,
       "Pathfinder Unchained repeated text on another page is not a duplicate claim")
    eq(printed_claim_key(pu_claim) == printed_claim_key({**pu_claim, "page": "35"}), True,
       "Pathfinder Unchained duplicate claims on the same page still hold")
    eq(ruling69_shared_class_talent("magic-tactics-toolbox", {"ref/talent/scry-slip", "ref/invtalent/scry-slip"}), True,
       "ruling 69 accepts one printed talent span copied to two class entries")
    eq(ruling69_shared_class_talent("blood-of-the-beast", GRACEFUL_ATHLETE_CLASS_OPTIONS), True,
       "Blood of the Beast accepts the exact three Graceful Athlete class-option claims")
    eq(ruling69_shared_class_talent("blood-of-the-beast", {"ref/talent/other", "ref/invtalent/other"}), False,
       "Blood of the Beast shared-claim allowance rejects other entries")
    eq(ruling69_shared_class_talent("blood-of-the-beast", GRACEFUL_ATHLETE_CLASS_OPTIONS | {"ref/feat/graceful-athlete"}), False,
       "Blood of the Beast shared-claim allowance excludes the feat entry")
    eq(ruling69_shared_class_talent("magic-tactics-toolbox", {"ref/talent/scry-slip", "ref/talent/other"}), False,
       "ruling 69 does not accept duplicate claims within one class")
    eq(ruling69_shared_class_talent("core-rulebook", {"ref/talent/scry-slip", "ref/invtalent/scry-slip"}), False,
       "ruling 69 is scoped to the three Player Companion books")
    eq(ruling69_shared_class_talent("distant-realms", {"ref/talent/sever-alignment", "ref/slayertalent/sever-alignment"}), True,
       "Distant Realms shares Sever Alignment across rogue and slayer entries")
    eq(ruling69_shared_class_talent("distant-realms", {"ref/talent/sever-alignment", "ref/slayertalent/aligned-sneak-attack"}), False,
       "Distant Realms rejects shares between different talents")
    eq(INTRO_MARK_SPECS["core-rulebook"]["talent"], ("Talents marked with an asterisk", "sneak attack"),
       "Core Rulebook marked talent intro is registered")
    eq(INTRO_MARK_SPECS["pathfinder-unchained"]["talent"], ("Talents marked with an asterisk", "sneak attack"),
       "Pathfinder Unchained marked talent intro is registered")
    eq(INTRO_MARK_SPECS["blood-of-shadows"]["talent"],
       ("A character cannot take a talent more than once", "cannot select these talents"),
       "Blood of Shadows shared rogue talent restrictions are registered")
    eq(INTRO_MARK_SPECS["ultimate-wilderness"]["discovery"], ("Discoveries marked with a dagger (†)", "do not stack"),
       "Ultimate Wilderness dagger-marked discovery intro is registered")
    eq(leaked_head_fragment("†(Su): The alchemist's bomb applies residue."), True,
       "a daggered ability-tag head fragment is rejected at body start")
    eq(leaked_head_fragment("Intro sentence.\n\n(Su): Residue." , "Intro sentence."), True,
       "an ability-tag fragment is rejected immediately after an intro")
    eq(leaked_head_fragment("**Deities:** Any deity.", section_labels={"Deities"}), False,
       "a written section can start with its ledger label")
    eq(leaked_head_fragment("**Deities:** (Su): Any deity.", section_labels={"Deities"}), True,
       "an ability-tag fragment after the section label is rejected")
    eq(leaked_head_fragment("Discoveries marked with a dagger (†) modify bombs and do not stack.\n\nThe bomb deals piercing damage.", "Discoveries marked with a dagger (†) modify bombs and do not stack."), False,
       "a marked entry with its intro and prose passes the head-fragment guard")
    eq(keyed_intro_present("Intro.\n\nPower.", "Intro."), True,
       "a key-marked entry opens with its exact printed intro")
    eq(keyed_intro_present("Power.", "Intro."), False,
       "a key-marked entry missing its intro is rejected")
    eq(keyed_intro_present("A different intro.\n\nPower.", "Intro."), False,
       "a near-miss intro does not satisfy the key-marked ledger")
    eq(ability_tag_for_option("ultimate-wilderness", "Grounding Goo (Su)", "Grounding Goo† (Su)"), ("Su", False),
       "Ultimate Wilderness dagger-marked head keeps its printed ability tag")
    eq(ability_tag_for_option("ultimate-wilderness", "Grounding Goo (Ex)", "Grounding Goo† (Su)"), ("Su", True),
       "Ultimate Wilderness printed ability tag detects a mismatch")
    old_intro = INTRO_MARK_TEXT.get(("core-rulebook", "talent"))
    INTRO_MARK_TEXT[("core-rulebook", "talent")] = ("Talents marked with an asterisk add effects to sneak attack.", 68)
    eq(marked_head_intro("core-rulebook", "ref/talent/bleeding-attack"),
       "Talents marked with an asterisk add effects to sneak attack.", "Core Rulebook marked intro is read")
    eq(marked_head_page("core-rulebook", "ref/talent/bleeding-attack"), 68, "Core Rulebook marked intro start page")
    if old_intro is None:
        INTRO_MARK_TEXT.pop(("core-rulebook", "talent"), None)
    else:
        INTRO_MARK_TEXT[("core-rulebook", "talent")] = old_intro
    old_intro = INTRO_MARK_TEXT.get(("blood-of-shadows", "talent"))
    INTRO_MARK_TEXT[("blood-of-shadows", "talent")] = ("A character cannot take a talent more than once .", 7)
    eq(marked_head_intro("blood-of-shadows", "ref/talent/emboldening-strike"),
       "A character cannot take a talent more than once.", "Blood of Shadows intro removes OCR spacing before punctuation")
    if old_intro is None:
        INTRO_MARK_TEXT.pop(("blood-of-shadows", "talent"), None)
    else:
        INTRO_MARK_TEXT[("blood-of-shadows", "talent")] = old_intro
    old_intro = INTRO_MARK_TEXT.get(("pathfinder-unchained", "talent"))
    INTRO_MARK_TEXT[("pathfinder-unchained", "talent")] = ("Talents marked with an asterisk add effects to a rogue's sneak attack.", 20)
    eq(marked_head_intro("pathfinder-unchained", "ref/talent/bleeding-attack-unchained-rogue"),
       "Talents marked with an asterisk add effects to a rogue's sneak attack.",
       "Pathfinder Unchained marked talent intro is read")
    eq(marked_head_page("pathfinder-unchained", "ref/talent/bleeding-attack-unchained-rogue"), 20,
       "Pathfinder Unchained marked intro page")
    if old_intro is None:
        INTRO_MARK_TEXT.pop(("pathfinder-unchained", "talent"), None)
    else:
        INTRO_MARK_TEXT[("pathfinder-unchained", "talent")] = old_intro
    errata_print = "The alchemist's Intelligent modifier applies."
    errata_kept = "The alchemist's Intelligence modifier applies."
    eq(apply_errata_text(errata_print, [("Intelligent modifier", "Intelligence modifier")]), errata_kept,
       "an exact reviewed misprint is corrected")
    eq(apply_errata_text(errata_kept, [("Intelligent modifier", "Intelligence modifier")]), errata_kept,
       "a reviewed correction is idempotent")
    eq(proposal_print("core-rulebook", "The \x01Core Rulebook\x02 applies."), "The _Core Rulebook_ applies.",
       "Core Rulebook proposal text uses Markdown italics")
    try:
        near_miss = "The alchemist's intellegent modifier applies."
        eq(apply_errata_text(near_miss, [("Intelligent modifier", "Intelligence modifier")]), near_miss,
           "a near-miss misprint stays unchanged")
    except ValueError:
        eq(False, True, "a near-miss misprint stays unchanged")
    eq(features_front('id = "x"\ngroup = "order"', [("a", None)]), 'id = "x"\ngroup = "order"\nfeatures = [\n  { anchor = "a" },\n]\n', "a front that ends at the group row gets its features")
    P = fp.Para
    E = type("E", (), {"title": "Wing Buffet"})()
    blk = [P("title", [("1-Point Evolutions", True, False)], 60, 0, 18),
           P("para", [("The following evolutions cost 1 point from the eidolon\u2019s evolution pool.", False, False)], 60, 0),
           P("para", [("Bite (Ex)", True, False), (": An eidolon bites.", False, False)], 60, 0),
           P("para", [("Wing Buffet (Ex)", True, False), (": An eidolon buffets.", False, False)], 61, 1),
           P("title", [("2-Point Evolutions", True, False)], 61, 1, 18),
           P("para", [("The following evolutions cost 2 points from the eidolon\u2019s evolution pool.", False, False)], 61, 1)]
    gh = group_heading(E, blk)
    eq(gh and gh[0], "1-Point Evolutions: The following evolutions cost 1 point from the eidolon's evolution pool.", "ruling 61: the heading above the head and its sentence")
    eq(gh and gh[1], 60, "ruling 61: the page of the heading")
    major_line = "Major Amplifications: " + MAJOR_AMPLIFICATIONS_LINE
    major_blocks = [P("para", [(major_line, False, False)], 63, 0),
                    P("para", [("Dispelling Pulse (Su)", True, False), (": The psychic dispels.", False, False)], 63, 0)]
    major = group_heading(type("E", (), {"title": "Dispelling Pulse"})(), major_blocks)
    eq(major, (major_line, 63),
       "Major Amplifications uses the group-line rule and includes its printed level gate")
    eq(major_amplifications_group_line(major_line), True,
       "the exact Major Amplifications sentence is recognized as a group line")
    eq(major_amplifications_group_line(major_line.replace("11th", "10th")), False,
       "a changed Major Amplifications level does not pass as a group line")
    eq(group_heading(type("E", (), {"title": "Nothing"})(), blk), None, "ruling 61: a head that is not printed has no heading")
    eq(group_heading(type("E", (), {"title": "Bite"})(), blk[2:]), None, "ruling 61: no title above the head, no heading")
    eq(with_page('[[sources]]\npublication = "x"\npage = "62"\n\n[fields]\n', "61-62"), '[[sources]]\npublication = "x"\npage = "61-62"\n\n[fields]\n', "ruling 61: the page row becomes a range")
    eq(with_page('[[sources]]\npublication = "x"\n\n[fields]\n', "12"), '[[sources]]\npublication = "x"\npage = "12"\n\n[fields]\n', "a missing source page is added")
    eq(first_page("68-70"), 68, "range-page audit starts at the cited intro page")
    eq(first_page("70"), 70, "single-page audit starts at its page")
    eq(first_page("intro"), None, "page audit skips an invalid page")
    eq([last_page("68-70"), last_page("70")], [70, 70], "range-page audit reads through the printed head page")
    eq("Table 1" in clean_acg_print("ref/exploit/arcane-weapon", "_spell_ Table 1–1: rows Magical supremacy _storing_"), False,
       "ACG Arcane Weapon drops its interleaved class table")
    eq("Spells per Day" in clean_core_rulebook_print("ref/performance/countersong", "An effect. Spells per Day 1st 1 2nd 2 (including the bard himself) uses Perform."), False,
       "CRB Countersong drops interleaved Table 3–3 rows")
    eq("Table 3–4" in clean_core_rulebook_print("ref/performance/inspire-competence", "A bonus. Table 3–4: Bard Spells Known rows _Suggestion (Sp)_: prose."), False,
       "CRB Inspire Competence drops interleaved Table 3–4 rows")
    eq("Master Strike" in clean_core_rulebook_print("ref/talent/feat", "A rogue gains a feat. Master Strike _(Ex)_: A class feature."), False,
       "CRB Feat stops before the Master Strike class feature")
    eq(clean_core_rulebook_print("ref/ragepower/animal-fury", "base attack bonus -5"), "base attack bonus –5",
       "CRB Animal Fury preserves print's en dash")
    eq(clean_pathfinder_unchained_print("the penalty is -5, and damage is 1-1/2 times the modifier"),
       "the penalty is –5, and damage is 1-1/2 times the modifier",
       "Pathfinder Unchained negative values use print's en dash while fractions keep their hyphen")
    eq(pathfinder_unchained_links("ref/unchevolution/swallow-whole",
       "using the [grab](ref/carried/bestiary/rules/universal-monster-rules/grab) ability"),
       "using the [grab](ref/unchevolution/grab) ability", "an evolution named in print links to the Unchained evolution")
    eq(pathfinder_unchained_links("ref/unchevolution/tail-slap", "use its [tail](ref/unchevolution/tail) to strike"),
       "use its tail to strike", "a body-part tail is not linked to the Tail evolution")
    eq(clean_core_rulebook_print("ref/performance/fascinate", "takes a -4 penalty"), "takes a –4 penalty",
       "CRB Fascinate preserves print's en dash")
    eq(core_rulebook_links("ref/performance/soothing-performance", "removes fatigued, sickened, and shaken."),
       "removes [fatigued](ref/misc/fatigued), [sickened](ref/misc/sickened), and [shaken](ref/misc/shaken).",
       "Core Rulebook links its printed conditions")
    eq(core_rulebook_links("ref/ragepower/night-vision", "or a racial trait"),
       "or a [racial trait](ref/rule/low-light-vision)", "Core Rulebook links the named racial trait")
    old_extra = list(EXTRA_NAMES)
    EXTRA_NAMES[:] = ["Suggestion (Sp)"]
    P = fp.Para
    table_blocks = [P("title", [("Table 3–4: Bard Spells Known", True, False)], 37, 1, 16),
                    P("para", [("Spells Known Level 0 1st", True, False), (" 4 2 ", False, False),
                               ("Suggestion (Sp)", False, True), (": A bard can suggest.", False, False)], 37, 1)]
    split_blocks = core_rulebook_table_heads(table_blocks)
    eq([b.plain() for b in split_blocks], ["Suggestion (Sp): A bard can suggest."],
       "CRB table-plus-italic head is split before comparison")
    feat_blocks = [P("para", [("A rogue gains a feat. ", False, False),
                               ("Master Strike (Ex)", False, True), (": A class feature.", False, False)], 68, 1)]
    feat_split = core_rulebook_table_heads(feat_blocks)
    eq([b.plain() for b in feat_split], ["A rogue gains a feat. ", "Master Strike (Ex): A class feature."],
       "CRB Master Strike terminates the Feat option span")
    EXTRA_NAMES[:] = old_extra
    eq(clean_acg_print("ref/exploit/greater-spell-resistance", "the [spell resistance](ref/spell/spell-resistance) exploit"),
       "the [spell resistance](ref/exploit/spell-resistance) exploit", "the printed spell resistance exploit links to the option")
    eq(clean_acg_print("ref/exploit/resistance-drain", "the [spell resistance](ref/spell/spell-resistance) exploit"),
       "the [spell resistance](ref/exploit/spell-resistance) exploit", "Resistance Drain links the named exploit")
    eq(clean_acg_print("ref/exploit/see-magic", "First sentence.\n\nSecond sentence."), "First sentence. Second sentence.",
       "ACG art-wrapped power paragraphs rejoin")
    with tempfile.TemporaryDirectory() as temp:
        old_root, old_targets = CORPUS_ROOT, dict(GROUP_OF_TARGET)
        CORPUS_ROOT = Path(temp)
        GROUP_OF_TARGET.clear()
        target = Path(temp) / "entries" / "talent" / "test-option.md"
        target.parent.mkdir(parents=True)
        target.write_text('+++\nid = "ref/talent/test-option"\n[fields]\nkind = "class_option"\ngroup = "rogue-talent"\n+++\n', encoding="utf-8")
        eq(option_link_kind_mismatches("core-rulebook", "A rogue selects [test option](ref/talent/test-option) hex."),
           [("test option", "ref/talent/test-option", "rogue-talent", "hex")], "Core Rulebook link-kind check catches a wrong option noun")
        eq(option_link_kind_mismatches("core-rulebook", "A rogue selects [test option](ref/talent/test-option) talent."), [],
           "Core Rulebook link-kind check keeps the matching option kind")
        eq(option_link_kind_mismatches("pathfinder-unchained", "A rogue selects [test option](ref/talent/test-option) hex."),
           [("test option", "ref/talent/test-option", "rogue-talent", "hex")],
           "Pathfinder Unchained link-kind check catches a wrong option noun")
        eq(option_link_kind_mismatches("pathfinder-unchained", "A rogue selects [test option](ref/talent/test-option) talent."), [],
           "Pathfinder Unchained link-kind check keeps the matching option kind")
        eq(option_link_kind_mismatches("advanced-players-guide", "A rogue selects [test option](ref/talent/test-option) hex."), [],
           "the Core Rulebook link check stays book-gated")
        CORPUS_ROOT = old_root
        GROUP_OF_TARGET.clear()
        GROUP_OF_TARGET.update(old_targets)
    DECISIONS.clear()
    DECISIONS[("ref/x/y", "z")] = ("hold", "an errata check")
    DECISIONS[("ref/x/y", "w")] = ("print", "settled")
    eq((DECISIONS[("ref/x/y", "z")][0], DECISIONS[("ref/x/y", "w")][0]), ("hold", "print"), "a decision is a hold or print")
    eq(print_decision_resolves(("print", "printed tag"), "hold", "hold", [], False), True,
       "ruling 63: an explicit print decision can use the printed tag")
    eq(print_decision_resolves(("print", "printed tag"), "hold", "draft", [], False), True,
       "ruling 63: a tag-only hold can settle an otherwise matching draft")
    eq(print_decision_resolves(("print", "printed tag"), "hold", "hold", [], True), False,
       "a print decision cannot clear an independent hard blocker")
    eq(print_decision_resolves(("print", "printed tag"), "hold", "hold", ["number difference"], False), False,
       "a print decision cannot clear a number difference")
    env_decision = ("print", "Ultimate Intrigue p. 14: progression values agree under ruling 8")
    env_sentence = "At 5th, 10th, 15th, and 20th levels, the vigilante can select an additional type of terrain."
    env_lost = "At and 20th levels, the vigilante can select an additional type of terrain."
    eq(ruling8_progression_decision("ultimate-intrigue", "ref/vigtalent/environmental-weapon", "environment-weapon", env_decision, [env_lost], env_sentence), True,
       "Ultimate Intrigue p. 14: ruling 8 settles the reviewed Repeat progression")
    eq(ruling8_progression_decision("ultimate-intrigue", "ref/vigtalent/environmental-weapon", "environment-weapon", env_decision, [env_lost.replace("20th", "19th")], env_sentence), False,
       "ruling 8 decision does not clear a changed progression level")
    eq(ruling8_progression_decision("ultimate-intrigue", "ref/vigtalent/environmental-weapon", "environment-weapon", env_decision, [env_lost], env_sentence.replace("20th", "19th")), False,
       "ruling 8 decision does not clear when the printed sentence changed")
    eq(ruling8_progression_decision("ultimate-magic", "ref/vigtalent/environmental-weapon", "environment-weapon", env_decision, [env_lost], env_sentence), False,
       "the Ultimate Intrigue progression decision does not affect another book")
    gate_decision = ("print", "Ruling 8: the printed and imported level gates have the same threshold.")
    astounding_print, astounding_import = RULE_8_LEVEL_GATES[("ref/trick/astounding-avoidance", "astounding-avoidance")]
    eq(ruling8_level_gate_decision("occult-adventures", "ref/trick/astounding-avoidance", "astounding-avoidance",
                                   gate_decision, [astounding_print], astounding_print, astounding_import), True,
       "ruling 8 settles the reviewed 12th-level wording with the same threshold")
    eq(ruling8_level_gate_decision("occult-adventures", "ref/trick/astounding-avoidance", "astounding-avoidance",
                                   gate_decision, [astounding_print], astounding_print.replace("12th", "13th"), astounding_import), False,
       "the ruling-8 level-gate check rejects a changed printed threshold")
    eq(ruling8_level_gate_decision("ultimate-magic", "ref/trick/astounding-avoidance", "astounding-avoidance",
                                   gate_decision, [astounding_print], astounding_print, astounding_import), False,
       "the Occult Adventures level-gate decision does not affect another book")
    DECISIONS.clear()
    eq(print_match_title("pathfinder-unchained", "ref/talent/ledge-walker-unchained-rogue", "Ledge Walker (Unchained Rogue)"),
       "Ledge Walker", "Unchained rogue talent matching drops its corpus-only suffix")
    eq(print_match_title("pathfinder-unchained", "ref/talent/ledge-walker-unchained-rogue", "Ledge Walker (Unchained Rogue) (Ex)"),
       "Ledge Walker (Ex)", "Unchained rogue talent matching preserves the printed ability tag")
    eq(print_match_title("advanced-players-guide", "ref/talent/ledge-walker-unchained-rogue", "Ledge Walker (Unchained Rogue)"),
       "Ledge Walker (Unchained Rogue)", "talent title normalization stays Pathfinder Unchained-gated")
    eq(print_match_body("pathfinder-unchained", "ref/talent/ledge-walker-unchained-rogue", "**Ledge Walker (Unchained Rogue) (Ex)**"),
       "**Ledge Walker (Ex)**", "Unchained rogue talent labels match their printed heads")
    eq(print_match_body("core-rulebook", "ref/talent/ledge-walker-unchained-rogue", "**Ledge Walker (Unchained Rogue) (Ex)**"),
       "**Ledge Walker (Unchained Rogue) (Ex)**", "talent label normalization stays Pathfinder Unchained-gated")
    eq((title_as_head(fp.Para("title", [("Table 2\u20139: Eidolon Base Statistics", True, False)], 59, 0, 18)).runs[0][1],
        title_as_head(fp.Para("title", [("2-Point Evolutions", True, False)], 61, 0, 18)).runs[0][1]), (False, True),
       "ruling 62: the title of a table stays in the text of the power, a section heading ends it")
    cls = type("C", (), {"body": "\n### Class Features\n\n#### Alchemy (Su) {#alchemy}\n\nAt 1st level, an alchemist.\n\n#### Swift Alchemy (ex)\n\nAt 4th level.\n", "book": "x", "page": "1"})()
    eq([(q.name, q.anchor, q.head_level, q.section) for q in power_records(cls, "class")],
       [("Alchemy (Su)", "alchemy", 4, "Class Features"), ("Swift Alchemy (ex)", "swift-alchemy", 4, "Class Features")], "the powers of a base class are its #### heads, with their keys")
    eq([(q.name, q.head_level) for q in power_records(type("S", (), {"body": "\n**Animal Fury (Ex)**\n\n**Ability:** A bite attack.\n", "book": "x", "page": "1"})(), "class_option")], [("Animal Fury (Ex)", 0)], "the powers of a class option are its import names")
    eq(power_records(cls, "none"), [], "a rule entry has no power of its own")
    mrows = [{"shape": "section", "anchor": "opening", "feature": "(opening)", "level": ""}, {"shape": "section", "anchor": "edicts", "feature": "Edicts", "level": ""},
             {"shape": "multi", "anchor": "calling", "feature": "Calling (Ex)", "level": "2"}, {"shape": "multi", "anchor": "retribution", "feature": "Retribution (Ex)", "level": ""}]
    mprops = {("ref/order/x", "opening"): "Cavaliers who join.", ("ref/order/x", "edicts"): "Protect the faith.", ("ref/order/x", "calling"): "At 2nd level, a prayer.",
              ("ref/order/x", "retribution"): "Once a day."}
    mbody, mfeats = convert_multi("ref/order/x", mrows, mprops)
    eq(mbody, "\nCavaliers who join.\n\n**Edicts:** Protect the faith.\n\n## Calling (Ex) {#calling}\n\nAt 2nd level, a prayer.\n\n## Retribution (Ex) {#retribution}\n\nOnce a day.\n",
       "ruling 64: a multi-power body is the opening, the sections as run-in paragraphs and the powers as heads, in print order")
    eq(mfeats, [("calling", 2), ("retribution", None)], "features list the powers only, with a level when print gives one")
    kb, kf = convert_multi("ref/order/x", mrows, mprops, {"sec-edicts", "sec-retribution"}, {"edicts": 3})
    eq(("### Edicts\n\nProtect the faith." in kb, "**Edicts:**" in kb, "## Retribution (Ex) {#sec-retribution}" in kb, kf[-1]), (True, False, True, ("sec-retribution", None)),
       "ruling 64: a section that was a heading stays that heading, so its key does not move; a power that had one keeps its key")
    eq(heading_keys("\n### Edicts\n\nx\n\n### Retribution\n") <= heading_keys(kb), True, "ruling 64: no heading key of the import moves")
    vrows = mrows + [{"shape": "multi", "anchor": "envenom", "feature": "Envenom (Su)", "level": "3", "book": "ultimate-magic"},
                     {"shape": "variant", "anchor": "envenomed", "feature": "Envenomed", "level": "", "book": "ultimate-magic"}]
    vprops = {**mprops, ("ref/order/x", "envenom"): "At 3rd level, a lick.", ("ref/order/x", "envenomed"): "Print's variant.\n\n**Envenom (Su):** At 3rd level, a lick."}
    for r in vrows[:4]:
        r["book"] = "advanced-players-guide"
    vb, vf = convert_multi("ref/order/x", vrows, vprops, set(), {}, "advanced-players-guide")
    eq(("## Envenomed {#envenomed}" in vb, "## Envenom (Su)" in vb, [a for a, _ in vf]), (True, False, ["calling", "retribution"]),
       "ruling 65: a variant of another book is its own unlisted section, its powers are not written twice and not listed")
    eq(headings_as_names("\n### Order Abilities\n\nAn order.\n\n## Done {#done}\n"), "\n**Order Abilities**\n\nAn order.\n\n**Done**\n", "a heading is a bold name, the lines around it stay")
    eq(old_heading_levels("\n### Bloodline Powers\n\n## Done {#done}\n"), {"bloodline-powers": 3}, "the headings of an import without a key")
    class EE:
        body = "\n**Edicts**\n"
    def sect(head, text, notes, status="print"):
        return {"span": "", "head": head, "anchor": fp.anchor_of(head), "status": status, "notes": notes, "print": text}
    fake = {"opening": [], "rows": [sect("Class Skill", "Swim.", ["head printed, not in the import: added from print"]),
                                    sect("Will", "+2 +3", ["head printed, not in the import: added from print"]),
                                    sect("FoCused arCane sChools", "Fire.", []),
                                    sect("Bonus Spells", "- a\n- b", []),
                                    sect("Edicts", "Protect.", [])]}
    got = {r["feature"]: r["status"] for r in add_sections(EE, [], fake, [], [], {}, {"entry": "x", "shape": "multi", "page": "1", "note": ""}, "b", [], Counter(), [])}
    levels = ("1st", "4th", "6th", "8th", "10th", "12th", "14th", "16th", "18th")
    names = ["clairaudience/clairvoyance", "greater arcane sight"] + [f"spell {i}" for i in range(7)]
    targets = ["clairaudience-clairvoyance", "arcane-sight-greater"] + [f"spell-{i}" for i in range(7)]
    source = "### Bonus Spells\n\n" + "\n\n".join(f"**{lv} Level**\n\n**Details:** [{n}](ref/spell/{t})" for lv, n, t in zip(levels, names, targets))
    printed = ", ".join(f"_{n}_ ({lv})" for lv, n in zip(levels, names)) + "."
    expected = ", ".join(f"_[{n}](ref/spell/{t})_ ({lv})" for lv, n, t in zip(levels, names, targets)) + "."
    eq(discipline_bonus_spells(source, printed), expected, "discipline spells preserve slash names and inverted targets")
    eq(discipline_bonus_spells(source, printed.replace("(4th)", "(6th)")), None, "wrong discipline spell level holds")
    eq(discipline_bonus_spells(source, printed.replace("_ (4th)", "_ (self only) (4th)")), None, "wrong spell qualifier holds")
    eq(got, {"Class Skill": "print", "Will": "hold", "FoCused arCane sChools": "hold", "Bonus Spells": "hold", "Edicts": "print"},
       "a print-only section settles only when its label is on the short list; an OCR-cased label and a list-first section hold")
    eq(sorted(r["status"] for r in add_sections(type("E4", (), {"body": "\n### Revelations\n\nText.\n"}), [], {"opening": [], "rows": [sect("Edicts", "Protect.", [])]}, [], [], {},
                                                {"entry": "x", "shape": "multi", "page": "1", "note": ""}, "b", [], Counter(), [])), ["hold"],
       "a heading of the import that print has no row for holds, its key would move")
    ptxt = "A talent.\n\nThe table:\n\nDisguise Time\n\nMinor details only 1 full-round action\n\nDisguise as a different race 1 minute\n\nA tail."
    cbody = "\nA talent.\n\n|Disguise|Time|\n| --- | --- |\n|Minor details only|1 full-round action|\n|Disguise as a different race|1 minute|\n"
    eq(adopt_tables(ptxt, cbody), ("A talent.\n\nThe table:\n\n|Disguise|Time|\n| --- | --- |\n|Minor details only|1 full-round action|\n|Disguise as a different race|1 minute|\n\nA tail.", 1),
       "ruling 62: print's rows, cell by cell, are the table of the corpus")
    eq(adopt_tables("A talent. Disguise Time Minor details only 1 full-round action Disguise as a different race 1 minute", cbody)[0],
       "A talent.\n\n|Disguise|Time|\n| --- | --- |\n|Minor details only|1 full-round action|\n|Disguise as a different race|1 minute|", "ruling 62: the rows run together as one paragraph are the table")
    eq(adopt_tables(ptxt.replace("1 minute", "2 minutes"), cbody)[1], 0, "ruling 62: a row that differs is no table")
    # the fences of the re-check: sections meet the guard in compare, a variant is not another option, an empty `theirs` is no proof, the second source ends
    import types
    VE = types.SimpleNamespace(title="Aquatic", id="ref/sorcbloodline/aquatic")
    vb = [P("title", [("Seaborn", True, False)], 72, 1, 18), P("para", [("Water Blast (Sp)", True, False), (": A bolt of water.", False, False)], 72, 1),
          P("title", [("Sage", True, False)], 72, 1, 18), P("para", [("Dull (Su)", True, False), (": Dull.", False, False)], 72, 1)]
    bk2 = types.SimpleNamespace(vocab=set())
    miss = [fp.ImportFeature("Water Blast (Sp)")]
    STOP_TITLES.clear()
    got = variant_section(vb, bk2, VE, miss, ["Water Blast (Sp)"])
    eq((got[0], got[3], got[4]), ("Seaborn", 72, True), "ruling 65: the variant is the title whose section holds the power; the page is the printed one; another title ends it")
    vb_title = [P("title", [("Qadira: Mage Of The Veil", True, False)], 72, 1, 18), P("para", [("Water Blast (Sp)", True, False), (": A bolt of water.", False, False)], 72, 1)]
    eq(variant_section(vb_title, bk2, VE, miss, ["Water Blast (Sp)"])[0], "Qadira: Mage of the Veil", "variant title casing follows printed style for 'of'")
    vb_drop = [P("title", [("S", True, False)], 15, 1, 18), P("para", [("hahzada You are descended from noble marids.", False, False)], 15, 1),
               P("para", [("Bloodline Arcana", True, False), (": Swim speed.", False, False)], 15, 1)]
    got_drop = variant_section(vb_drop, bk2, VE, [fp.ImportFeature("Replacement Bloodline Arcana")], ["Bloodline Arcana"])
    eq((got_drop[0], got_drop[1].splitlines()[0]), ("Shahzada", "You are descended from noble marids."), "a drop-cap split of a variant title rejoins the title and leaves prose (#387)")
    eq(variant_section(vb[:2], bk2, VE, miss, ["Water Blast (Sp)"])[4], False, "a variant section with no end title says so")
    STOP_TITLES.update({"seaborn"})
    eq(variant_section(vb, bk2, VE, miss, ["Water Blast (Sp)"]), None, "a title that is another option of the corpus is no variant")
    STOP_TITLES.clear()
    eq(add_sections.__defaults__ is not None, True, "add_sections takes the variants")
    cutsec = {"opening": ["Cavaliers who join. For 1"], "rows": [sect("Edicts", "Protect the faith. And", [])]}
    got2 = add_sections(EE, [], cutsec, [], [], {}, {"entry": "x", "shape": "multi", "page": "1", "note": ""}, "b", [], Counter(), [])
    eq([(r["feature"], r["status"]) for r in got2], [("(opening)", "hold"), ("Edicts", "hold")], "the completeness guard holds a cut opening and a cut section in compare")
    vr = [{"shape": "multi", "book": "ultimate-magic", "status": "print", "print": "At 3rd level, a lick.", "feature": "Envenom (Su)", "anchor": "envenom", "level": ""}]
    vv = [("ultimate-magic", "71", ("Envenomed", "Print's variant.\n\n**Envenom (Su):** At 3rd level, a lick.", {}, 71, True))]
    sec0 = lambda rows, v: [r for r in add_sections(EE, rows, {"opening": [], "rows": []}, [], [("Envenom (Su)", "s1")] if rows else [], {}, {"entry": "x", "shape": "multi", "page": "1", "note": ""}, "b", [], Counter(), v) if r["shape"] == "variant"]
    eq(sec0(vr, vv)[0]["status"], "hold", "ruling 65: a variant is held while the switch is off")
    globals()["VARIANTS_ON"] = True
    eq((sec0(vr, vv)[0]["status"], sec0([], vv)[0]["status"]), ("print", "hold"), "ruling 65: with the switch on a variant that holds its power settles; one that holds none does not (not vacuous)")
    globals()["VARIANTS_ON"] = False
    # ruling 66 (the Core Rulebook multi-power batch): the reader pieces, each with a near miss
    eq((source_pages("88"), source_pages("88, 97"), source_pages("146-147")), ([88], [], []), "ruling 66: a page list is read only with --variants")
    globals()["VARIANTS_ON"] = True
    eq((source_pages("88, 97"), source_pages("146-147"), source_pages("86, 90, 92"), source_pages("88 and 97"), source_pages("88, x"), source_pages("")), ([88, 97], [146], [86, 90, 92], [], [], []),
       "ruling 66: a page list is one window per page; a range is the window of its first page; anything else none (near misses)")
    eq((slug_match("extradimension-school", "extradimension-school-focused-arcane-school"), slug_match("air", "airship"), slug_match("", "air"), slug_match("cloud-subdomain", "cloudy-subdomain")),
       (True, False, False, False), "ruling 66: an import heading and its longer printed title name one section; a mere prefix of a word does not")
    tb = "\n### Cloud Subdomain\n\n**Replaces:** The electricity resistance power of the Air domain\n\n### Wind Subdomain\n\n**Replaces:** The lightning arc power of the Air domain\n"
    eq(trade_rows_outside(tb, [("Cloud Subdomain", "x"), ("Wind Subdomain", "y")]), False, "ruling 66: a trade row under the heading of a variant that print sets is no trade")
    eq(trade_rows_outside(tb, [("Cloud Subdomain", "x")]), True, "ruling 66: a trade row of a variant that print does not set stays a hold (near miss)")
    eq(trade_rows_outside("\n### Cloudy Subdomain\n\n**Replaces:** The lightning arc power of the Air domain\n", [("Cloud Subdomain", "x")]), True, "ruling 66: a heading with a similar key covers nothing (near miss)")
    eq(trade_rows_outside("\n### Bloodline Powers\n\n**Replaces:** Acidic ray\n", [("Warped", "Warp Touch replaces the acidic ray bloodline power.")]), False,
       "ruling 66: a trade row under a flat second heading is covered when the variant's printed text names what it replaces")
    eq(trade_rows_outside("\n### Bloodline Powers\n\n**Replaces:** Acidic ray\n", [("Warped", "Warp Touch is a power.")]), True, "ruling 66: and not when it does not (near miss)")
    eq(tidy_print("1st\u2014 _shocking grasp,_ 2nd\u2014_flame blade_ (x), a 30- foot aura, **Replacement:**\n\n**Domain Spells:** 1st\u2014x"),
       "1st\u2014_shocking grasp_, 2nd\u2014_flame blade_ (x), a 30-foot aura, **Replacement Domain Spells:** 1st\u2014x", "ruling 66: the typesetting of a spell list, a line-end hyphen and a split label")
    eq(tidy_print("see _Table_, 3-foot and 12 - 4 and the 2nd level"), "see _Table_, 3-foot and 12 - 4 and the 2nd level", "ruling 66: the tidy leaves a sentence alone that has none of these marks (near miss)")
    eq((paragraph_complete("**Associated Domain:** Weather"), paragraph_complete("**Replacement Domain Spells:** 1st\u2014x, 8th\u2014y"), paragraph_complete("**Prerequisite:** The cleric must"), paragraph_complete("**Domain Spells:** see")),
       (True, True, False, False), "ruling 66: print sets an associated-domain line and a spell list with no full stop; a cut sentence is still cut (near misses)")
    Pn = fp.Para
    tab = [Pn("para", [("Resistance (Ex)", True, False), (": At 11th level, this", False, False)], 79, 1),
           Pn("title", [("Table 3\u201316: Wizard", False, False)], 80, 0, 23),
           Pn("para", [("Level Bonus Save 19th +9/+4 +6 +6 +11  20th +10/+5 +6 +6 +12 Bonus feat ", False, False), ("resistance increases to 10.", False, False)], 80, 0),
           Pn("para", [("Protective Ward (Su)", True, False), (": You create a field.", False, False)], 80, 0)]
    tcl = core_rulebook_class_tables(tab)
    eq([q.plain() for q in tcl], ["Resistance (Ex): At 11th level, this resistance increases to 10.", "Protective Ward (Su): You create a field."],
       "ruling 66: a class table the text layer sets inside a sentence is dropped and the sentence is joined again")
    eq(len(core_rulebook_class_tables([Pn("para", [("Domain Spells: 1st\u2014bless, 2nd\u2014shield other, 3rd\u2014prayer, 4th\u2014heroism", False, False)], 42, 0)])), 1,
       "ruling 66: a paragraph of ordinals that is no table stays (near miss)")
    eq(text_after_cells("4 4 4 4 4 4 4 4 4 4 to permanent."), " to permanent.", "ruling 66: the tail of a row of cells")
    eq(text_after_cells("3 stones and 4 coins"), None, "ruling 66: a sentence with a few numbers is no table row (near miss)")
    globals()["VARIANTS_ON"] = False
    eq(anchor_section([Pn("title", [("Air Domain", True, False)], 41, 0, 18), Pn("para", [("Deities: x.", False, False)], 41, 0)], "Air", kind="domain"), None, "ruling 66: a domain title is read only with --variants (no drift for the other books)")
    globals()["VARIANTS_ON"] = True
    eq(anchor_section([Pn("title", [("Air Domain", True, False)], 41, 0, 18), Pn("para", [("Deities: x.", False, False)], 41, 0)], "Air", kind="domain")[1], False, "ruling 66: with --variants \"Air Domain\" is the title of Air")
    eq((counts_for_duplicate_check({"shape": "section", "status": "print", "note": ""}), counts_for_duplicate_check({"shape": "variant", "status": "print", "note": ""}),
        counts_for_duplicate_check({"shape": "multi", "status": "print", "note": "printed in divine-anthology p. 24"}), counts_for_duplicate_check({"shape": "multi", "status": "print", "note": ""})),
       (False, False, False, True), "ruling 66: two domains may print one subdomain or one deity line; two options with one printed power are still a claim")
    globals()["VARIANTS_ON"] = False
    eq(counts_for_duplicate_check({"shape": "section", "status": "print", "note": ""}), True, "ruling 66: with the switch off the check is what it was")
    with tempfile.TemporaryDirectory() as td:
        tp = Path(td) / "x.md"
        tp.write_text("old")
        write_atomic(tp, "new")
        eq((tp.read_text(), sorted(x.name for x in Path(td).iterdir())), ("new", ["x.md"]), "an atomic write leaves the new file and no temp file")
    # ruling 63 (review of #374): the tag is print's; a tag that print and the import both state must agree
    eq([ability_tag_pair(n, h) for n, h in (("Blinding Bomb", "Blinding Bomb (Su)"), ("Blinding Bomb (Su)", "Blinding Bomb (Su)"),
                                            ("Agony (Su)", "Agony (Ex)"), ("Agony (Su)", "Agony"), ("Plain", "Plain"))],
       [("Su", False), ("Su", False), ("Ex", True), ("Su", False), ("", False)],
       "the ability tag comes from print's head, and a disagreement holds")
    # the title of a multi-power option may carry its kind in a parenthesis (§ review of #374): only its own kind matches
    school = [P("title", [("METAL (ELEMENTAL SCHOOL)", True, False)], 87, 0, 18), P("para", [("Metal Magic: Add spells.", True, False)], 87, 0),
              P("title", [("WOOD", True, False)], 87, 1, 18), P("para", [("Wood Magic: Add spells.", True, False)], 87, 1)]
    # a class option that cites no page: its head is looked for in the whole book (one hit only)
    _pg = fp.Book({"30": 13}, {1: [(120, 108, 30, "<b>Acid Jet (Su)</b>: A jet of acid.", 300),
                                     (200, 108, 30, "<b>Arcane Barrier (Su)</b>: A barrier.", 300)]}, {1: 13}, set())
    _pg2 = fp.Book({"30": 13}, {1: [(100, 120, 30, "<b>Acid Jet (Su)</b>: A jet.", 300), (200, 120, 30, "<b>Familiar (Ex)</b>: A familiar.", 300)],
                                 2: [(100, 120, 30, "<b>Acid Jet (Su)</b>: Again.", 300), (200, 120, 30, "<b>Flame Arc (Su)</b>: A flame.", 300)]}, {1: 9, 2: 13}, set())
    _e = type("E", (), {"title": "Acid Jet", "id": "ref/exploit/acid-jet"})()
    PAGE_SEARCH["blocks"] = None
    eq(printed_page(_e, _pg), 13, "a head printed once gives its page")
    PAGE_SEARCH["blocks"] = None
    FAMILY_OF_TITLE.clear()
    eq(printed_page(_e, _pg2), None, "a head printed twice gives none when no neighbour names its list")
    FAMILY_OF_TITLE.update({"flamearc": "exploit", "familiar": "arcana"})
    eq(printed_page(_e, _pg2), 13, "the neighbouring head of the same family points to the list")
    PAGE_SEARCH["blocks"] = None
    eq(printed_page(type("E", (), {"title": "No Such", "id": "ref/exploit/x"})(), _pg), None, "a head printed nowhere gives none")
    PAGE_SEARCH["blocks"] = None
    STOP_TITLES.clear()
    STOP_TITLES.update({"metal", "wood"})
    eq(anchor_section(school, "Metal", kind="school")[1], True, "a printed title with its own kind in a parenthesis anchors the window")
    eq([q.plain()[:4] for q in anchor_section(school, "Metal", kind="school")[0]], ["Meta"], "and the window starts after it")
    eq(anchor_section(school, "Metal", kind="domain"), None, "(ELEMENTAL SCHOOL) is no title of a domain entry")
    fire = [P("title", [("FIRE (SUBDOMAIN)", True, False)], 90, 0, 18), P("para", [("Fire Domain: A rule.", True, False)], 90, 0)]
    eq(anchor_section(fire, "Fire", kind="domain"), None, "FIRE (SUBDOMAIN) is no title of the entry Fire of a domain")
    # the intro sentence of a marked head comes from the book's own intro, by the family it names
    ib = fp.Book({"30": 13, "40": 40}, {1: [(200, 108, 40, "DISCOVERIES", 100),
                              (240, 108, 30, "The following new discoveries can be taken by any alchemist who meets the prerequisites. Discoveries that modify bombs and are marked with a single asterisk (*) do not stack. Only one such discovery can be applied to an individual bomb.", 320),
                              (300, 108, 40, "Slayer", 100),
                              (320, 108, 30, "Talents marked with an asterisk add effects to a slayer's sneak attack. Only one of these talents can be applied to an individual attack.", 320)]}, {1: 15}, set())
    eq(IntroMarkMap(ib).by_family.get("discovery"), ("Discoveries that modify bombs and are marked with a single asterisk (*) do not stack. Only one such discovery can be applied to an individual bomb.", 15),
       "the intro sentence of a marked family is read from the book")
    eq(IntroMarkMap(ib).by_family.get("slayertalent"), ("Talents marked with an asterisk add effects to a slayer's sneak attack. Only one of these talents can be applied to an individual attack.", 15),
       "each family takes the intro that names it")
    nointro = fp.Book({"30": 13}, {1: [(200, 108, 30, "Plain text without a mark.", 300)]}, {1: 4}, set())
    eq(IntroMarkMap(nointro).by_family, {}, "a book with no such intro gives no sentence (near miss: a paragraph with no mark)")
    # the intro sentence of a marked head comes from the book's own intro (a fake page: the paragraph that names the mark)
    ib = fp.Book({"30": 13, "40": 40}, {1: [(200, 108, 30, "DISCOVERIES", 100), (240, 108, 30, "The following new discoveries can be taken by any alchemist who meets the prerequisites. "
                               "Discoveries that modify bombs and are marked with a single asterisk (*) do not stack. Only one such discovery can be "
                               "applied to an individual bomb.", 320),
                              (300, 108, 40, "Alchemical Simulacrum (Su)", 200)]}, {1: 15}, set())
    eq(IntroMarkMap(ib, "Discoveries that modify bombs and are marked with a single asterisk", "stack").text, "Discoveries that modify bombs and are marked with a single asterisk (*) do not stack. Only one such discovery can be applied to an individual bomb.",
       "the intro sentence of a marked group is read from the book")
    eq(IntroMarkMap(ib, "Discoveries that modify bombs and are marked with a single asterisk", "stack").page, 15, "and its printed page")
    nointro = fp.Book({"30": 13}, {1: [(200, 108, 30, "Plain text without a mark.", 300)]}, {1: 4}, set())
    eq((IntroMarkMap(nointro, "marked with an asterisk", "sneak attack").text, IntroMarkMap(nointro, "marked with an asterisk", "sneak attack").page), ("", 0), "a book with no such intro gives no sentence (near miss: a paragraph with no mark)")
    two = fp.Book({"30": 13, "40": 40}, {1: [(120, 108, 30, "Discoveries marked with a single asterisk (*) first appear in this book.", 300),
                                              (200, 108, 40, "DISCOVERIES", 100),
                                              (240, 108, 30, "The following new discoveries can be taken by any alchemist who meets the prerequisites. Discoveries that modify bombs "
                                                             "and are marked with a single asterisk (*) do not stack. Only one such discovery can be applied to an individual bomb.", 320)]},
                  {1: 15}, set())
    eq((IntroMarkMap(two, "Discoveries that modify bombs and are marked with a single asterisk", "stack").text.startswith("Discoveries that modify bombs"), IntroMarkMap(two, "Discoveries that modify bombs and are marked with a single asterisk", "stack").page), (True, 15),
       "the rule sentence is preferred over the chapter's mention of the mark")
    intro_entry = "ref/invtalent/blinding-strike"
    intro_key = ("advanced-class-guide", "invtalent")
    intro_text = ("Investigator talents marked with an asterisk (*) add effects to an investigator’s studied combat or studied strike. "
                  "Only one of these talents can be applied to an individual attack, but the decision can be made when the damage is dealt.")
    previous_intro = INTRO_MARK_TEXT.get(intro_key)
    INTRO_MARK_TEXT[intro_key] = (intro_text, 32)
    MARKED_HEAD_ENTRIES.add(intro_entry)
    refreshed_row = {"entry": intro_entry, "page": "33", "note": "", "print_sha256": ""}
    refreshed = refresh_written_proposal(HERE.parent, "advanced-class-guide", refreshed_row,
                                         "Investigator talents marked with an asterisk (*) old text.\n\nThe strike text.")
    expected_intro = intro_text.replace("(*)", r"(\*)")
    eq(refreshed, expected_intro + "\n\nThe strike text.", "a written ACG row refresh keeps the current marked intro")
    eq((refreshed_row["page"], "opens with print's sentence about the mark" in refreshed_row["note"]),
       ("32-33", True), "a written marked intro refresh also retains its page and note")
    MARKED_HEAD_ENTRIES.remove(intro_entry)
    if previous_intro is None:
        del INTRO_MARK_TEXT[intro_key]
    else:
        INTRO_MARK_TEXT[intro_key] = previous_intro
    eq(clean_full_printed_head(" While  raging, the barbarian’s  breath weapon. "),
       "While raging, the barbarian's breath weapon.", "a full-head fallback receives normal spacing and apostrophe cleanup")
    uc_book = lambda text: fp.Book({"30": 13}, {1: [(200, 108, 30, text, 320)]}, {1: 14}, set())
    expected_intros = {
        "ninjatrick": "Tricks marked with an asterisk (*) add effects to a ninja's sneak attack. Only one of these tricks can be applied to an individual attack and the decision must be made before the attack is made.",
        "talent": "Talents marked with an asterisk (*) add effects to a rogue's sneak attack. Only one of these talents can be applied to an individual attack, and the decision must be made before the roll is made.",
        "discovery": "Discoveries that modify bombs and are marked with a single asterisk (*) do not stack. Only one such discovery can be applied to an individual bomb.",
    }
    for family, expected in expected_intros.items():
        marker, prefer = INTRO_MARK_SPECS["ultimate-combat"][family]
        discovered = IntroMarkMap(uc_book(expected), marker, prefer)
        eq(discovered.text, expected, f"Ultimate Combat {family} marked-head intro equals the printed text word for word")
    ui_sentence = ("A stalker vigilante can apply only one talent marked with an asterisk (*) to a given hidden strike, and only when that hidden strike is dealt against a foe that is unaware of the stalker vigilante’s presence (or who considers him an ally), unless otherwise noted.")
    ui_intro = fp.Book({"30": 13}, {1: [(200, 108, 30, ui_sentence, 300)]}, {1: 13}, set())
    ui_marker, ui_prefer = INTRO_MARK_SPECS["ultimate-intrigue"]["vigtalent"]
    eq((IntroMarkMap(ui_intro, ui_marker, ui_prefer).text, IntroMarkMap(ui_intro, ui_marker, ui_prefer).page),
       (ui_sentence, 13), "Ultimate Intrigue p. 13: the marked-talent intro is extracted word for word")
    ui_intro_key = ("ultimate-intrigue", "vigtalent")
    previous_ui_intro = INTRO_MARK_TEXT.get(ui_intro_key)
    INTRO_MARK_TEXT[ui_intro_key] = (ui_sentence, 13)
    eq(marked_head_intro("ultimate-intrigue", "ref/vigtalent/foe-collision"),
       ui_sentence.replace("(*)", r"(\*)").replace("’", "'"), "Ultimate Intrigue marked-talent intros use straight apostrophes")
    if previous_ui_intro is None:
        del INTRO_MARK_TEXT[ui_intro_key]
    else:
        INTRO_MARK_TEXT[ui_intro_key] = previous_ui_intro
    ui_near_miss = fp.Book({"30": 13}, {1: [(200, 108, 30, "An unmarked with an asterisk phrase is not a mark rule.", 300)]}, {1: 13}, set())
    eq((IntroMarkMap(ui_near_miss, ui_marker, ui_prefer).text, IntroMarkMap(ui_near_miss, ui_marker, ui_prefer).page),
       ("", 0), "the Ultimate Intrigue intro matcher rejects a near miss inside unmarked")
    STOP_TITLES.clear()
    STOP_TITLES.update({"aquatic", "boreal", "deepearth"})
    ab = [P("title", [("Aquatic", True, False)], 136, 0, 18), P("para", [("Dehydrating Touch (Sp)", True, False), (": A touch.", False, False)], 136, 0),
          P("title", [("Boreal", True, False)], 136, 1, 18), P("para", [("Freezing Bolt (Sp)", True, False), (": A bolt.", False, False)], 136, 1)]
    eq(([q.plain()[:8] for q in anchor_section(ab, "Aquatic")[0]], anchor_section(ab, "Aquatic")[1]), (["Dehydrat"], True), "item 3: the section of an entry ends at the title of the next class option")
    eq(anchor_section(ab[2:], "Boreal")[1], False, "a window with no end title reports it")
    eq(anchor_section(ab[:2], "Aquatic")[1], False, "the last option of the pages has no end")
    eq(anchor_section(ab, "Serpentine"), None, "item 3: a title that is not printed gives no window")
    eq([q.plain()[:6] for q in anchor_section(ab, "Boreal")[0]], ["Freezi"], "item 3: the window starts at the entry's own title")
    sfx = [P("title", [("Aquatic", True, False)], 136, 0, 18), P("para", [("Dehydrating Touch (Sp)", True, False), (": A touch.", False, False)], 136, 0),
           P("title", [("Boreal Bloodline", True, False)], 136, 1, 18), P("para", [("Freezing Bolt (Sp)", True, False), (": A bolt.", False, False)], 136, 1)]
    eq(anchor_section(sfx, "Aquatic"), ([sfx[1]], True), "a neighbour title with the suffix bloodline ends the window")
    bh = [sfx[0], sfx[1], P("para", [("Boreal Bloodline", True, False), (": Cold.", False, False)], 136, 1), sfx[3]]
    eq(anchor_section(bh, "Aquatic"), ([bh[1]], True), "a neighbour set as a bold head with the suffix ends the window")
    STOP_TITLES.add("dehydratingtouch")
    eq(anchor_section(ab[:1] + [P("para", [("Dehydrating Touch (Sp)", True, False), (": A touch.", False, False)], 136, 0)] + ab[2:], "Aquatic", {"dehydratingtouch"})[1], True, "an own power name is no neighbour")
    eq(anchor_section([ab[0], P("title", [("Dehydrating Touch", True, False)], 136, 0, 18)] + ab[2:], "Aquatic", {"dehydratingtouch"})[0][0].plain(), "Dehydrating Touch", "an own power name does not end the window (a title of another option with the name of a power)")
    STOP_TITLES.discard("dehydratingtouch")
    STOP_TITLES.clear()
    mr = [{"status": "print", "note": ""}, {"status": "draft", "note": "x"}]
    globals()["MULTI_FENCE"] = True
    eq([r["status"] for r in fence([dict(r) for r in mr], "multi")], ["hold", "hold"], "the fence holds every row of a multi-power entry")
    eq([r["status"] for r in fence([dict(r) for r in mr], "single")], ["print", "draft"], "the fence leaves a single power")
    eq(fence([dict(mr[0])], "multi")[0]["note"], "multi-power window not anchored yet", "the fence says why")
    globals()["MULTI_FENCE"] = False
    DECISIONS.clear()
    DECISIONS[("ref/x/multi", "power")] = ("hold", "multi-power: separate reviewed batch")
    md = apply_multi_decisions([{"anchor": "power", "status": "print", "note": "printed"}, {"anchor": "power", "status": "draft", "note": ""}], "ref/x/multi")
    eq([(x["status"], x["note"]) for x in md], [("hold", "printed; held by decision: multi-power: separate reviewed batch"),
                                                   ("hold", "held by decision: multi-power: separate reviewed batch")],
       "a multi-power hold applies to added rows with the same anchor")
    eq(apply_multi_decisions([{"anchor": "other", "status": "print", "note": ""}], "ref/x/multi")[0]["status"], "print",
       "a multi-power decision does not hold a different anchor")
    DECISIONS.clear()
    eq(HEADING_FAMILIES, {"evolution", "unchevolution"}, "evolution and Unchained evolution group-heading rules are enabled")
    eq(existing_unchained_evolution_intro("ref/unchevolution/ability-increase", "1-Point Evolutions: The following evolutions cost 1 point from the eidolon's evolution pool.\n\nPower."),
       "1-Point Evolutions: The following evolutions cost 1 point from the eidolon's evolution pool.", "written evolution refresh keeps its ruling 61 sentence")
    eq(existing_unchained_evolution_intro("ref/talent/ability", "1-Point Evolutions: The following evolutions cost 1 point from the eidolon's evolution pool.\n\nPower."),
       "", "evolution group intro preservation is family-scoped")
    # an import label row inside a power's span is part of the draft: print without it holds, print with it agrees (never dropped silently)
    inner = "**Gift (Su)**\n\n**Ability:** A gift of sight.\n\n**Details:** Gorum guards it.\n"
    _, ff = fp.parse_import(inner, set())
    dd = fp.build_draft(ff[0])
    eq((fp.compare_feature(dd, "A gift of sight.", set(), set()).status, fp.compare_feature(dd, "A gift of sight. Gorum guards it.", set(), set()).status), ("hold", "draft"),
       "a label row inside a power's span holds when print lacks it")
    eq([paragraph_complete(x) for x in ("A cry. For 1", "A cry that all allies hear.", "He said \u201cyes.\u201d", "A bonus (see text.)", "It grants _haste._", "It uses [fireball](ref/spell/fireball).",
                                        "The following:", "- one\n- two", "| a | b |", "1. one", "A cry,")],
       [False, True, True, True, True, True, True, True, True, True, False], "the completeness guard: a cut paragraph, a closing quote or parenthesis, a link at the end, a list, a table row")
    eq((incomplete_paragraph("A whole.\n\nCut here"), incomplete_paragraph("A whole.\n\nAnother whole.")), ("Cut here", ""), "the guard names the end of the paragraph that is cut")
    single = "\n**Animal Fury (Ex)**\n\n**Ability:** A bite attack.\n\n**Special:** A grapple.\n"
    multi = ("\n**Deities**\n\n**Details:** Gorum.\n\n### Revelations\n\nAn oracle can choose from the following.\n\n"
             "**Battlecry (Ex)**\n\n**Standard:** A cry.\n\n**Usage:** 1 time/day\n\n**At 10th level,** more.\n\n"
             "**Clarity (Ex)**\n\n**Immediate:** A reroll.\n")
    none = "\nA kinetic talent prints a stat line.\n\nBurn: 1\n"
    eq(shape_of(single), ("single", 1), "a single-power option")
    eq(shape_of(multi), ("multi", 2), "a multi-power option under a section")
    eq(shape_of(none), ("none", 0), "an option without import rows")
    eq(shape_of("\n## Battlecry (Ex) {#battlecry}\n\nAt 1st level, a cry.\n")[0], "none", "a converted entry has no import row")

    def sha(body, i):
        blocks = rw.parse_blocks(body.split("\n"))
        c = rw.candidates(blocks, True)[i]
        return rw.span_sha(blocks[c.start:c.end])

    class E:                              # the fields `convert_body` reads
        body = single
    tabbody = "\n**Gift (Ex)**\n\n**Ability:** A gift.\n\n|A|B|\n| --- | --- |\n|1|2|\n"
    class ET:
        body = tabbody
    tb, _ = convert_body(ET, {sha(tabbody, 0): "A gift.\n\n|A|B|\n| --- | --- |\n|1|2|"}, {}, {})
    eq(tb.count("|A|B|"), 1, "ruling 62: a table that the written text holds is not kept twice")
    body, feats = convert_body(E, {sha(single, 0): "At 1st level, a bite."}, {}, {})
    eq(body.strip(), "At 1st level, a bite.", "a single-power body is the printed paragraphs, no head, no features")
    eq(feats, [], "a single-power option gets no `features`")
    duplicate = "- **Blast Lock:** The gunslinger makes an attack roll against a lock with enough detail to cross the threshold and be an exact duplicate of the text that print supplies."
    printed = "_Blast Lock_: The gunslinger makes an attack roll against a lock with enough detail to cross the threshold and be an exact duplicate of the text that print supplies."
    eq(duplicate_print_block(duplicate, prose_key(printed)), True, "a single-power writer drops a duplicated imported list item")
    eq((duplicate_print_block("a" * 79, "a" * 100), duplicate_print_block("b" * 80, "a" * 100)),
       (False, False), "duplicate imported blocks need 80 characters and must occur in print")
    eq((written_tag_error("ref/x/y", "Su", "Su"), written_tag_error("ref/x/y", "Su", "")),
       (None, "ref/x/y: ability_type '' differs from the printed tag 'Su'"), "run_check requires exact printed ability_tag equality")
    E.body = multi
    texts = {sha(multi, 0): "A cry that all allies hear.", sha(multi, 1): "At 7th level, a reroll."}
    levels = {sha(multi, 0): None, sha(multi, 1): 7}
    anchors = {sha(multi, 0): "battlecry", sha(multi, 1): "clarity"}
    body, feats = convert_body(E, texts, levels, anchors)
    eq("#### Battlecry (Ex) {#battlecry}" in body and "#### Clarity (Ex) {#clarity}" in body, True, "heads are one level below the section heading")
    eq(feats, [("battlecry", None), ("clarity", 7)], "the features of a multi-power option, with a level only when print gives it")
    eq("**Deities**" in body and "### Revelations" in body, True, "the blocks that are no power stay")
    eq(rw.entry_in_scope(body.split("\n")), False, "a converted body has no import row")
    front = 'id = "ref/mystery/battle"\n[fields]\nkind = "class_option"\ngroup = "oracle-mystery"\n'
    eq(features_front(front, feats).split("\n")[4:8], ["features = [", '  { anchor = "battlecry" },', '  { anchor = "clarity", level = 7 },', "]"],
       "`features` follow `group`")
    rows = [{"entry": "ref/x/a", "verdict": "agree", "status": "draft", "note": ""}, {"entry": "ref/x/b", "verdict": "hold", "status": "hold", "note": "resolution of #537: Book p. 1"}]
    out = report(rows, {"single": 2, "multi": 0, "none": 1, "none_by_family": Counter({"talent": 1})})
    eq("entries with a hold: 1 of 2" in out and "reach these powers: 1" in out and "talent 1" in out, True, "the report counts holds, resolutions and the options without import rows")
    eq(level_of("At 7th level, a reroll."), 7, "the level of a printed lead")
    eq(level_of("Once per day, a reroll."), None, "no printed lead, no level")
    # ruling 63, the ledger, the shape path, the heading levels
    eq([ability_tag_of(n) for n in ("Agony (Su)", "Foo (Ex or Sp)", "Bar (Su, Sp)", "Plain", "Note (see text)")], ["Su", "Ex or Sp", "Su, Sp", "", ""], "the printed ability tag")
    eq(with_ability_type('id = "x"\n[fields]\nkind = "class_option"\ngroup = "hex"\nfeatures = [\n]\n', "Su"), 'id = "x"\n[fields]\nkind = "class_option"\ngroup = "hex"\nability_type = "Su"\nfeatures = [\n]\n', "ruling 63: the key follows group")
    eq(with_ability_type('[fields]\nkind = "class_option"\ngroup = "hex"', "Ex or Sp"), '[fields]\nkind = "class_option"\ngroup = "hex"\nability_type = "Ex or Sp"\n', "ruling 63: a combined tag, a front that ends at group")
    eq(with_ability_type('[fields]\nkind = "class_option"\ngroup = "hex"\n', ""), '[fields]\nkind = "class_option"\ngroup = "hex"\n', "ruling 63: an entry whose print has no tag gets no key")
    eq(with_ability_type('[fields]\nkind = "class_option"\ngroup = "hex"\nability_type = "Ex"\n', ""), '[fields]\nkind = "class_option"\ngroup = "hex"\n', "ruling 63: an unprinted imported tag is removed")
    eq(with_ability_type('[fields]\nkind = "class_option"\ngroup = "hex"\nability_type = "Ex"\n\n', ""), '[fields]\nkind = "class_option"\ngroup = "hex"\n', "removing a stale tag leaves canonical front matter spacing")
    eq([with_ability_type('[fields]\nkind = "class_option"\ngroup = "hex"\n', x) for x in ("su", " Su", "(Su)", "see text")] == ['[fields]\nkind = "class_option"\ngroup = "hex"\n'] * 4, True, "ruling 63: a value that is no printed tag fails the same rule as the app's")
    eq(with_ability_type('[fields]\nkind = "archetype"\ngroup = "x"\n', "Su"), '[fields]\nkind = "archetype"\ngroup = "x"\n', "ruling 63: only on a class option")
    eq([ability_tag_of(n) for n in ("Foo (su)", "Foo (Su, Sp)", "Foo (Ex, or Sp)", "Foo (Ex/Sp)", "Foo (Ex and Su)")], ["", "Su, Sp", "Ex, or Sp", "", "Ex and Su"], "ruling 63: the separators of the app's rule")
    eq([ability_tag_of_printed_head(n) for n in ("Blast Bomb* (Ex)", "Blast Bomb (Ex)*", "Blast Bomb (Ex)†", "Blast Bomb (ex)*", "Blast Bomb (Explanatory)*", "Blast Bomb (Ex/Sp)*", "Blast Bomb*")], ["Ex", "Ex", "Ex", "", "", "", ""], "source marks never strip a printed ability tag; malformed near misses stay untagged")
    eq((ability_tag_for_option("ultimate-combat", "Foo (Ex)", "Foo (Su)"), ability_tag_for_option("ultimate-combat", "Foo (Ex)", "Foo"), ability_tag_for_option("advanced-players-guide", "Foo (Ex)", "Foo"), ability_tag_for_option("ultimate-intrigue", "Foo", "Foo (Su)")), (("Su", True), ("", False), ("Ex", False), ("Su", False)), "Ultimate Combat and Intrigue take tags from print; established behavior for other books stays")
    eq(prepend_intro("The power text.", "Printed intro."), "Printed intro.\n\nThe power text.", "a marked-head intro opens the entry")
    eq(prepend_intro("Printed intro.\n\nThe power text.", "Printed intro."), "Printed intro.\n\nThe power text.", "a marked-head intro is idempotent")
    eq(prepend_intro("Marked with *\n\nThe power text.", r"Marked with \*"), r"Marked with \*" + "\n\nThe power text.", "a marked-head intro escapes and replaces the unescaped near miss")
    eq(drop_unkeyed_link_marks("ref/ragepower/greater-ground-breaker", r"[ground breaker](ref/ragepower/ground-breaker)\*\* rage power"),
       "[ground breaker](ref/ragepower/ground-breaker) rage power", "an unkeyed double mark after a link is dropped")
    eq(drop_unkeyed_link_marks("ref/ragepower/greater-ground-breaker", r"[ground breaker](ref/ragepower/ground-breaker)\* key"),
       r"[ground breaker](ref/ragepower/ground-breaker)\* key", "a near miss with one marked star is preserved")
    INTRO_MARK_TEXT[("ultimate-combat", "discovery")] = (IntroMarkMap(ib, "Discoveries that modify bombs and are marked with a single asterisk", "stack").text, IntroMarkMap(ib, "Discoveries that modify bombs and are marked with a single asterisk", "stack").page)
    eq(marked_head_intro("ultimate-combat", "ref/discovery/breath-weapon-bomb").startswith("Discoveries that modify bombs"), True, "the bomb-mark key is scoped to the printed discovery")
    eq(marked_head_intro("advanced-players-guide", "ref/discovery/breath-weapon-bomb"), "", "a marked-head intro never changes another book")
    eq(with_ability_type('[fields]\nkind = "class_option"\nability_type = "Ex"\n', "Su"), '[fields]\nkind = "class_option"\nability_type = "Ex"\n', "ruling 63: a key that is there stays")
    eq(WRITE_ABILITY_TYPE, True, "ruling 63: the writer is on, the app reads the key")
    eq(outside_rows(multi), ["Details"], "the import rows outside the powers are listed")
    eq(outside_rows(single), [], "a single power has no row outside")
    eq(bool(TRADE_LABEL.search("**Replaces:** a thing\n")), True, "a trade row is found")
    sec = "\n**Bloodline Arcana**\n\n**Passive:** A bonus.\n\n### Bloodline Powers\n\n**Touch (Su)**\n\n**Standard:** A touch.\n\n### Final Revelation\n\n**Final Revelation (Su)**\n\n**Passive:** At 20th level, more.\n"
    bl = rw.parse_blocks(sec.split("\n"))
    cs = rw.candidates(bl, True)
    eq(sorted(v[1] for v in promoted(bl, cs).values()), ["sec-final-revelation"], "a heading over a power of its own name is promoted, its key written out")
    def shas(body):
        b2 = rw.parse_blocks(body.split("\n"))
        return [rw.span_sha(b2[c.start:c.end]) for c in rw.candidates(b2, True)]
    s3 = shas(sec)
    class E2:
        body = sec
    body3, f3 = convert_body(E2, {s3[0]: "A bonus.", s3[1]: "A touch.", s3[2]: "At 20th level, more."}, {s3[2]: 20},
                             {s3[0]: "bloodline-arcana", s3[1]: "touch", s3[2]: "sec-final-revelation"})
    eq("### Bloodline Arcana {#bloodline-arcana}" in body3 and "#### Touch (Su) {#touch}" in body3, True, "a power before the first section takes the section's level")
    eq("### Final Revelation (Su) {#sec-final-revelation}" in body3 and "### Final Revelation\n" not in body3, True, "the Final Revelation heading is the head of the power")
    eq(heading_keys(sec) <= heading_keys(body3), True, "the keys of the headings stay (the promoted one by its written, derived key)")
    one = "\n### Special\n\n**Gift (Su)**\n\n**Ability:** A gift.\n"
    class E3:
        body = one
    body4, f4 = convert_body(E3, {shas(one)[0]: "A gift."}, {}, {}, "single")
    eq((f4, "####" in body4, "### Special" in body4), ([], False, True), "one power under a heading is the single-power form: no head, no features")
    eq(place_links("The eidolon must have the claws evolution.", [("claws", "ref/evolution/claws")]),
       ("The eidolon must have the [claws](ref/evolution/claws) evolution.", []), "ruling 60: the item is linked in print's sentence")
    eq(place_links("It has [claws](ref/evolution/claws). The eidolon must possess the claws evolution to select this evolution.", [("claws", "ref/evolution/claws")]),
       ("It has [claws](ref/evolution/claws). The eidolon must possess the [claws](ref/evolution/claws) evolution to select this evolution.", []),
       "ruling 60: the prerequisite sentence links the item even when the text links it earlier")
    eq(place_links("It needs the tail evolution to take this evolution. It needs an equal number of the tail evolution.", [("tail", "ref/evolution/tail")])[0],
       "It needs the [tail](ref/evolution/tail) evolution to take this evolution. It needs an equal number of the [tail](ref/evolution/tail) evolution.", "ruling 60: every plain mention of the option is linked")
    eq(place_links("It has a [tail slap attack](ref/umr/natural-attacks). It needs the tail evolution to take this evolution.", [("tail", "ref/evolution/tail")])[0],
       "It has a [tail slap attack](ref/umr/natural-attacks). It needs the [tail](ref/evolution/tail) evolution to take this evolution.", "a link of another rule stays")
    eq(place_links("It has [claws](ref/evolution/claws).", [("claws", "ref/evolution/claws"), ("tail", "ref/evolution/tail")]),
       ("It has [claws](ref/evolution/claws).", ["tail"]), "ruling 60: an item that stands nowhere is reported")
    eq(link_intrigue_class_prerequisites("Only a stalker vigilante can select this talent."),
       "Only a [stalker vigilante](ref/class/vigilante#stalker) can select this talent.",
       "Ultimate Intrigue: a printed specialization prerequisite links to that specialization")
    eq(link_intrigue_class_prerequisites("Only an avenger vigilante can select this talent."),
       "Only an [avenger vigilante](ref/class/vigilante#avenger) can select this talent.",
       "Ultimate Intrigue: the other printed specialization prerequisite links to its specialization")
    eq(link_intrigue_class_prerequisites("A vigilante must be at least 3rd level."),
       "A [vigilante](ref/class/vigilante) must be at least 3rd level.",
       "Ultimate Intrigue: a printed level prerequisite links to the class")
    eq(link_intrigue_class_prerequisites("A stalker vigilante can use this ability."),
       "A stalker vigilante can use this ability.",
       "Ultimate Intrigue: an ordinary class reference is not treated as a prerequisite")
    eq(repair_intrigue_italic_link_boundary("_[deathwatch](ref/spell/deathwatch)_, __ a caster level check"),
       "_[deathwatch](ref/spell/deathwatch),_ a caster level check",
       "Ultimate Intrigue: a link does not split the printed italic comma")
    eq(repair_intrigue_italic_link_boundary("_[deathwatch](ref/spell/deathwatch)_, __ not a caster level check"),
       "_[deathwatch](ref/spell/deathwatch)_, __ not a caster level check",
       "Ultimate Intrigue: italic repair does not rewrite unrelated text")
    eq(repair_intrigue_italic_link_boundary("_[discern lies](ref/spell/discern-lies)_, __ and he can say it"),
       "_[discern lies](ref/spell/discern-lies)_, and he can say it",
       "Ultimate Intrigue p. 13: linked italic punctuation has no empty bold run")
    eq(repair_intrigue_italic_link_boundary("_[discern lies](ref/spell/discern-lies)_, __ and she can say it"),
       "_[discern lies](ref/spell/discern-lies)_, __ and she can say it",
       "Ultimate Intrigue: italic repair leaves a near miss unchanged")
    # ruling 52, as narrowed by the review of #373: another class's option may be linked on purpose; a link is wrong only when
    # print's own noun or class disagrees with the target (print says "deed" and the target is a hex)
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        for rel, kind, group in (("swashdeed/derring-do", "class_option", "swashbuckler-deed"),
                                 ("swashdeed/opportune-parry-and-riposte", "class_option", "swashbuckler-deed"),
                                 ("hex/cackle", "class_option", "witch-hex"),
                                 ("invtalent/item-lore", "class_option", "investigator-talent"),
                                 ("invtalent/tenacious-inspiration", "class_option", "investigator-talent"),
                                 ("discovery/inspiring-cognatogen", "class_option", "alchemist-discovery"),
                                 ("spell/fireball", "spell", ""),
                                 ("spell/spell-resistance", "spell", "")):
            f = root / "entries" / (rel + ".md")
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(f'id = "ref/{rel}"\nkind = "{kind}"\n[fields]\nkind = "{kind}"\ngroup = "{group}"\n\n+++\n\nText.\n', encoding="utf-8")
        old_root = CORPUS_ROOT
        CORPUS_ROOT = root
        GROUP_OF_TARGET.clear()
        eq(link_kind_mismatches("A magus gains the [derring-do](ref/swashdeed/derring-do) and [opportune parry and riposte](ref/swashdeed/opportune-parry-and-riposte) deeds from the swashbuckler's list of deeds."), [],
           "ruling 52: the deeds of a printed list, named by print as deeds, agree (a cross-group link is no error)")
        eq(link_kind_mismatches("A shaman cannot select both this hex and the witch's [cackle](ref/hex/cackle) hex."), [],
           "ruling 52: another class's hex linked where print says hex agrees")
        eq(link_kind_mismatches("It grants the effects of the [item lore](ref/invtalent/item-lore), [tenacious inspiration](ref/invtalent/tenacious-inspiration) investigator talents."), [],
           "ruling 52: print's class and noun agree across a list")
        eq(link_kind_mismatches("The alchemist's [inspiring cognatogen](ref/discovery/inspiring-cognatogen) now grants a bonus and the item lore talents."), [],
           "ruling 52: a name whose noun comes in another clause attaches no noun (near miss: talents belong to the later item)")
        eq(link_kind_mismatches("The slayer gains a bonus, while the [item lore](ref/invtalent/item-lore) talent remains available."), [],
           "ruling 52: a class named in another clause does not govern the linked option")
        eq(link_kind_mismatches("It grants the effects of the [item lore](ref/invtalent/item-lore) judgment."),
           [("item lore", "ref/invtalent/item-lore", "investigator-talent", "judgment")],
           "ruling 52: print says judgment and the target is an investigator talent (the wrong-name case of the review)")
        eq(link_kind_mismatches("The following [cackle](ref/hex/cackle) deeds can be selected."),
           [("cackle", "ref/hex/cackle", "witch-hex", "deed")], "ruling 52: print says deed and the target is a hex")
        eq(link_kind_mismatches("The slayer gains the [item lore](ref/invtalent/item-lore) talent."),
           [("item lore", "ref/invtalent/item-lore", "investigator-talent", "class investigator")],
           "ruling 52: print names the slayer and the target is an investigator talent")
        eq(link_kind_mismatches("It is a [fireball](ref/spell/fireball) spell."), [], "ruling 52: a spell keeps its link (near miss: not a class option)")
        eq(link_kind_mismatches("The arcanist uses the [spell resistance](ref/spell/spell-resistance) exploit."),
           [("spell resistance", "ref/spell/spell-resistance", "spell", "exploit")],
           "ruling 52: an option noun cannot point at a non-option target")
        eq(link_kind_mismatches("It names [x](ref/hex/missing)."), [], "ruling 52: a target the tree lacks keeps its link (near miss: no front matter)")
        eq(link_kind_mismatches("The [cackle](ref/hex/cackle) hex."), [], "ruling 52: no class named, the noun agrees")
        eq(print_decision_may_settle(["tag differs"], [], {"notes": []}), True, "a reviewed print decision can settle a tag disagreement")
        hard_rows = (
            ("cut", {"entry": "ref/exploit/acid-jet", "status": "hold", "notes": ["print text may be cut at a page or column break: ..."]}),
            ("anchor collision", {"entry": "ref/exploit/arcane-weapon", "status": "hold", "notes": ["anchor collision: acid-jet"]}),
            ("name mismatch", {"entry": "ref/exploit/consume-magic-items", "status": "hold", "notes": ["the power's name differs from the title of the entry"]}),
            ("link mismatch", {"entry": "ref/exploit/spell-resistance", "status": "hold", "notes": ["ruling 52: spell resistance names a spell but print says exploit"]}),
            ("missing group heading", {"entry": "ref/evolution/acid", "status": "hold", "notes": ["no group heading found above the head"]}),
            ("second-source window", {"entry": "ref/exploit/acid-jet", "status": "hold", "notes": ["the second-source window has no end title: the text may run into another option"]}),
        )
        for hard_reason, row in hard_rows:
            eq(print_decision_may_settle(["tag differs"], [], row), False,
               f"a print decision cannot clear the {hard_reason} hard-hold row")
        CORPUS_ROOT = old_root
        GROUP_OF_TARGET.clear()
    eq(print_lost("Whenever she uses it, she can invoke true judgment on a foe. Regardless of whether the save is made, the target is immune for 24 hours.", "Whenever she uses it, she can invoke true judgment on a foe."),
       ["Regardless of whether the save is made, the target is immune for 24 hours."], "the coverage check names a printed sentence that the written text lacks")
    eq(print_lost("The alchemist can brew an elixir of life once per day at sixteenth level.", "An elixir of life: the alchemist can brew once. The alchemist has per day sixteenth level."),
       ["The alchemist can brew an elixir of life once per day at sixteenth level."], "a sentence whose words stand elsewhere in the text is still lost")
    eq(print_lost("While this deed is active, you gain a +2 dodge bonus to AC against attacks of opportunity made by any creature that you threaten.", "While this deed is active, you gain a +3 dodge bonus to AC against attacks of opportunity made by any creature that you threaten."),
       ["While this deed is active, you gain a +2 dodge bonus to AC against attacks of opportunity made by any creature that you threaten."], "a changed digit is a loss")
    eq(print_lost("The creature can be affected by this spell if it fails the save against the effect.", "The creature cannot be affected by this spell if it fails the save against the effect."),
       ["The creature can be affected by this spell if it fails the save against the effect."], "a negation that differs is a loss")
    eq(NEGATIONS.findall("The creature isn’t affected by this spell."), ["n’t"], "the curly apostrophe in n’t is a negation")
    eq(print_lost("While raging and mounted, the barbarian's mount gains the trample special attack (Pathfinder RPG Bestiary 305).", "While raging and mounted, the barbarian's mount gains the [trample](ref/umr/trample) special attack."), [],
       "ruling 26: a citation of a book and a page goes where a link stands")
    eq(print_lost("While raging and mounted, the barbarian's mount gains the trample special attack (Pathfinder RPG Bestiary 305).", "While raging and mounted, the barbarian's mount gains the trample special attack."),
       ["While raging and mounted, the barbarian's mount gains the trample special attack (Pathfinder RPG Bestiary 305)."], "a citation with no link in its place is a loss")
    eq(print_lost("While raging and mounted, the barbarian's mount gains the trample special attack (Pathfinder RPG Bestiary 305).", "While raging and mounted, the barbarian's mount gains the [trample](ref/umr/trample) special attack (Pathfinder RPG Bestiary 306)."),
       ["While raging and mounted, the barbarian's mount gains the trample special attack (Pathfinder RPG Bestiary 305)."], "a citation with another page is no match")
    eq(print_lost("A hunter may teach her companion tricks from the skirmisher ranger archetype (Pathfinder RPG Advanced Player\u2019s Guide 128) instead of standard tricks.",
                  "A hunter may teach her companion tricks from the [skirmisher](ref/arc-ranger/skirmisher) ranger archetype instead of standard tricks."), [],
       "ruling 26: a citation whose title is set with the apostrophe of the text layer goes where a link stands")
    eq(print_lost("The barbarian can make an overrun attempt against any creature that she charges at the end of her move, as a free action (Core Rulebook 443).",
                  "The [barbarian](ref/class/barbarian) can make an overrun attempt against any creature that she charges at the end of her move, as a free action."),
       ["The barbarian can make an overrun attempt against any creature that she charges at the end of her move, as a free action (Core Rulebook 443)."],
       "a link far from the citation does not take it")
    eq(print_lost("The target is sickened for 1 round per level (DC 15) of the caster.", "The target is sickened for 1 round per level of the caster."), ["The target is sickened for 1 round per level (DC 15) of the caster."], "(DC 15) is no citation")
    eq(print_lost("The target is [sickened](ref/misc/sickened) for 1 round per level (Wisdom 13) of the caster.", "The target is sickened for 1 round per level of the caster."),
       ["The target is [sickened](ref/misc/sickened) for 1 round per level (Wisdom 13) of the caster."], "(Wisdom 13) is no citation")
    # the exact rules: signs, separators, digit edges, word identity
    base = "The creature takes a {} penalty on all saving throws made against effects that the caster creates with this spell."
    for old, new, what in (("+2", "-2", "a sign"), ("1/2", "12", "a slash"), ("1,000", "10,00", "a comma"), ("5", "15", "a digit edge")):
        eq(print_lost(base.format(old), base.format(new)), [base.format(old)], f"the numbers are compared as tokens: {what} differs")
    eq(print_lost("A creature of DC 1 or lower is not affected by this ability of the witch or any other creature of the kind.", "A creature of DC 15 or lower is not affected by this ability of the witch or any other creature of the kind."),
       ["A creature of DC 1 or lower is not affected by this ability of the witch or any other creature of the kind."], "DC 1 is not DC 15")
    swap = "The antipaladin can use this ability on {} creature within sight of the weapon that the spirit has made for him."
    for old, new in (("his", "her"), ("any", "all"), ("able", "unable"), ("valid", "invalid"), ("aware", "unaware"), ("may", "can")):
        eq(print_lost(swap.format(old), swap.format(new)), [swap.format(old)], f"a word of another identity is a loss: {old}/{new}")
    near = "The antipaladin can use this ability to {} the bonus of the weapon that the spirit has made for him."
    for old, new in (("increase", "decrease"), ("minimum", "maximum"), ("unable", "enable"), ("either", "neither")):
        eq(print_lost(near.format(old), near.format(new)), [near.format(old)], f"a near-antonym is a loss, not a misprint: {old}/{new}")
    for old, new in (("elixer", "elixir"), ("anitpaladin", "antipaladin"), ("weaopn", "weapon")):
        eq(print_lost(near.format(old), near.format(new)), [], f"one misprint inside a word is no loss: {old}/{new}")
    eq(print_lost("She can strike the foe, or she can flee from the field of battle at once.", "She can strike the foe, nor she can flee from the field of battle at once."),
       ["She can strike the foe, or she can flee from the field of battle at once."], "nor is a negation")
    eq(print_lost("She can use either of the two weapons that she holds in her hands at any time.", "She can use neither of the two weapons that she holds in her hands at any time."),
       ["She can use either of the two weapons that she holds in her hands at any time."], "neither is a negation")
    eq([one_misprint("minimum", "maximum"), one_misprint("increase", "decrease"), one_misprint("either", "neither"), one_misprint("elixer", "elixir"), one_misprint("anitpaladin", "antipaladin"),
        one_misprint("weapon", "weapons")], [False, False, False, True, True, True], "one misprint: a letter, a swap, a letter more or less; never the first letter or two letters inside")
    eq(print_lost("The antipaladin can use this ability on an anitpaladin within sight of the weapon that the spirit has made for him.", "The antipaladin can use this ability on an antipaladin within sight of the weapon that the spirit has made for him."), [],
       "a misprint of two letters in a long word is no loss")
    ligature = [("a Reflex save (DC = 10 + 1/2 the alchemist's level + the alchemist's Intelligent modifier) halves the damage.", "a Reflex save (DC = 10 + 1/2 the alchemist's level + the alchemist's Intelligence modifier) halves the damage.")]
    eq(print_lost("Each creature takes damage, but succeeding at a Ref lex save (DC = 10 + 1/2 the alchemist's level + the alchemist's Intelligent modifier) halves the damage.",
                  "Each creature takes damage, but succeeding at a Reflex save (DC = 10 + 1/2 the alchemist's level + the alchemist's Intelligence modifier) halves the damage.", ligature), [],
       "a correction of the errata file is found in the printed text up to the breaks that the layer sets inside a word")
    fixes = [("she can attempt to save again again 1 round later at the same DC.", "she can attempt to save again 1 round later at the same DC.")]
    eq(print_lost("If she fails a saving throw against an illusion that is not to disbelieve, she can attempt to save again again 1 round later at the same DC.",
                  "If she fails a saving throw against an illusion that is not to disbelieve, she can attempt to save again 1 round later at the same DC.", fixes), [], "a misprint that the errata file corrects is no loss")
    eq(print_lost("If she fails a saving throw against an illusion that is not to disbelieve, she can attempt to save again again 1 round later at the same DC.",
                  "If she fails a saving throw against an illusion that is not to detect, she can attempt to save again 1 round later at the same DC.", fixes),
       ["If she fails a saving throw against an illusion that is not to disbelieve, she can attempt to save again 1 round later at the same DC."], "the fix applies and another word changes too: the sentence is a loss")
    eq(print_lost("If she fails a saving throw against an illusion that is not to disbelieve, she can attempt to save again again 2 rounds later at the same DC.",
                  "If she fails a saving throw against an illusion that is not to disbelieve, she can attempt to save again 1 round later at the same DC.", fixes),
       ["If she fails a saving throw against an illusion that is not to disbelieve, she can attempt to save again again 2 rounds later at the same DC."], "the correction does not cover another change")
    eq(print_lost("The creature can see the fiendish light that shines from the weapon of the antipaladin.", "The creature can hear the fiendish light that shines from the weapon of the antipaladin."),
       ["The creature can see the fiendish light that shines from the weapon of the antipaladin."], "one swapped word in a long sentence is a loss")
    eq(print_lost("The creature regains the use of its class (see the atonement spell) after a week of prayer.", "The creature regains the use of its class after a week of prayer."), [], "a short cross-reference is no difference")
    eq(print_lost("The creature regains the use of its class (but only in daylight) after a week of prayer.", "The creature regains the use of its class after a week of prayer."),
       ["The creature regains the use of its class (but only in daylight) after a week of prayer."], "another parenthetical is text")
    eq(print_lost("The alchemist can brew an elixer of life once per day at sixteenth level.", "The alchemist can brew an elixir of life once per day at sixteenth level."), [], "a letter differs: the sentence is there")
    eq(print_lost("This ability 4 4 3 3 is the equivalent of a spell of a level equal to one-third the level.", "This ability is the equivalent of a spell of a level equal to one-third the level."), [], "cells inside a printed sentence are no words of it")
    eq(print_lost("(Su): The witch can create a magic sensor that she can see through.", "The [witch](ref/x) can create a magic sensor that she can see through."), [], "the tag of a head and a link are not differences")
    eq([bool(TABLE_HEAD_RE.match(x)) for x in ("1st 2nd 3rd 4th", "0 1st 2nd 3rd", "Spells per Day", "Extracts per Day", "2-Point Evolutions", "3rd-Level Spells", "1st-Level Witch Spells", "1 Point Evolutions", "4th Level")],
       [True, True, True, True, False, False, False, False, False], "the header of a class table is no head; a group heading that starts with a number or an ordinal is (near misses)")
    eq(print_lost("The witch can cast this spell. It cannot.", "The witch can cast this spell."), ["It cannot."], "a dropped short sentence (< 12 letters) is a loss (#384)")
    eq(print_lost("The witch can cast this spell. It cannot.", "The witch can cast this spell. It cannot."), [], "a short sentence present in written text is covered")
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "scripts" / DIR).mkdir(parents=True)
        (root / "entries" / "evolution").mkdir(parents=True)
        (root / "entries" / "unchevolution").mkdir(parents=True)
        (root / "entries" / "ragepower").mkdir(parents=True)
        (root / "scripts" / "errata.tsv").write_text(
            'entry\tanchor\tbook\tpage\tprinting\tprinted_value\tkept_value\tclass\tbasis\tdecision\tsha\tnote\n'
            '"ref/test/quoted"\ta\tb\t1\t1st\t"old\tphrase"\t"new\nphrase"\terr\tsrc\tkeep\t0\t"tab\tin\tnote"\n',
            encoding="utf-8",
        )
        eq(errata_fixes(root, "ref/test/quoted"), [("old\tphrase", "new\nphrase")], "errata_fixes reads quoted tabs and newlines with csv (#384)")
        linked_prop = "The eidolon must possess the claws evolution to select this evolution."
        linked_body = "The eidolon must possess the [claws](ref/evolution/claws) evolution to select this evolution."
        eq(single_body_matches_proposal("ref/evolution/rend", linked_prop, linked_body), True, "single-power comparison ignores Markdown links (#387)")
        eq(single_body_matches_proposal("ref/evolution/rend", "1-Point Evolutions: The following evolutions cost 1 point from the eidolon's evolution pool.\n\n" + linked_prop, linked_body), False,
           "evolution entry lacking a ruling 61 group line that its proposal has still differs")
        eq(single_body_matches_proposal("ref/unchevolution/bite", linked_prop, "1-Point Evolutions: The following evolutions cost 1 point from the eidolon's evolution pool.\n\n" + linked_body), True,
           "unchevolution entry keeps its ruling 61 group line when its proposal lacks it (#387)")
        eq(single_body_matches_proposal("ref/ragepower/hurling", linked_prop, linked_body.replace("claws", "bite")), False, "a plain-text difference still fails")
        (root / "entries" / "evolution" / "rend.md").write_text(
            '+++\nid = "ref/evolution/rend"\nkind = "class_option"\ntitle = "Rend"\n[[sources]]\npublication = "advanced-players-guide"\npage = "61"\n[fields]\nkind = "class_option"\ngroup = "eidolon-evolution"\n+++\n' + linked_body + "\n",
            encoding="utf-8",
        )
        (root / "scripts" / DIR / "540-advanced-players-guide.tsv").write_text(
            "\t".join(HEADER) + "\n" + "\t".join(["ref/evolution/rend", "Rend", "rend", "single", "", "advanced-players-guide", "61", "", "", "", "", "agree", "", "written", "", "h1", "s1", ""]) + "\n",
            encoding="utf-8",
        )
        eq(run_check(argparse.Namespace(corpus=str(root), book="advanced-players-guide")), 1,
           "a written single power requires a matching print proposal")
        (root / "scripts" / DIR / "540-advanced-players-guide.proposals.toml").write_text(
            f'[[entry]]\nid = "ref/evolution/rend"\nanchor = "rend"\nprint = """{linked_prop}"""\n',
            encoding="utf-8",
        )
        eq(run_check(argparse.Namespace(corpus=str(root), book="advanced-players-guide")), 0, "run_check --book passes when written single-power body differs only by Markdown links (#387)")
        eq(run_check(argparse.Namespace(corpus=str(root), book=None)), 0, "run_check without --book checks and passes linked single-power entry")
        (root / "entries" / "evolution" / "rend.md").write_text(
            '+++\nid = "ref/evolution/rend"\nkind = "class_option"\ntitle = "Rend"\n[[sources]]\npublication = "advanced-players-guide"\npage = "61"\n[fields]\nkind = "class_option"\ngroup = "eidolon-evolution"\n+++\n' + linked_body.replace("claws", "bite") + "\n",
            encoding="utf-8",
        )
        eq(run_check(argparse.Namespace(corpus=str(root), book="advanced-players-guide")), 1, "run_check --book fails when plain text differs from proposal")
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        args = argparse.Namespace(corpus=td, book="fixture", families=None, checker=None, entries=None)
        eid, neighbour = "ref/domain/aquatic", "ref/talent/neighbour"
        anchor = "granted-powers"
        first, last = "The first power grants sight.", "The second power grants flight."
        ledger = tsv_file(root, args.book)
        proposals = proposals_file(root, args.book)
        (root / "entries").mkdir()
        for entry in (eid, neighbour):
            path = root / "entries" / (entry.split("/")[-1] + ".md")
            path.write_text(f'+++\nid = "{entry}"\ntitle = "Example"\nsource_ids = ["fixture"]\n'
                            f'[fields]\nkind = "class_option"\n+++\n{last}\n')
        rows = [dict(entry=entry, anchor=anchor, shape="section", status="hold",
                     print_sha256=hashlib.sha256(text.encode()).hexdigest())
                for entry, text in ((eid, first), (eid, last), (neighbour, last))]
        features = [{"anchor": anchor, "print": text} for text in (first, last)]
        original = {eid: {"id": eid, "feature": features}, neighbour: {"id": neighbour, "feature": features[1:]}}
        write_props(proposals, original)
        kept = retained_proposals(root, args.book, rows, read_props(proposals), None, {})
        eq(kept, original, "retaining other families preserves held occurrences in order across shared anchors")
        write_tsv(ledger, rows)
        aquatic_path = root / "entries" / "aquatic.md"
        written_entry = aquatic_path.read_text()
        aquatic_path.write_text(written_entry.replace(last, "**First Power**\n\n**Ability:** " + first))
        eq(shape_of(fp.split_entry(aquatic_path.read_text())[1])[0], "single", "held fixture has an import row")
        before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
        eq(run_write(args), 0, "write skips held entries with duplicate anchors")
        eq({p: p.read_bytes() for p in before}, before, "held evidence and entries survive write byte for byte")
        for status in ("print", "written"):
            if status == "written":
                aquatic_path.write_text(written_entry)
            for row in rows:
                row["status"] = status
            for duplicates, evidence, source in ((rows, features[1:], "ledger"), (rows[1:], features, "proposal")):
                write_tsv(ledger, duplicates)
                write_props(proposals, {**original, eid: {"id": eid, "feature": evidence}})
                snapshot = {p: p.read_bytes() for p in before}
                eq(run_write(args) if status == "print" else run_check(args), 1,
                   f"{status} rejects duplicate {source} anchors even when the last text matches")
                eq({p: p.read_bytes() for p in before}, snapshot, "ambiguity detected before mutation")
        write_tsv(ledger, rows[1:])
        write_props(proposals, {**original, eid: {"id": eid, "feature": features[1:]}})
        eq(run_check(args), 0, "written entries can share an anchor across entry ids")
    _unanch_bk = fp.Book({"30": 13}, {
        1: [(100, 120, 30, "<b>Eagle Domain</b>", 300),
            (120, 120, 30, "<b>Familiar</b>: You gain a hawk familiar.", 300),
            (140, 120, 30, "<b>Serpent Domain</b>", 300),
            (160, 120, 30, "<b>Familiar</b>: You gain a viper familiar.", 300)],
    }, {1: 13}, set())
    _unanch_e = fp.Entry(Path("x"), "ref/druiddomain/eagle", "Eagle", "class_option", "",
                         "\n**Familiar**\n\n**Ability:** You gain a hawk familiar.\n\n**Wing Blast**\n\n**Ability:** Gust of wind.\n",
                         {"fields": {"kind": "class_option", "group": "druid-domain"}}, "ultimate-magic", "1", [])
    fp.PAGE_OFFSET[0] = 0
    rejects(lambda: compare_one(_unanch_e, "ultimate-magic", _unanch_bk), "Ultimate Magic compare stops before using an ambiguous window")
    _unanch_rows = [r for r in compare_one(_unanch_e, "ultimate-wilderness", _unanch_bk)
                    if r["shape"] == "multi" and r["anchor"] == "familiar"]
    eq(len(_unanch_rows) == 1 and "viper" not in _unanch_rows[0]["note"], True, "unanchored multi-power compare does not quote a neighbour's head via raw_text (#387)")
    for line in bad:
        print("FAIL", line)
    print(f"self-test: {ok} checks passed" if not bad else f"self-test: {len(bad)} failures")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("corpus", nargs="?", default=str(HERE.parent))
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--compare", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--headings", action="store_true", help="ruling 61: put the printed group heading in the converted evolution entries")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--audit", action="store_true", help="the print-coverage check over the written class options of --book (read only)")
    ap.add_argument("--neighbours", action="store_true", help="a report before a book batch: for each multi-power entry, the printed titles and heads its window holds that are not its own, and whether it found an end (needs --book, --books, --cache)")
    ap.add_argument("--variants", action="store_true", help="ruling 65: settle variant sections (held by default until a reviewer has read the first settled one)")
    ap.add_argument("--ability-type", action="store_true", help="ruling 63: write ability_type for the written single-power entries (off until the app reads the key)")
    ap.add_argument("--checker", help="the cast-iron-corpus binary: `--write` runs its `fmt` afterwards")
    ap.add_argument("--book")
    ap.add_argument("--families")
    ap.add_argument("--entry", dest="entries", action="append", help="limit compare or write to this exact entry ID (repeatable)")
    ap.add_argument("--books")
    ap.add_argument("--cache")
    args = ap.parse_args()
    if args.entries and (not args.book or not (args.compare or args.write)
                         or args.audit or args.neighbours or args.ability_type or args.headings or args.check):
        ap.error("--entry requires --book and --compare or --write")
    if args.self_test:
        return self_test()
    if args.audit:
        return run_audit(args)
    if args.variants:
        global VARIANTS_ON
        VARIANTS_ON = True
    if args.compare:
        return run_compare(args)
    if args.neighbours:
        return run_neighbours(args)
    if args.ability_type:
        return run_ability_type(args)
    if args.headings:
        return run_headings(args)
    if args.write:
        return run_write(args)
    if args.check:
        return run_check(args)
    ap.error("one of --self-test, --compare, --write, --check")


if __name__ == "__main__":
    sys.exit(main())
