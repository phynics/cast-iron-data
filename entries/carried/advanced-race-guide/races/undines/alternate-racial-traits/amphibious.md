+++
id = "ref/carried/advanced-race-guide/races/undines/alternate-racial-traits/amphibious"
kind = "racial_trait"
title = "Amphibious"
source_ids = ["advanced-race-guide"]
section = ["Races", "Undines", "Alternate Racial Traits"]
tags = ["alternate", "undine"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Undines/Alternate Racial Traits/Amphibious", path = "advanced_race_guide/racial_trait/undine/amphibious.json" },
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
  { race = "ref/race/undine", replaces = ["spell-like-ability"] },
]
gives = { subtypes = ["aquatic", "native"] }
+++

Some undines are born with a permanent bond to water. Undines with this racial trait gain the
aquatic subtype and amphibious special quality. This racial trait replaces the
[spell-like ability](ref/umr/spell-like-abilities) racial trait.
