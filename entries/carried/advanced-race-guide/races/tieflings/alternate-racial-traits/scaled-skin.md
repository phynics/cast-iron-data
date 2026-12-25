+++
id = "ref/carried/advanced-race-guide/races/tieflings/alternate-racial-traits/scaled-skin"
kind = "racial_trait"
title = "Scaled Skin"
source_ids = ["advanced-race-guide"]
section = ["Races", "Tieflings", "Alternate Racial Traits"]
tags = ["alternate", "tiefling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Tieflings/Alternate Racial Traits/Scaled Skin", path = "advanced_race_guide/racial_trait/tiefling/scaled_skin.json" },
]
relations = [
  { kind = "part", target = "ref/race/tiefling", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "169"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/tiefling", replaces = ["fiendish-resistance"] },
]
+++

The skin of these tieflings provides some energy resistance, but is also as hard as armor. Choose
one of the following energy types: cold, electricity, or fire. A tiefling with this trait gains
resistance 5 in the chosen energy type and also gains a +1 natural armor bonus to AC. This racial
trait replaces fiendish resistance.
