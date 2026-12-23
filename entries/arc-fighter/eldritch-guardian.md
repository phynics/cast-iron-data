+++
id = "ref/arc-fighter/eldritch-guardian"
kind = "archetype"
title = "Eldritch Guardian"
aon = "ArchetypeDisplay.aspx?FixedName=Fighter%20Eldritch%20Guardian"
source_ids = ["familiar-folio"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "eldritch_guardian", path = "json/archetypes_fighter.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/fighter" },
]
[[sources]]
publication = "familiar-folio"
page = "7"

[fields]
kind = "archetype"
features = [
  { anchor = "familiar", level = 1 },
  { anchor = "share-training", level = 2 },
  { anchor = "steel-will", level = 2 },
]
trades = [
  { alters = "Class skills", feature = "class-skills" },
  { replaces = "The bonus feat gained at 1st level", feature = "bonus-feats", levels = [1], by = ["familiar"] },
  { replaces = "The bonus feat gained at 2nd level", feature = "bonus-feats", levels = [2], by = ["share-training"] },
  { replaces = "Bravery", feature = "bravery", by = ["steel-will"] },
]
+++

Eldritch guardians are trained to detect and give warning about magic threats to the people and
places they protect.

## Class Skills {#class-skills}

The eldritch guardian adds Perception, Spellcraft, and Use Magic Device to his list of class skills,
but does not gain Intimidate, Ride, or Swim as class skills.

## Familiar (Ex) {#familiar}

At 1st level, an eldritch guardian gains a [familiar](ref/sidekick/familiar), treating his fighter
level as his effective [wizard](ref/class/wizard) level for the purpose of this ability. This
ability replaces the bonus feat gained at 1st level.

## Share Training (Ex) {#share-training}

At 2nd level, when the familiar can see and hear its master, it can use any combat feat possessed by
the eldritch guardian. The familiar doesn't have to meet the feat's prerequisites, but at the GM's
discretion may be precluded from using certain combat feats due to its physical form. For example,
an eldritch guardian's pig familiar with access to
[Exotic Weapon Proficiency](ref/feat/exotic-weapon-proficiency) (spiked chain) would not gain the
ability to use spiked chains, since it doesn't have any limbs capable of properly handling them.
This ability replaces the bonus feat gained at 2nd level.

## Steel Will (Ex) {#steel-will}

At 2nd level, the eldritch guardian gains a +1 bonus on Will saves against fear and mind-affecting
effects. This bonus increases by 1 for every 4 levels beyond 2nd. This ability replaces bravery.
