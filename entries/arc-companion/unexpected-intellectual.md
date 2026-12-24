+++
id = "ref/arc-companion/unexpected-intellectual"
kind = "archetype"
title = "Unexpected Intellectual"
source_ids = ["wilderness-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unexpected_intellectual", path = "json/archetypes_COMPANION.json" },
]
relations = [
  { kind = "archetype", target = "ref/sidekick/animal-companion" },
]
[[sources]]
publication = "wilderness-origins"
page = "20"

[fields]
kind = "archetype"
features = [
  { anchor = "genius-that-creeps-and-crawls" },
]
trades = [
  { replaces = "Share Spells", feature = "share-spells", by = ["genius-that-creeps-and-crawls"] },
]
+++

Sometimes, when an insect or other vermin is chosen to be an animal companion, it proves cleverer
than expected. On occasion, it proves much cleverer.

## Special Requirement {#special-requirement}

Only vermin companions may become unexpected intellectuals.

## Genius that Creeps and Crawls (Ex) {#genius-that-creeps-and-crawls}

The unexpected intellectual gains an Intelligence score of 2 and can gain skills and feats. It loses
the mindless quality.

This replaces share spells.
