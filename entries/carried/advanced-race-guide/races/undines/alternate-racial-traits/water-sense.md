+++
id = "ref/carried/advanced-race-guide/races/undines/alternate-racial-traits/water-sense"
kind = "racial_trait"
title = "Water Sense"
source_ids = ["advanced-race-guide"]
section = ["Races", "Undines", "Alternate Racial Traits"]
tags = ["alternate", "undine"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Undines/Alternate Racial Traits/Water Sense", path = "advanced_race_guide/racial_trait/undine/water_sense.json" },
]
relations = [
  { kind = "part", target = "ref/race/undine", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "176"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/undine", replaces = ["energy-resistance"], note = "Blindsense 30 feet against creatures in contact with the same body of water." },
]
+++

Undines with this racial trait can sense vibrations in water, granting them
[blindsense](ref/rule/blindsight-and-blindsense) 30 feet against creatures in contact with the same
body of water. This racial trait replaces energy resistance.
