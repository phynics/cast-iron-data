+++
id = "ref/racial-trait/gnome/alternate-racial-traits/bleachling"
kind = "racial_trait"
title = "Bleachling"
source_ids = ["legacy-of-the-first-world"]
section = ["Races", "Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "6"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["obsessive"], changes = ["gnome-magic"] },
]
+++

Gnomes who have survived the Bleaching are immune to effects of the Bleaching thereafter. These
gnomes gain two favored classes: druid, and their choice of any other class. They lose all
spell-like abilities granted by the gnome magic racial trait except
_[speak with animals](ref/spell/speak-with-animals)_, but they can use their _speak with animals_
spell-like ability three times per day. This racial ability replaces obsessive and alters gnome
magic.
