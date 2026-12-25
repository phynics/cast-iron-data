+++
id = "ref/umr/blood-drain"
kind = "rule"
title = "Blood Drain"
source_ids = ["bestiary-5", "bestiary-6", "bestiary-2", "bestiary-3", "bestiary-4"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blood_drain", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "290"
[[sources]]
publication = "bestiary-6"
page = "291"
[[sources]]
publication = "bestiary-2"
page = "294"
[[sources]]
publication = "bestiary-3"
page = "292"
[[sources]]
publication = "bestiary-4"
page = "290"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Deals Con damage to a grappled foe as its turn ends. The amount is listed by creature.", written = true }
+++

## Blood Drain (Ex)

The creature drains blood at the end of its turn if it grapples a foe, dealing
[Constitution damage](ref/rule/ability-damage-drain).

**Format:** blood drain (1d2 Con)

**Location:** Special Attacks
