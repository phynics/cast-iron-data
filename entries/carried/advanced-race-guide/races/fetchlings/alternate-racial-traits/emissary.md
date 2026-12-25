+++
id = "ref/carried/advanced-race-guide/races/fetchlings/alternate-racial-traits/emissary"
kind = "racial_trait"
title = "Emissary"
source_ids = ["advanced-race-guide"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Fetchlings/Alternate Racial Traits/Emissary", path = "advanced_race_guide/racial_trait/fetchling/emissary.json" },
]
relations = [
  { kind = "part", target = "ref/race/fetchling", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "108"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/fetchling", replaces = ["shadow-blending"] },
]
+++

Rare fetchlings excel in the role of emissary between the Shadow Plane and the Material Plane. Once
per day, such a fetchling can roll twice when making a Bluff or Diplomacy check and take the better
roll. This racial trait replaces shadow blending.
