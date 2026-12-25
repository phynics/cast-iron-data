+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/lorekeeper"
kind = "racial_trait"
title = "Lorekeeper"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Lorekeeper", path = "advanced_race_guide/racial_trait/dwarf/lorekeeper.json" },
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
  { race = "ref/race/dwarf", replaces = ["greed"] },
]
+++

Dwarves keep extensive records about their history and the world around them. Dwarves with this
racial trait receive a +2 racial bonus on Knowledge (history) checks that pertain to dwarves or
their enemies. They can make such skill checks untrained. This racial trait replaces greed.
