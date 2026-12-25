+++
id = "ref/carried/advanced-race-guide/races/strix/alternate-racial-traits/nimble"
kind = "racial_trait"
title = "Nimble"
source_ids = ["advanced-race-guide"]
section = ["Races", "Strix", "Alternate Racial Traits"]
tags = ["alternate", "strix"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Strix/Alternate Racial Traits/Nimble", path = "advanced_race_guide/racial_trait/strix/nimble.json" },
]
relations = [
  { kind = "part", target = "ref/race/strix", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "200"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/strix", replaces = ["suspicious"] },
]
+++

The strix receives a +1 racial bonus on Reflex saves. This replaces the suspicious racial trait.
