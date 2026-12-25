+++
id = "ref/carried/advanced-race-guide/races/oreads/alternate-racial-traits/ferrous-growth"
kind = "racial_trait"
title = "Ferrous Growth"
source_ids = ["advanced-race-guide"]
section = ["Races", "Oreads", "Alternate Racial Traits"]
tags = ["alternate", "oread"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Oreads/Alternate Racial Traits/Ferrous Growth", path = "advanced_race_guide/racial_trait/oread/ferrous_growth.json" },
]
relations = [
  { kind = "part", target = "ref/race/oread", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "144"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/oread", replaces = ["spell-like-ability"] },
]
+++

Oreads with this racial trait learn how to mimic the magic of their shaitan ancestors. Once per day,
such an oread can cause a touched piece of nonmagical iron or steel to grow into an object up to 10
pounds in weight, such as a sword, crowbar, or light steel shield. This object remains in this form
for 10 minutes or until broken or destroyed, at which point it shrinks back to its original size and
shape. This racial trait replaces the [spell-like ability](ref/umr/spell-like-abilities) racial
trait.
