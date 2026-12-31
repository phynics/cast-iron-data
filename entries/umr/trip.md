+++
id = "ref/umr/trip"
kind = "rule"
title = "Trip"
source_ids = ["bestiary-5", "bestiary-6", "bestiary", "bestiary-2", "bestiary-3"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "trip", path = "json/umr.json" },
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
page = "302"
[[sources]]
publication = "bestiary-3"
page = "300"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "A listed hit grants a free trip attempt, no AoO. A failed try never trips it in return.", written = true }
+++

## Trip (Ex)

A creature with the trip special attack can attempt to trip its opponent as a free action without
provoking an attack of opportunity if it hits with the specified attack. This free action can be
used off-turn. If the attempt fails, the creature is not tripped in return.

**Format:** trip (bite)

**Location:** individual attacks
