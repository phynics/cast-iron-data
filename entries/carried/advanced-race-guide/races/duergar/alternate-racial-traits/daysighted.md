+++
id = "ref/carried/advanced-race-guide/races/duergar/alternate-racial-traits/daysighted"
kind = "racial_trait"
title = "Daysighted"
source_ids = ["advanced-race-guide"]
section = ["Races", "Duergar", "Alternate Racial Traits"]
tags = ["alternate", "duergar"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Duergar/Alternate Racial Traits/Daysighted", path = "advanced_race_guide/racial_trait/duergar/daysighted.json" },
]
relations = [
  { kind = "part", target = "ref/race/duergar", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "186"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/duergar", replaces = ["superior-darkvision", "light-sensitivity"], gives = { senses = [{ sense = "darkvision", range = 60 }] } },
]
+++

The cruel light of the sun harms some duergar less than others. Such duergar lack the light
sensitivity racial trait, but have [darkvision](ref/rule/darkvision) of only 60 feet.
