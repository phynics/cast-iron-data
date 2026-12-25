+++
id = "ref/carried/advanced-race-guide/races/hobgoblins/alternate-racial-traits/slave-hunter"
kind = "racial_trait"
title = "Slave Hunter"
source_ids = ["advanced-race-guide"]
section = ["Races", "Hobgoblins", "Alternate Racial Traits"]
tags = ["alternate", "hobgoblin"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Hobgoblins/Alternate Racial Traits/Slave Hunter", path = "advanced_race_guide/racial_trait/hobgoblin/slave_hunter.json" },
]
relations = [
  { kind = "part", target = "ref/race/hobgoblin", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "121"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/hobgoblin", replaces = ["sneaky"] },
]
+++

Hobgoblin slavers excel at tracking down runaway slaves and surviving in filthy conditions.
Hobgoblins with this racial trait gain a +2 racial bonus on Survival checks and a +2 racial bonus on
Fortitude saves against disease. This racial trait replaces sneaky.
