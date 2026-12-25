+++
id = "ref/carried/advanced-race-guide/races/merfolk/alternate-racial-traits/strongtail"
kind = "racial_trait"
title = "Strongtail"
source_ids = ["advanced-race-guide"]
section = ["Races", "Merfolk", "Alternate Racial Traits"]
tags = ["alternate", "merfolk"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Merfolk/Alternate Racial Traits/Strongtail", path = "advanced_race_guide/racial_trait/merfolk/strongtail.json" },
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
  { race = "ref/race/merfolk", changes = ["slow-speed"], gives = { speeds = { land = 15, swim = 30 } } },
]
+++

A few merfolk have broad, strong tails that are more suited for land travel than the typical merfolk
tail. Merfolk with this racial trait have a land speed of 15 feet and a swim speed of 30 feet.
