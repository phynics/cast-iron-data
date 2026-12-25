+++
id = "ref/carried/advanced-race-guide/races/gnomes/alternate-racial-rules/alternate-racial-traits/explorer"
kind = "racial_trait"
title = "Explorer"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gnomes", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gnomes/Alternate Racial Rules/Alternate Racial Traits/Explorer", path = "advanced_race_guide/racial_trait/gnome/explorer.json" },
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
  { race = "ref/race/gnome", replaces = ["hatred", "obsessive"] },
]
+++

Many gnomes are obsessed with seeing as much of the world as possible, rather than perfecting some
specific talent or vocation. These gnomes gain a +2 racial bonus on Climb checks and checks for one
Knowledge skill of their choice. This racial trait replaces hatred and obsessive.
