+++
id = "ref/carried/advanced-race-guide/races/halflings/alternate-racial-rules/alternate-racial-traits/wanderlust"
kind = "racial_trait"
title = "Wanderlust"
source_ids = ["advanced-race-guide"]
section = ["Races", "Halflings", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Halflings/Alternate Racial Rules/Alternate Racial Traits/Wanderlust", path = "advanced_race_guide/racial_trait/halfling/wanderlust.json" },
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
  { race = "ref/race/halfling", replaces = ["fearless", "halfling-luck"] },
]
+++

Halflings love travel and maps. Halflings with this racial trait receive a +2 bonus on Knowledge
(geography) and Survival checks. When casting spells or using abilities that provide or enhance
movement, halflings treat their caster level as +1 higher than normal. This racial trait replaces
fearless and halfling luck.
