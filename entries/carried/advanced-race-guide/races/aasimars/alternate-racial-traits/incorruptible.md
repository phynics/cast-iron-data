+++
id = "ref/carried/advanced-race-guide/races/aasimars/alternate-racial-traits/incorruptible"
kind = "racial_trait"
title = "Incorruptible"
source_ids = ["advanced-race-guide"]
section = ["Races", "Aasimars", "Alternate Racial Traits"]
tags = ["alternate", "aasimar"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Aasimars/Alternate Racial Traits/Incorruptible", path = "advanced_race_guide/racial_trait/aasimar/incorruptible.json" },
]
relations = [
  { kind = "part", target = "ref/race/aasimar", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "85"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/aasimar", replaces = ["spell-like-ability"] },
]
+++

Occasionally, aasimars arise with the ability to further ward away evil. Aasimars with this racial
trait can cast _[corruption resistance](ref/spell/corruption-resistance)_ against evil once per day
as a [spell-like ability](ref/umr/spell-like-abilities). If an aasimar uses this ability on herself,
the duration increases to 1 hour per level. This racial trait replaces the spell-like ability racial
trait.
