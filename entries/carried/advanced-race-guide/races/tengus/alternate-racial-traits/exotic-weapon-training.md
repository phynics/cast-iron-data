+++
id = "ref/carried/advanced-race-guide/races/tengus/alternate-racial-traits/exotic-weapon-training"
kind = "racial_trait"
title = "Exotic Weapon Training"
source_ids = ["advanced-race-guide"]
section = ["Races", "Tengus", "Alternate Racial Traits"]
tags = ["alternate", "tengu"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Tengus/Alternate Racial Traits/Exotic Weapon Training", path = "advanced_race_guide/racial_trait/tengu/exotic_weapon_training.json" },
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

Instead of swords, some tengus are trained in exotic weaponry. Such tengus choose a number of
eastern weapons equal to 3 + their Intelligence bonus, and gain proficiency with these weapons. This
racial trait replaces swordtrained.
