+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/deep-warrior"
kind = "racial_trait"
title = "Deep Warrior"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Deep Warrior", path = "advanced_race_guide/racial_trait/dwarf/deep_warrior.json" },
]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "11"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["defensive-training"] },
]
+++

Dwarves with this racial trait grew up facing the abominations that live deep beneath the surface.
They receive a +2 dodge bonus to AC against monsters of the aberration type and a +2 racial bonus on
combat maneuver checks made to grapple such creatures (or to continue a grapple). This racial trait
replaces defensive training.
