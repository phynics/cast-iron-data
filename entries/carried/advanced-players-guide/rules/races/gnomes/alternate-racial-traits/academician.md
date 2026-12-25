+++
id = "ref/carried/advanced-players-guide/rules/races/gnomes/alternate-racial-traits/academician"
kind = "racial_trait"
title = "Academician"
source_ids = ["advanced-players-guide"]
section = ["Rules", "Races", "Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Players Guide/Rules/Races/Gnomes/Alternate Racial Traits/Academician", path = "advanced_players_guide/racial_trait/gnome/academician.json" },
]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "advanced-players-guide"
page = "14"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["obsessive"] },
]
+++

Some gnomes are more academically inclined than their kin. Gnomes with this racial trait gain a +2
bonus on any one Knowledge skill. This racial trait replaces the obsessive racial trait.
