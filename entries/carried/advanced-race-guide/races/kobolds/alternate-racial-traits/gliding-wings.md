+++
id = "ref/carried/advanced-race-guide/races/kobolds/alternate-racial-traits/gliding-wings"
kind = "racial_trait"
title = "Gliding Wings"
source_ids = ["advanced-race-guide"]
section = ["Races", "Kobolds", "Alternate Racial Traits"]
tags = ["alternate", "kobold"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Kobolds/Alternate Racial Traits/Gliding Wings", path = "advanced_race_guide/racial_trait/kobold/gliding_wings.json" },
]
relations = [
  { kind = "part", target = "ref/race/kobold", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "133"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/kobold", replaces = ["crafty"] },
]
+++

Some kobolds are born with wings that, while too weak for actual flying, do allow them to fall at a
very slow and safe pace. A kobold with wings can use them to glide. It can make a DC 15 Fly check to
fall safely from any height without taking falling damage, as if using
_[feather fall](ref/spell/feather-fall)_. When falling safely, it may make an additional DC 15 Fly
check to glide, moving 5 feet laterally for every 20 feet it falls. This racial trait replaces
crafty.
