+++
id = "ref/umr/split"
kind = "rule"
title = "Split"
source_ids = ["bestiary-3", "bestiary-2", "bestiary-5"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "split", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-3"
page = "299"
[[sources]]
publication = "bestiary-2"
page = "302"
[[sources]]
publication = "bestiary-5"
page = "300"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Certain attacks split it into two, each with half hp. No split below the listed hit points.", written = true }
+++

## Split (Ex)

The creature splits into two identical copies of itself if subject to certain attacks or effects.
Each copy has half the original's current hit points (rounded down). A creature reduced below the
listed hit points cannot be further split and can be killed normally.

**Format:** split (piercing and slashing, 10 hp)

**Location:** Defensive Abilities
