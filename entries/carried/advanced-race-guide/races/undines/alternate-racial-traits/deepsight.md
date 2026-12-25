+++
id = "ref/carried/advanced-race-guide/races/undines/alternate-racial-traits/deepsight"
kind = "racial_trait"
title = "Deepsight"
source_ids = ["advanced-race-guide"]
section = ["Races", "Undines", "Alternate Racial Traits"]
tags = ["alternate", "undine"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Undines/Alternate Racial Traits/Deepsight", path = "advanced_race_guide/racial_trait/undine/deepsight.json" },
]
relations = [
  { kind = "part", target = "ref/race/undine", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "175"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/undine", replaces = ["darkvision"], note = "Darkvision 120 feet only while underwater." },
]
+++

The eyes of some undines are especially adapted to the lightless depths of the oceans, but not to
air-filled environments. An undine with this racial trait has [darkvision](ref/rule/darkvision) 120
feet when underwater, but otherwise has no darkvision at all. This racial trait replaces darkvision.
