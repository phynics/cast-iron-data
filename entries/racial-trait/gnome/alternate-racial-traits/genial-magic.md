+++
id = "ref/racial-trait/gnome/alternate-racial-traits/genial-magic"
kind = "racial_trait"
title = "Genial Magic"
source_ids = ["heroes-of-the-high-court"]
section = ["Races", "Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "heroes-of-the-high-court"
page = "15"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["gnome-magic"] },
]
+++

Gnomes with this racial trait add 1 to the DC of saving throws against enchantment spells that they
cast. Gnomes with Charisma scores of 11 or higher also gain the following spell-like abilities:
1/day—_[charm person](ref/spell/charm-person)_, _[guidance](ref/spell/guidance)_,
_[message](ref/spell/message)_, and _[prestidigitation](ref/spell/prestidigitation)_. The caster
level for these effects is equal to the gnome's level. The DC for these spells is equal to 10 + the
spell's level + the gnome's Charisma modifier. This racial trait replaces gnome magic.
