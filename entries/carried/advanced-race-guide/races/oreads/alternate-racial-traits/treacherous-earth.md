+++
id = "ref/carried/advanced-race-guide/races/oreads/alternate-racial-traits/treacherous-earth"
kind = "racial_trait"
title = "Treacherous Earth"
source_ids = ["advanced-race-guide"]
section = ["Races", "Oreads", "Alternate Racial Traits"]
tags = ["alternate", "oread"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Oreads/Alternate Racial Traits/Treacherous Earth", path = "advanced_race_guide/racial_trait/oread/treacherous_earth.json" },
]
relations = [
  { kind = "part", target = "ref/race/oread", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "145"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/oread", replaces = ["spell-like-ability"] },
]
+++

Once per day, an oread with this racial trait can will the earth to rumble and shift, transforming a
10-foot-radius patch of earth, unworked stone, or sand into an area of difficult terrain, centered
on an area the oread touches. This lasts for a number of minutes equal to the oread's level, after
which the ground returns to normal. This racial trait replaces the
[spell-like ability](ref/umr/spell-like-abilities) racial trait.
