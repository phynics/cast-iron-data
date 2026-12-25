+++
id = "ref/racial-trait/elf/alternate-racial-traits/vigilance"
kind = "racial_trait"
title = "Vigilance"
source_ids = ["legacy-of-the-first-world"]
section = ["Races", "Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["elven-magic"] },
]
+++

Some elves train to fight against demons and evil fey with a zeal that leaves them little time to
hone their magic traditions. Elves with this racial trait gain a +2 dodge bonus to AC against
attacks by chaotic creatures. This trait replaces elven magic.
