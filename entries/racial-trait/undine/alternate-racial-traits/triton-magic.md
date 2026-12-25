+++
id = "ref/racial-trait/undine/alternate-racial-traits/triton-magic"
kind = "racial_trait"
title = "Triton Magic"
source_ids = ["inner-sea-races"]
section = ["Races", "Undines", "Alternate Racial Traits"]
tags = ["alternate", "undine"]
relations = [
  { kind = "part", target = "ref/race/undine", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "217"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/undine", replaces = ["spell-like-ability"] },
]
+++

Some undines—often from Outsea—descend from tritons, rather than genies. Undines with this racial
trait can use _[summon nature's ally I](ref/spell/summon-natures-ally-1)_ as a spell-like ability,
but only to summon a dolphin. This racial trait replaces the spell-like ability racial trait.
