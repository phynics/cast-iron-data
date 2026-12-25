+++
id = "ref/carried/advanced-race-guide/races/fetchlings/alternate-racial-traits/world-walker"
kind = "racial_trait"
title = "World Walker"
source_ids = ["advanced-race-guide"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Fetchlings/Alternate Racial Traits/World Walker", path = "advanced_race_guide/racial_trait/fetchling/world_walker.json" },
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
  { race = "ref/race/fetchling", changes = ["skilled"] },
]
+++

Fetchlings who have spent most of their lives on the Material Plane can become more acclimated to
their new environments. Instead of gaining a +2 racial bonus on Knowledge (planes) checks, these
fetchlings gain a +1 racial bonus on Knowledge (nature) and Knowledge (local) checks. This racial
trait modifies the skilled racial trait.
