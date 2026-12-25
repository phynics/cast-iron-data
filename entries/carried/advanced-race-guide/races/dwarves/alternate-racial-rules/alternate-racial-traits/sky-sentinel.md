+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/sky-sentinel"
kind = "racial_trait"
title = "Sky Sentinel"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Sky Sentinel", path = "advanced_race_guide/racial_trait/dwarf/sky_sentinel.json" },
]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["defensive-training", "hatred", "stonecunning"] },
]
+++

As creatures with a deep affinity for the ground, dwarves are wary of attacks from above. Enemies on
higher ground gain no attack roll bonus against dwarves with this racial trait, and they gain a +1
racial bonus on attack rolls, a +2 dodge bonus to AC, and a +2 bonus on Perception checks against
flying creatures. This racial trait replaces defensive training, hatred, and stonecunning.
