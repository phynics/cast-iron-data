+++
id = "ref/carried/advanced-race-guide/races/fetchlings/alternate-racial-traits/shadow-magic"
kind = "racial_trait"
title = "Shadow Magic"
source_ids = ["advanced-race-guide"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Fetchlings/Alternate Racial Traits/Shadow Magic", path = "advanced_race_guide/racial_trait/fetchling/shadow_magic.json" },
]
relations = [
  { kind = "part", target = "ref/race/fetchling", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "109"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/fetchling", replaces = ["skilled"] },
]
+++

Fetchlings who spend their time studying the subtle magic of their adopted plane gain arcane
insights on the use of shadow spells. These fetchlings gain a +1 racial bonus to the DC of any
illusion (shadow) spells they cast. This racial trait replaces the skilled racial trait.
