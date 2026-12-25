+++
id = "ref/racial-trait/elf/alternate-racial-traits/disinterested-observer"
kind = "racial_trait"
title = "Disinterested Observer"
source_ids = ["inner-sea-races"]
section = ["Races", "Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "210"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["elven-magic", "weapon-familiarity"] },
]
+++

Elves who frequently interact with shorter-lived species, especially members who hail from Varisia,
often come to rely on their ability to weight out such impatient races. These elves gain a +1 racial
bonus on attack rolls and skill checks made as part of readied actions in combat. This racial trait
replaces the elven magic and weapon familiarity traits.
