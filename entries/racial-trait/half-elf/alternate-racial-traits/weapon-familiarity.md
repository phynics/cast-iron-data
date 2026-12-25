+++
id = "ref/racial-trait/half-elf/alternate-racial-traits/weapon-familiarity"
kind = "racial_trait"
title = "Weapon Familiarity"
source_ids = ["inner-sea-races"]
section = ["Races", "Half-Elves", "Alternate Racial Traits"]
tags = ["alternate", "half elf"]
relations = [
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "212"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-elf", replaces = ["adaptability"] },
]
gives = { traits = ["ref/racial-trait/elf/weapon-familiarity"] }
+++

Half-elves raised among elves often feel pitied and mistrusted by their longer-lived kin, and yet
they receive training in elf weapons. They gain the elf's
[weapon familiarity](ref/racial-trait/elf/weapon-familiarity) trait. This racial trait replaces
adaptability.
