+++
id = "ref/racial-trait/halfling/alternate-racial-traits/underfoot-dodger"
kind = "racial_trait"
title = "Underfoot Dodger"
source_ids = ["heroes-of-the-streets"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "heroes-of-the-streets"
page = "9"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["fearless", "weapon-familiarity"] },
]
+++

City-dwelling halflings do not treat crowd squares as difficult terrain and they gain a +5 bonus on
Acrobatics checks to move through the spaces of larger foes. This racial trait replaces fearless and
weapon familiarity.
