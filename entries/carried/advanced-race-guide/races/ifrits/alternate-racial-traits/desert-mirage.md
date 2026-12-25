+++
id = "ref/carried/advanced-race-guide/races/ifrits/alternate-racial-traits/desert-mirage"
kind = "racial_trait"
title = "Desert Mirage"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ifrits", "Alternate Racial Traits"]
tags = ["alternate", "ifrit"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ifrits/Alternate Racial Traits/Desert Mirage", path = "advanced_race_guide/racial_trait/ifrit/desert_mirage.json" },
]
relations = [
  { kind = "part", target = "ref/race/ifrit", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "126"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ifrit", replaces = ["fire-affinity"] },
]
+++

Ifrits thrive in the deserts of the world, where their keen instincts and resistance to heat give
them a huge edge over their competitors. Those with this trait gain a +2 racial bonus on Stealth
checks in desert environments and on saves to resist starvation and thirst. This racial trait
replaces fire affinity.
