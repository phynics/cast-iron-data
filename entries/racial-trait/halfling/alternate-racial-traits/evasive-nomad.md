+++
id = "ref/racial-trait/halfling/alternate-racial-traits/evasive-nomad"
kind = "racial_trait"
title = "Evasive Nomad"
source_ids = ["heroes-from-the-fringe"]
section = ["Races", "Halflings", "Song'o Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "heroes-from-the-fringe"
page = "28"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["fearless"] },
]
+++

Song'o halflings rarely grow up in one place, as they are quick to move to a new home whenever they
are discovered. Halflings with this racial trait gain a +2 racial bonus on Reflex saves, but they
take a -2 penalty on saving throws against fear effects.

This replaces fearless.
