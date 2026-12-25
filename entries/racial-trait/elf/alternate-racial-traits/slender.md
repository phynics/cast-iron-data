+++
id = "ref/racial-trait/elf/alternate-racial-traits/slender"
kind = "racial_trait"
title = "Slender"
source_ids = ["horror-adventures"]
section = ["Races", "Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "39"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["elven-immunities"] },
]
+++

Elves often appear unnaturally thin by other races' standards. Elves with this trait gain a +2
racial bonus on Escape Artist checks, on combat maneuver checks to escape a grapple, and to CMD
against grapples. This racial trait replaces elven immunities.
