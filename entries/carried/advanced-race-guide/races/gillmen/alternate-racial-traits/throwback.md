+++
id = "ref/carried/advanced-race-guide/races/gillmen/alternate-racial-traits/throwback"
kind = "racial_trait"
title = "Throwback"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gillmen", "Alternate Racial Traits"]
tags = ["alternate", "gillman"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gillmen/Alternate Racial Traits/Throwback", path = "advanced_race_guide/racial_trait/gillman/throwback.json" },
]
relations = [
  { kind = "part", target = "ref/race/gillman", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "188"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gillman", replaces = ["swim-speed", "amphibious", "water-dependent"], changes = ["aquatic"], gives = { subtypes = ["human"] } },
]
+++

Some gillmen are throwbacks to their land-dwelling human ancestors. Gillmen with this racial trait
do not have the amphibious trait, have the human subtype instead of the aquatic subtype, have no
swim speed or bonuses to the Swim skill, cannot breathe water, and do not have the water dependent
racial trait.
