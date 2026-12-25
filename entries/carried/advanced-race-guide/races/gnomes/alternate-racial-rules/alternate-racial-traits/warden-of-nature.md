+++
id = "ref/carried/advanced-race-guide/races/gnomes/alternate-racial-rules/alternate-racial-traits/warden-of-nature"
kind = "racial_trait"
title = "Warden of Nature"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gnomes", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gnomes/Alternate Racial Rules/Alternate Racial Traits/Warden of Nature", path = "advanced_race_guide/racial_trait/gnome/warden_of_nature.json" },
]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "33"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["defensive-training", "hatred"] },
]
+++

Gnomes must often protect their homes against unnatural or pestilential infestations. Gnomes with
this racial trait gain a +2 dodge bonus to AC against aberrations, oozes, and vermin, and a +1 bonus
on attack rolls against them because of their special training. This racial trait replaces defensive
training and hatred.
