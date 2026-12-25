+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/viscous-blood"
kind = "racial_trait"
title = "Viscous Blood"
source_ids = ["horror-adventures"]
section = ["Races", "Dwarves", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "38"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["hardy"] },
]
+++

Dwarves with this trait take 1 less point of hit point damage, ability damage, or ability drain
(minimum 1) from bleed and blood drain. They can attempt Heal checks to staunch their own bleeding
as a swift action each round. This racial trait replaces hardy.
