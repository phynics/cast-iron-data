+++
id = "ref/carried/advanced-race-guide/races/halflings/alternate-racial-rules/alternate-racial-traits/underfoot"
kind = "racial_trait"
title = "Underfoot"
source_ids = ["advanced-race-guide"]
section = ["Races", "Halflings", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Halflings/Alternate Racial Rules/Alternate Racial Traits/Underfoot", path = "advanced_race_guide/racial_trait/halfling/underfoot.json" },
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
  { race = "ref/race/halfling", replaces = ["halfling-luck"] },
]
+++

Halflings must train hard to effectively fight bigger opponents. Halflings with this racial trait
gain a +1 dodge bonus to AC against foes larger than themselves and a +1 bonus on Reflex saving
throws to avoid trample attacks. This racial trait replaces halfling luck.
