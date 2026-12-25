+++
id = "ref/carried/advanced-race-guide/races/dhampirs/alternate-racial-traits/dayborn"
kind = "racial_trait"
title = "Dayborn"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dhampirs", "Alternate Racial Traits"]
tags = ["alternate", "dhampir"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dhampirs/Alternate Racial Traits/Dayborn", path = "advanced_race_guide/racial_trait/dhampir/dayborn.json" },
]
relations = [
  { kind = "part", target = "ref/race/dhampir", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "97"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dhampir", replaces = ["light-sensitivity", "spell-like-ability"] },
]
+++

A few fortunate dhampirs were born during the day under the blessings of priests, and their blood
has weaker ties to their undead bloodline than others of their kind. Such dhampirs are unhindered by
daylight and lose the light sensitivity racial trait. This racial trait replaces the
[spell-like ability](ref/umr/spell-like-abilities) racial trait.
