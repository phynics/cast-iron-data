+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/minesight"
kind = "racial_trait"
title = "Minesight"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Minesight", path = "advanced_race_guide/racial_trait/dwarf/minesight.json" },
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
  { race = "ref/race/dwarf", replaces = ["darkvision"] },
]
gives = { senses = [{ sense = "darkvision", range = 90 }] }
+++

Dwarves with this racial trait increase the range of their [darkvision](ref/rule/darkvision) to 90
feet; however, they are automatically dazzled in bright light and take a –2 penalty on saving throws
against effects with the light descriptor. This racial trait replaces darkvision.
