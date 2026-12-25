+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/rock-stepper"
kind = "racial_trait"
title = "Rock Stepper"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Rock Stepper", path = "advanced_race_guide/racial_trait/dwarf/rock_stepper.json" },
]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["stonecunning"] },
]
+++

Dwarves with this racial trait can skillfully negotiate rocky terrain. They can ignore difficult
terrain created by rubble, broken ground, or steep stairs when they take a 5-foot step. This racial
trait replaces stonecunning.
