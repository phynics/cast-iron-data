+++
id = "ref/racial-trait/elf/alternate-racial-traits/long-limbed"
kind = "racial_trait"
title = "Long-Limbed"
source_ids = ["horror-adventures"]
section = ["Races", "Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "38"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["weapon-familiarity"] },
]
gives = { speeds = { land = 35 } }
+++

Elves with this racial trait have a base move speed of 35 feet. This racial trait replaces weapon
familiarity.
