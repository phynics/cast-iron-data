+++
id = "ref/racial-trait/vine-leshy/alternate-racial-traits/agile"
kind = "racial_trait"
title = "Agile"
source_ids = ["ultimate-wilderness"]
section = ["Races", "Vine Leshys", "Alternate Racial Traits"]
tags = ["alternate", "vine leshy"]
relations = [
  { kind = "part", target = "ref/race/vine-leshy", label = "alternate" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "21"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/vine-leshy", changes = ["ability-scores"], gives = { ability_modifiers = { dexterity = 2, intelligence = -2, wisdom = 2 } } },
]
+++

Agile vine leshys are quicker but less tough than a typical vine leshy. Replace the leshy's +2
racial bonus to Constitution with a +2 racial bonus to Dexterity.

This alters the vine leshy's ability scores.
