+++
id = "ref/carried/advanced-race-guide/races/aasimars/alternate-racial-traits/exalted-resistance"
kind = "racial_trait"
title = "Exalted Resistance"
source_ids = ["advanced-race-guide"]
section = ["Races", "Aasimars", "Alternate Racial Traits"]
tags = ["alternate", "aasimar"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Aasimars/Alternate Racial Traits/Exalted Resistance", path = "advanced_race_guide/racial_trait/aasimar/exalted_resistance.json" },
]
relations = [
  { kind = "part", target = "ref/race/aasimar", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "85"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/aasimar", replaces = ["celestial-resistance"] },
]
+++

An aasimar with this racial trait gains [spell resistance](ref/rule/spell-resistance) equal to 5 +
her level against spells and [spell-like abilities](ref/umr/spell-like-abilities) with the evil
descriptor, as well as any spells and spell-like abilities cast by evil outsiders. This racial trait
replaces celestial resistance.
