+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/giant-hunter"
kind = "racial_trait"
title = "Giant Hunter"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Giant Hunter", path = "advanced_race_guide/racial_trait/dwarf/giant_hunter.json" },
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
  { race = "ref/race/dwarf", replaces = ["hatred"] },
]
+++

Dwarves with this racial trait gain a +1 bonus on attack rolls against humanoids with the giant
subtype. Furthermore, they gain a +2 bonus on Survival checks to find and follow tracks made by
humanoids with the giant subtype. This racial trait replaces the hatred racial trait.
