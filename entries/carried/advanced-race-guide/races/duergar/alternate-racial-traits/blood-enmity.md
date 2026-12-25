+++
id = "ref/carried/advanced-race-guide/races/duergar/alternate-racial-traits/blood-enmity"
kind = "racial_trait"
title = "Blood Enmity"
source_ids = ["advanced-race-guide"]
section = ["Races", "Duergar", "Alternate Racial Traits"]
tags = ["alternate", "duergar"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Duergar/Alternate Racial Traits/Blood Enmity", path = "advanced_race_guide/racial_trait/duergar/blood_enmity.json" },
]
relations = [
  { kind = "part", target = "ref/race/duergar", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "186"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/duergar", changes = ["spell-like-abilities"], note = "Replaces only invisibility." },
]
+++

Duergar have long warred against their dwarven cousins and the hated drow. Duergar with this racial
trait receive a +1 racial bonus on attack rolls against humanoid creatures of the dwarf or elf
subtypes. This racial trait replaces the _invisibility_
[spell-like ability](ref/umr/spell-like-abilities).
