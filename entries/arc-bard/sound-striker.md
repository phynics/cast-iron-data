+++
id = "ref/arc-bard/sound-striker"
kind = "archetype"
title = "Sound Striker"
aon = "ArchetypeDisplay.aspx?FixedName=Bard%20Sound%20Striker"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sound_striker", path = "json/archetypes_bard2.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/bard" },
]
[[sources]]
publication = "ultimate-magic"
page = "27"

[fields]
kind = "archetype"
features = [
  { anchor = "bardic-performance" },
  { anchor = "wordstrike", level = 3 },
  { anchor = "weird-words", level = 6 },
]
trades = [
  { replaces = "Inspire competence", feature = "bardic-performance", power = "inspire competence", by = ["wordstrike"] },
  { replaces = "Suggestion", feature = "bardic-performance", power = "suggestion", by = ["weird-words"] },
]
+++

They say that words can cut deeper than any blade, and the sound striker proves this true. Using
music and words as a weapon, he can focus his performances into a deadly delivery.

## Bardic Performance {#bardic-performance}

A sound striker gains the following type of bardic performance. Neither performance can be performed
more quickly than a standard action.

## Wordstrike (Su) {#wordstrike}

At 3rd level, the sound striker bard can spend 1 round of bardic performance as a standard action to
direct a burst of sonically charged words at a creature or object. This performance deals 1d4 points
of damage plus the bard's level to an object, or half this damage to a living creature. This
performance replaces inspire competence.

## Weird Words (Su) {#weird-words}

At 6th level the bard can start a performance that is always a standard action to speak up to one
word per 4 bard levels laden with sonic energy. Each word deals 4d6 points of sonic damage as a
ranged touch attack with a range of 30 feet. The bard adds his Charisma modifier on damage rolls
with weird words. Multiple words that strike the same target stack into a single powerful attack,
applying energy resistance and bonuses on damage rolls only once. The bard can target all words at
the same or different targets, but he unleashes all words simultaneously. Each word costs 1 round of
bardic performance. This performance replaces _suggestion_.
