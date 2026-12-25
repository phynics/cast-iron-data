+++
id = "ref/carried/advanced-race-guide/races/drow/alternate-racial-traits/surface-infiltrator"
kind = "racial_trait"
title = "Surface Infiltrator"
source_ids = ["advanced-race-guide"]
section = ["Races", "Drow", "Alternate Racial Traits"]
tags = ["alternate", "drow"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Drow/Alternate Racial Traits/Surface Infiltrator", path = "advanced_race_guide/racial_trait/drow/surface_infiltrator.json" },
]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "103"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["superior-darkvision", "light-blindness"], gives = { senses = [{ sense = "low-light vision" }] } },
]
+++

Some drow dwell close to the surface lands, either because they serve drow causes or they were
exiled. Drow with this racial trait gain [low-light vision](ref/rule/low-light-vision), allowing
them to see twice as far as humans in conditions of dim light. This racial trait replaces the
[darkvision](ref/rule/darkvision) and light blindness racial traits.
