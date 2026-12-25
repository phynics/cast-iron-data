+++
id = "ref/carried/advanced-race-guide/races/kobolds/alternate-racial-traits/beast-bond"
kind = "racial_trait"
title = "Beast Bond"
source_ids = ["advanced-race-guide"]
section = ["Races", "Kobolds", "Alternate Racial Traits"]
tags = ["alternate", "kobold"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Kobolds/Alternate Racial Traits/Beast Bond", path = "advanced_race_guide/racial_trait/kobold/beast_bond.json" },
]
relations = [
  { kind = "part", target = "ref/race/kobold", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "132"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/kobold", replaces = ["crafty"] },
]
+++

Some kobolds have a talent for training animals and beasts to help them both on and off the
battlefield. Kobolds with this racial trait gain a +2 racial bonus on Handle Animal and Ride checks.
Handle Animal and Ride are always class skills for them. This racial trait replaces crafty.
