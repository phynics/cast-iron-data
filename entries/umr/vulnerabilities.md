+++
id = "ref/umr/vulnerabilities"
kind = "rule"
title = "Vulnerabilities"
source_ids = ["bestiary-5", "bestiary-6", "bestiary", "bestiary-2", "bestiary-3", "bestiary-4"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vulnerabilities", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "301"
[[sources]]
publication = "bestiary-6"
page = "300"
[[sources]]
publication = "bestiary"
page = "305"
[[sources]]
publication = "bestiary-2"
page = "303"
[[sources]]
publication = "bestiary-3"
page = "301"
[[sources]]
publication = "bestiary-4"
page = "301"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Takes +50% damage from the listed energy type. Non-energy: -4 on saves against it.", written = true }
+++

## Vulnerabilities (Ex or Su)

A creature with a vulnerability takes half again as much damage (+50%) from a specific energy type,
regardless of whether a saving throw is allowed or the save is a success or failure. Creatures with
a vulnerability that is not an energy type instead take a -4 penalty on saves against spells and
effects that cause or use the listed vulnerability (such as spells with the light descriptor). Some
creatures might suffer additional effects, as noted in their descriptions.

**Format:** vulnerable to fire

**Location:** Weaknesses
