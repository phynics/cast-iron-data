+++
id = "ref/spirit/sulesh-the-great"
kind = "class_option"
title = "Sulesh the Great"
source_ids = ["occult-realms"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sulesh_the_great", path = "json/class_ability_spirits.json" },
]
[[sources]]
publication = "occult-realms"
page = "11"

[fields]
kind = "class_option"
group = "medium-spirit"
features = [
  { anchor = "sulesh-s-spells" },
  { anchor = "master-summoner" },
]
trades = [
  { replaces = "Arcane surge", feature = "spirit", power = "Arcane surge", by = ["master-summoner"] },
  { alters = "Archmage arcana", feature = "spirit", power = "Archmage arcana", by = ["sulesh-s-spells"] },
]
+++

A powerful genie binder from the Padishah Empire of Kelesh, Sulesh the Great created many famed
genie seals, including the artifact known as the
_[Bottle of the Bound](ref/magic-artifact/bottle-of-the-bound)_, which houses 666 fiends.

**Base Legend:** [Archmage](ref/spirit/archmage).

**Gaining Favor:** To gain Sulesh's favor, you must travel to the Padishah Empire of Kelesh, or to
any place where [genie binders](ref/pclass/genie-binder) exist, and prove your knowledge about all
manner of genies. This requires a successful Intelligence check. You must then vow to never release
a genie from its bonds, even if you did not bind it. Sulesh the Great then answers your call.

**Taboo:** If you accept a taboo while channeling Sulesh, you must not suffer the presence of a
rival's summoned creatures and must target them if possible during combat, even if doing so would be
disadvantageous to your allies.

### Lesser Spirit Power

#### Sulesh's Spells (Su) {#sulesh-s-spells}

Sulesh always grants _[summon monster I–VI](ref/spell/summon-monster-6)_, plus the cantrip
_[detect magic](ref/spell/detect-magic)_. This ability alters archmage arcana.

### Intermediate Spirit Power

#### Master Summoner (Su) {#master-summoner}

A number of times per day equal to 1/2 your medium level (minimum 1), you can cast any
_[summon monster](ref/spell/summon-monster)_ spell as a standard action instead of a full-round
action. Additionally, you can allow Sulesh to gain 1 point of influence over you and expend one of
your highest-level spell slots to summon a monster that can be summoned with a
_[summon monster](ref/spell/summon-monster)_ spell 1 level higher than the highest one you can cast.
This ability replaces arcane surge.
