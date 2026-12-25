+++
id = "ref/racial-trait/kitsune/alternate-racial-traits/keen-kitsune"
kind = "racial_trait"
title = "Keen Kitsune"
source_ids = ["blood-of-the-beast"]
section = ["Races", "Kitsune", "Alternate Racial Traits"]
tags = ["alternate", "kitsune"]
relations = [
  { kind = "part", target = "ref/race/kitsune", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-beast"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/kitsune", changes = ["ability-scores"], gives = { ability_modifiers = { strength = -2, dexterity = 2, intelligence = 2 } } },
]
+++

Although amiable, kitsune are notoriously clever and cunning, often far more than they seem. Such
characters gain a +2 bonus to Dexterity and Intelligence instead of Dexterity and Charisma. This
racial trait alters the kitsune's ability score modifiers.
