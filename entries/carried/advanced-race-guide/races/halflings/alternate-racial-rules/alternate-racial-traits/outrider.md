+++
id = "ref/carried/advanced-race-guide/races/halflings/alternate-racial-rules/alternate-racial-traits/outrider"
kind = "racial_trait"
title = "Outrider"
source_ids = ["advanced-race-guide"]
section = ["Races", "Halflings", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Halflings/Alternate Racial Rules/Alternate Racial Traits/Outrider", path = "advanced_race_guide/racial_trait/halfling/outrider.json" },
]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "62"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["sure-footed"] },
]
+++

Some halflings specialize in mounted combat. Halflings with this racial trait gain a +2 bonus on
Handle Animal and Ride checks. This racial trait replaces sure-footed.
