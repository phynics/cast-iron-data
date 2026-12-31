+++
id = "ref/arc-companion/wrecker"
kind = "archetype"
title = "Wrecker"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "wrecker", path = "json/archetypes_COMPANION.json" },
]
relations = [
  { kind = "archetype", target = "ref/sidekick/animal-companion" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "189"

[fields]
kind = "archetype"
features = [
  { anchor = "destructive-wrecker" },
]
trades = [
  { replaces = "Share Spells", feature = "share-spells", by = ["destructive-wrecker"] },
  { replaces = "Multiattack", feature = "multiattack", by = ["destructive-wrecker"] },
]
+++

Like unruly pets, some companions have a tendency to destroy nearby objects while unsupervised, and
their masters can channel these destructive impulses into an advantage in battle.

## Wrecker Feats {#wrecker-feats}

In addition to the standard feats available to animal companions, a wrecker can select
[Improved Sunder](ref/feat/improved-sunder) and [Greater Sunder](ref/feat/greater-sunder).

## Destructive Wrecker (Ex) {#destructive-wrecker}

A wrecker's natural attacks ignore an inanimate object's first 5 points of
[hardness](ref/rule/breaking-things#sec-smashing-an-object). At 9th level, a wrecker's natural
attacks count as if they were [adamantine](ref/eq-material/adamantine) for the purpose of overcoming
a construct's [damage reduction](ref/rule/damage-reduction).

This replaces share spells and Multiattack.
