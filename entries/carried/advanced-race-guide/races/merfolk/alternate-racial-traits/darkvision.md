+++
id = "ref/carried/advanced-race-guide/races/merfolk/alternate-racial-traits/darkvision"
kind = "racial_trait"
title = "Darkvision"
source_ids = ["advanced-race-guide"]
section = ["Races", "Merfolk", "Alternate Racial Traits"]
tags = ["alternate", "merfolk"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Merfolk/Alternate Racial Traits/Darkvision", path = "advanced_race_guide/racial_trait/merfolk/darkvision.json" },
]
relations = [
  { kind = "part", target = "ref/race/merfolk", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "194"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/merfolk", replaces = ["low-light-vision"] },
]
gives = { senses = [{ sense = "darkvision", range = 60 }] }
+++

Some merfolk favor the lightless depths over shallower waters. Merfolk with this racial trait gain
darkvision with a range of 60 feet and light sensitivity. This racial trait replaces
[low-light vision](ref/rule/low-light-vision).
