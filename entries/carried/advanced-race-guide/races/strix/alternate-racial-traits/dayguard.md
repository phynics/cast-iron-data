+++
id = "ref/carried/advanced-race-guide/races/strix/alternate-racial-traits/dayguard"
kind = "racial_trait"
title = "Dayguard"
source_ids = ["advanced-race-guide"]
section = ["Races", "Strix", "Alternate Racial Traits"]
tags = ["alternate", "strix"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Strix/Alternate Racial Traits/Dayguard", path = "advanced_race_guide/racial_trait/strix/dayguard.json" },
]
relations = [
  { kind = "part", target = "ref/race/strix", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "200"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/strix", replaces = ["nocturnal"] },
]
+++

Familiar with watching over its tribe during the day, the strix gains a +2 racial bonus on
Perception checks and treats Perception as a class skill. This racial trait replaces nocturnal.
