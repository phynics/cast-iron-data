+++
id = "ref/carried/advanced-race-guide/races/gnomes/alternate-racial-rules/alternate-racial-traits/master-tinker"
kind = "racial_trait"
title = "Master Tinker"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gnomes", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gnomes/Alternate Racial Rules/Alternate Racial Traits/Master Tinker", path = "advanced_race_guide/racial_trait/gnome/master_tinker.json" },
]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "32"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["defensive-training", "hatred"] },
]
+++

Gnomes experiment with all manner of mechanical devices. Gnomes with this racial trait gain a +1
bonus on Disable Device and Knowledge (engineering) checks. They are treated as proficient with any
weapon they have personally crafted. This racial trait replaces defensive training and hatred.
