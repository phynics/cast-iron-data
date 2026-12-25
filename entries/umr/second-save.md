+++
id = "ref/umr/second-save"
kind = "rule"
title = "Second Save"
source_ids = ["mythic-adventures", "bestiary-5"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "second_save", path = "json/umr.json" },
]
[[sources]]
publication = "mythic-adventures"
page = "228"
[[sources]]
publication = "bestiary-5"
page = "299"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "After failing a save, gets one retry on its next turn. Free; only effects lasting over 1 round.", written = true }
+++

## Second Save (Ex) \[Mythic\]

Whenever the creature fails a saving throw against an effect with a duration greater than 1 round,
it can keep trying to shake off the effect. At the start of its turn, if it's still affected, it can
attempt the save one more time as a free action. If this save succeeds, the effect affects the
creature as if it had succeeded at its initial saving throw. If the effect already allows another
saving throw on a later turn to break the effect (such as for hold monster), this ability is in
addition to the extra saving throw from the effect.

**Format:** second save

**Location:** After saving throws
