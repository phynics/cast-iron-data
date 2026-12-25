+++
id = "ref/arc-cleric/mendevian-priest"
kind = "archetype"
title = "Mendevian Priest"
aon = "ArchetypeDisplay.aspx?FixedName=Cleric%20Mendevian%20Priest"
source_ids = ["inner-sea-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mendevian_priest", path = "json/archetypes_cleric.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/cleric" },
]
access = [
  { name = "Mendev", strength = "common" },
]
[[sources]]
publication = "inner-sea-magic"
page = "36"

[fields]
kind = "archetype"
features = [
  { anchor = "diminished-spellcasting", level = 1 },
  { anchor = "demonic-knowledge", level = 1 },
  { anchor = "teamwork-feat", level = 4 },
]
trades = [
  { alters = "Weapon and armor proficiency", feature = "weapon-and-armor-proficiencies" },
  { replaces = "Domain", feature = "domains", by = ["diminished-spellcasting"] },
]
+++

People of high and low character flock to Mendev for glory, plunder, or the desire to slay demons
from the Worldwound. Crusade-minded clerics of [Iomedae](ref/faith/iomedae),
[Gorum](ref/faith/gorum), and other churches come to Mendev, learn battlefield tactics and the
weaknesses of demons, and strike out to make a name for themselves. A Mendevian priest has the
following class features.

## Weapon and Armor Proficiency {#weapon-and-armor-proficiency}

A Mendevian priest is proficient with all simple weapons, light armor, medium armor, heavy armor,
shields (except tower shields), and the favored weapon of her deity.

## Diminished Spellcasting {#diminished-spellcasting}

A Mendevian priest chooses only one domain from her deity's list of domains rather than the normal
two domains. In all other respects, this works like and replaces the standard cleric domain ability.

## Demonic Knowledge (Ex) {#demonic-knowledge}

At 1st level, when making Knowledge (planes) checks regarding demons, demonic cults, and their
magic, a Mendevian priest gains a bonus on the check equal to
[half](ref/misc/fractions-and-rounding) her class level (minimum +1) and can make these Knowledge
skill checks untrained.

## Teamwork Feat {#teamwork-feat}

At 4th level and 8th level, the Mendevian priest gains a bonus feat. This must be a teamwork feat,
[Alignment Channel](ref/feat/alignment-channel),
[Greater Spell Penetration](ref/feat/greater-spell-penetration), [Leadership](ref/feat/leadership),
or [Spell Penetration](ref/feat/spell-penetration). The cleric must meet the prerequisites of the
selected bonus feat.
