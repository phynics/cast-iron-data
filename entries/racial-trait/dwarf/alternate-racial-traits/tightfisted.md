+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/tightfisted"
kind = "racial_trait"
title = "Tightfisted"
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
  { race = "ref/race/dwarf", replaces = ["stability", "stonecunning"] },
]
+++

Dwarves with this racial trait gain a +4 racial bonus to their CMD against disarm and
[steal](ref/rule/steal) combat maneuvers and a +2 racial bonus on Perception checks to notice
Sleight of Hand attempts. If a dwarf with this trait notices a Sleight of Hand attempt to steal from
him and the dwarf is not flat-footed or has [Combat Reflexes](ref/feat/combat-reflexes), the attempt
triggers an attack of opportunity from that dwarf. This racial trait replaces stability and
stonecunning.
