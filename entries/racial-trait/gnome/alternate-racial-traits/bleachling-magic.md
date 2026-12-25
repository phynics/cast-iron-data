+++
id = "ref/racial-trait/gnome/alternate-racial-traits/bleachling-magic"
kind = "racial_trait"
title = "Bleachling Magic"
source_ids = ["heroes-from-the-fringe"]
section = ["Races", "Gnomes", "Bleachlings", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "heroes-from-the-fringe"
page = "16"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["gnome-magic"] },
]
+++

Gnomes with this racial trait treat their caster level as 1 higher for the purposes of divination
spells they cast. Additionally, if the gnome has a Wisdom or Charisma score of 11 or higher, she
also gains the ability to cast _[charm animal](ref/spell/charm-animal)_ as a spell-like ability
three times per day. The caster level for this effect is equal to the gnome's level, and the DC for
these spells is equal to 10 + the spell's level + the gnome's Charisma modifier.

This replaces gnome magic.
