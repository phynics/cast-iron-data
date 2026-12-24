+++
id = "ref/arc-companion/augmented-companion"
kind = "archetype"
title = "Augmented Companion"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "augmented_companion", path = "json/archetypes_COMPANION.json" },
]
relations = [
  { kind = "archetype", target = "ref/sidekick/animal-companion" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "186"

[fields]
kind = "archetype"
features = [
  { anchor = "not-quite-animal" },
  { anchor = "augmented-body" },
  { anchor = "augmented-sight" },
  { anchor = "constructed-form", level = 6 },
]
trades = [
  { replaces = "Share Spells", feature = "share-spells", by = ["augmented-sight"] },
  { replaces = "Devotion", feature = "devotion", by = ["constructed-form"] },
]
+++

Augmented companions have suffered an injury, such as the loss of a wing, and parts of their bodies
have been replaced by a master construct crafter. This procedure grants them unusual abilities.

## Not Quite Animal {#not-quite-animal}

The DC to use Handle Animal on an augmented companion is 5 higher, as if it were a nonanimal with an
Intelligence score of 1 or 2.

## Augmented Body (Ex) {#augmented-body}

An augmented companion heals only [half](ref/misc/fractions-and-rounding) as much as normal from
positive energy healing effects but also heals half the usual amount from effects that specifically
heal constructs.

## Augmented Sight (Ex) {#augmented-sight}

An augmented companion gains [low-light vision](ref/rule/low-light-vision) and
[darkvision](ref/rule/darkvision) to a range of 60 feet.

This replaces share spells.

## Constructed Form (Ex) {#constructed-form}

At 6th level, an augmented companion gains a +4 morale bonus on Fortitude saves against effects that
could not normally affect objects or constructs, and it takes only half damage from bleed effects.
However, it can be affected by attacks that specifically target constructs.

This replaces devotion.
