+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/smog-sight"
kind = "racial_trait"
title = "Smog Sight"
source_ids = ["horror-adventures"]
section = ["Races", "Half-Orcs", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "40"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["darkvision"] },
]
+++

Half-orcs with this racial trait can see double the normal range in dense fog and smoke (including
magic effects like _[obscuring mist](ref/spell/obscuring-mist)_) and ignore concealment from smoke
or fog for targets within 5 feet. This racial trait replaces darkvision.
