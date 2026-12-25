+++
id = "ref/carried/advanced-race-guide/races/orcs/alternate-racial-traits/smeller"
kind = "racial_trait"
title = "Smeller"
source_ids = ["advanced-race-guide"]
section = ["Races", "Orcs", "Alternate Racial Traits"]
tags = ["alternate", "orc"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Orcs/Alternate Racial Traits/Smeller", path = "advanced_race_guide/racial_trait/orc/smeller.json" },
]
relations = [
  { kind = "part", target = "ref/race/orc", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "139"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/orc", replaces = ["ferocity", "weapon-familiarity"], note = "Half the normal range." },
]
gives = { senses = [{ sense = "scent", range = 15 }] }
+++

Orcs with this racial trait gain a limited scent ability with half the normal range. This racial
trait replaces ferocity and weapon familiarity.
