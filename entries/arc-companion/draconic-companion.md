+++
id = "ref/arc-companion/draconic-companion"
kind = "archetype"
title = "Draconic Companion"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "draconic_companion", path = "json/archetypes_COMPANION.json" },
]
relations = [
  { kind = "archetype", target = "ref/sidekick/animal-companion" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "188"

[fields]
kind = "archetype"
features = [
  { anchor = "not-quite-animal" },
  { anchor = "draconic-sight" },
  { anchor = "draconic-resistance", level = 3 },
  { anchor = "improved-draconic-resistance", level = 6 },
  { anchor = "breath-weapon", level = 9 },
]
trades = [
  { replaces = "Share Spells", feature = "share-spells", by = ["draconic-sight"] },
  { replaces = "Evasion", feature = "evasion", by = ["draconic-resistance"] },
  { replaces = "Devotion", feature = "devotion", by = ["improved-draconic-resistance"] },
  { replaces = "Multiattack", feature = "multiattack", by = ["breath-weapon"] },
  { replaces = "Improved Evasion", feature = "improved-evasion", by = ["breath-weapon"] },
]
+++

Draconic companions bear a faint trace of dragon blood that grants them special abilities.

## Draconic Skills {#draconic-skills}

Draconic companions treat Intimidate as a class skill.

## Not Quite Animal {#not-quite-animal}

The DC to use Handle Animal on a draconic companion is 5 higher, as if it were a nonanimal with an
Intelligence score of 1 or 2.

## Draconic Sight (Ex) {#draconic-sight}

A draconic companion gains [low-light vision](ref/rule/low-light-vision) and
[darkvision](ref/rule/darkvision) to a range of 60 feet.

This replaces share spells.

## Draconic Resistance (Ex) {#draconic-resistance}

At 3rd level, choose acid, cold, electricity, or fire, based on the draconic companion's draconic
ancestor. The draconic companion gains resistance 5 against the chosen energy type, as well as a +2
racial bonus on saves against paralysis and sleep.

This replaces evasion.

## Improved Draconic Resistance (Ex) {#improved-draconic-resistance}

At 6th level, a draconic companion becomes immune to paralysis and sleep, and its energy resistance
increases to 10. At 15th level, its energy resistance increases to 20.

This replaces devotion.

## Breath Weapon (Ex) {#breath-weapon}

At 9th level, a draconic companion gains a breath weapon, usable once per day, that deals 1d6 points
of damage per Hit Dice of the energy type matching its draconic resistance in either a 30-foot cone
or a 60-foot line (chosen when the draconic companion gains this ability). At 15th level, it can use
the breath weapon three times per day, but it must wait 1d4 rounds between uses. Targets of this
breath weapon can attempt a Reflex save (DC = 10 + [half](ref/misc/fractions-and-rounding) the
draconic companion's Hit Dice + the draconic companion's Constitution modifier) for half damage.

This replaces Multiattack and improved evasion.
