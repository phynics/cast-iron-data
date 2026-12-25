+++
id = "ref/carried/advanced-race-guide/races/tengus/alternate-racial-traits/glide"
kind = "racial_trait"
title = "Glide"
source_ids = ["advanced-race-guide"]
section = ["Races", "Tengus", "Alternate Racial Traits"]
tags = ["alternate", "tengu"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Tengus/Alternate Racial Traits/Glide", path = "advanced_race_guide/racial_trait/tengu/glide.json" },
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
  { race = "ref/race/tengu", replaces = ["gifted-linguist"] },
]
+++

Some tengus can use their feathered arms and legs to glide. Tengus with this racial trait can make a
DC 15 Fly check to fall safely from any height without taking falling damage, as if using
_[feather fall](ref/spell/feather-fall)_. When falling safely, a tengu may make an additional DC 15
Fly check to glide, moving 5 feet laterally for every 20 feet he falls. This racial trait replaces
gifted linguist.
