+++
id = "ref/carried/advanced-players-guide/rules/races/gnomes/alternate-racial-traits/master-tinker"
kind = "racial_trait"
title = "Master Tinker"
source_ids = ["advanced-players-guide"]
section = ["Rules", "Races", "Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Players Guide/Rules/Races/Gnomes/Alternate Racial Traits/Master Tinker", path = "advanced_players_guide/racial_trait/gnome/master_tinker.json" },
]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "advanced-players-guide"
page = "15"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["defensive-training", "hatred"] },
]
+++

Gnomes experiment with all manner of mechanical devices. Gnomes with this racial trait gain a +1
bonus on Disable Device and Knowledge (engineering) checks. They are treated as proficient with any
weapon they have personally crafted. This racial trait replaces the defensive training and hatred
racial traits.
