+++
id = "ref/carried/advanced-race-guide/races/elves/alternate-racial-rules/alternate-racial-traits/elemental-resistance"
kind = "racial_trait"
title = "Elemental Resistance"
source_ids = ["advanced-race-guide"]
section = ["Races", "Elves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Elves/Alternate Racial Rules/Alternate Racial Traits/Elemental Resistance", path = "advanced_race_guide/racial_trait/elf/elemental_resistance.json" },
]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "22"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["elven-immunities"] },
]
+++

Elves who dwell in the most extreme environments, from arctic wastelands to volcanic plains, develop
natural resistance to the dangers of their homelands over the course of a few generations. Elves
with this racial trait gain elemental resistance 5 to acid, cold, electricity, or fire. This choice
is made at character creation, and once made it cannot be changed. This racial trait replaces elven
immunities.
