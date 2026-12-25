+++
id = "ref/racial-trait/gnome/alternate-racial-traits/fey-magic"
kind = "racial_trait"
title = "Fey Magic"
source_ids = ["heroes-from-the-fringe"]
section = ["Races", "Gnomes", "First World Gnomes", "Alternate Racial Traits"]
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
  { race = "ref/race/gnome", replaces = ["gnome-magic", "illusion-resistance", "obsessive"] },
]
+++

Gnomes with this racial trait increase the DC of spells of the compulsion subschool they cast by 1.
Additionally, if the gnome has a Charisma score of 11 or higher, she also gains the following
spell-like abilities: 1/day—_[charm person](ref/spell/charm-person)_,
_[dancing lights](ref/spell/dancing-lights)_, _[entangle](ref/spell/entangle)_, and
_[prestidigitation](ref/spell/prestidigitation)_. The caster level for these effects is equal to the
gnome's level. The DC for these spells is equal to 10 + the spell's level + the gnome's Charisma
modifier.

This replaces gnome magic, illusion resistance, and obsessive.
