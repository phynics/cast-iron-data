+++
id = "ref/carried/advanced-race-guide/races/changelings/alternate-racial-traits/mist-child"
kind = "racial_trait"
title = "Mist Child"
source_ids = ["advanced-race-guide"]
section = ["Races", "Changelings", "Alternate Racial Traits"]
tags = ["alternate", "changeling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Changelings/Alternate Racial Traits/Mist Child", path = "advanced_race_guide/racial_trait/changeling/mist_child.json" },
]
relations = [
  { kind = "part", target = "ref/race/changeling", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "184"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/changeling", replaces = ["hag-racial-trait"], note = "Replaces the hulking changeling trait." },
]
+++

When the changeling has concealment or total concealment, the miss chance of attacks against her
increases by 5%. This racial trait replaces hulking changeling.
