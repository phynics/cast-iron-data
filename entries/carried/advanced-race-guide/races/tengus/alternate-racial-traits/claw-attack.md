+++
id = "ref/carried/advanced-race-guide/races/tengus/alternate-racial-traits/claw-attack"
kind = "racial_trait"
title = "Claw Attack"
source_ids = ["advanced-race-guide"]
section = ["Races", "Tengus", "Alternate Racial Traits"]
tags = ["alternate", "tengu"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Tengus/Alternate Racial Traits/Claw Attack", path = "advanced_race_guide/racial_trait/tengu/claw_attack.json" },
]
relations = [
  { kind = "part", target = "ref/race/tengu", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "163"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/tengu", replaces = ["swordtrained"] },
]
+++

Tengus with this racial trait have learned to use their claws as natural weapons. They gain two claw
attacks as primary natural attacks that deal 1d3 points of damage, and are treated as having the
Improved Unarmed Strike feat for the purpose of qualifying for other feats. This racial trait
replaces swordtrained.
