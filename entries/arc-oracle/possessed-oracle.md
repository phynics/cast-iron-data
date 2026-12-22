+++
id = "ref/arc-oracle/possessed-oracle"
kind = "archetype"
title = "Possessed Oracle"
aon = "ArchetypeDisplay.aspx?FixedName=Oracle%20Possessed%20Oracle"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "possessed_oracle", path = "json/archetypes_oracle.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/oracle" },
]
[[sources]]
publication = "ultimate-magic"
page = "59"

[fields]
kind = "archetype"
features = [
  { anchor = "oracle-s-curse" },
  { anchor = "two-minds" },
]
trades = [
  { replaces = "Mystery bonus spells at these levels", feature = "mystery", levels = [1, 4, 6, 8, 10, 12, 16], power = "bonus spells" },
  { alters = "Oracle's curse", feature = "oracle-s-curse", by = ["oracle-s-curse"] },
  { alters = "Revelations", feature = "revelation", levels = [1], by = ["two-minds"] },
]
+++

Some oracles are possessed by spirits, demons, or similar beings. Instead of the possessed oracle
drawing her powers from deities, these otherworldly forces work their magic through her.

## Recommended Mysteries {#recommended-mysteries}

Any.

## Oracle's Curse {#oracle-s-curse}

A possessed oracle must choose the [haunted](ref/oraclecurse/haunted) or
[tongues](ref/oraclecurse/tongues) curse at 1st level.

## Bonus Spells {#bonus-spells}

_ventriloquism_ (1st), _spider climb_ (4th), _screech_ (6th), _sleepwalk_ (8th), _telekinesis_
(10th), _animate objects_ (12th), _divine vessel_ (16th). These bonus spells replace the oracle's
normal mystery bonus spells at these levels.

## Revelations {#revelations}

A possessed oracle must take the following revelation at 1st level.

## Two Minds (Su) {#two-minds}

You gain a +2 bonus on Will saves against enchantment spells or effects. At 7th level, you may
reroll a failed Will save once per day as an immediate action. You must take the second result, even
if it is worse.
