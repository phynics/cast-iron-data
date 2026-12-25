+++
id = "ref/carried/advanced-race-guide/races/halflings/alternate-racial-rules/alternate-racial-traits/fleet-of-foot"
kind = "racial_trait"
title = "Fleet of Foot"
source_ids = ["advanced-race-guide"]
section = ["Races", "Halflings", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Halflings/Alternate Racial Rules/Alternate Racial Traits/Fleet of Foot", path = "advanced_race_guide/racial_trait/halfling/fleet_of_foot.json" },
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
  { race = "ref/race/halfling", replaces = ["slow-speed", "sure-footed"] },
]
gives = { speeds = { land = 30 } }
+++

Some halflings are quicker than their kin but less cautious. Halflings with this racial trait move
at normal speed and have a base speed of 30 feet. This racial trait replaces slow speed and
sure-footed.
