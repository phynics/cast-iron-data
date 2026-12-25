+++
id = "ref/oath/chaos"
kind = "class_option"
title = "Oath against Chaos"
source_ids = ["inner-sea-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "chaos", path = "json/class_ability_oaths.json" },
]
access = [
  { who = "ref/rule/aff-lawknights", strength = "common" },
]
[[sources]]
publication = "inner-sea-combat"
page = "15"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "detect-chaos" },
  { anchor = "smite-chaos" },
  { anchor = "order-of-good", level = 4 },
]
trades = [
  { replaces = "Detect evil", feature = "detect-evil", by = ["detect-chaos"] },
  { replaces = "Smite evil", feature = "smite-evil", by = ["smite-chaos"] },
  { replaces = "Channel positive energy", feature = "channel-positive-energy", by = ["order-of-good"] },
]
+++

Despite the seemingly inherent contradiction, the militant [Hellknights](ref/rule/aff-lawknights) of
Cheliax count a number of paladins among their ranks, especially the
[Order of the Godclaw](ref/hkorder/order-of-the-godclaw). Typically these paladins reconcile their
allegiance to the Hellknights by dedication to the rule of law above all other things.

**Deities:** Abadar, Erastil, Iomedae, Torag.

## Detect Chaos (Su) {#detect-chaos}

This ability works like the standard paladin ability to _[detect evil](ref/spell/detect-evil)_,
except as _[detect chaos](ref/spell/detect-chaos)_ instead of
_[detect evil](ref/spell/detect-evil)_. This ability replaces _detect evil_.

## Smite Chaos (Su) {#smite-chaos}

This ability works like the standard paladin ability to smite evil, except the paladin gains bonuses
against targets with chaotic alignments instead of evil. The paladin deals additional damage against
outsiders with the chaotic subtype, chaotic-aligned dragons, and aberrations, instead of against
evil outsiders, evil dragons, and undead. This ability replaces smite evil.

## Order of Good (Su) {#order-of-good}

When an oathbound paladin reaches 4th level, she gains the ability to spend one use of her lay on
hands ability when using her smite chaos ability to instead smite evil, as the paladin ability of
the same name. This ability replaces channel positive energy.

**Code of Conduct:** Spread the order of law wherever you go, so long as the law is just; do not
serve as a tool of tyranny. Fight vigilantly the servants of chaos.

**Oath Spells:** 1st—_command_; 2nd—_calm emotions_; 3rd—_suggestion_; 4th—_order's wrath_.
