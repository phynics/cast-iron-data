+++
id = "ref/carried/advanced-race-guide/races/ifrits/alternate-racial-traits/wildfire-heart"
kind = "racial_trait"
title = "Wildfire Heart"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ifrits", "Alternate Racial Traits"]
tags = ["alternate", "ifrit"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ifrits/Alternate Racial Traits/Wildfire Heart", path = "advanced_race_guide/racial_trait/ifrit/wildfire_heart.json" },
]
relations = [
  { kind = "part", target = "ref/race/ifrit", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "127"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ifrit", replaces = ["energy-resistance"] },
]
+++

Ifrits with this trait are as swift and dangerous as a blazing wildfire. They gain a +4 racial bonus
on initiative checks. This racial trait replaces energy resistance.
