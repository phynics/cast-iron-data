+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/dragon-sight"
kind = "racial_trait"
title = "Dragon Sight"
source_ids = ["legacy-of-dragons"]
section = ["Races", "Half-Orcs", "Draconic Racial Traits", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "legacy-of-dragons"
page = "11"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["darkvision", "intimidating"] },
]
gives = { senses = [{ sense = "darkvision", range = 120 }] }
+++

**Race Point (RP) cost:** 2 RP

Half-orcs with this trait gain some of the keen senses of dragonkind. They have darkvision with a
range of 120 feet. This replaces darkvision and intimidating.
