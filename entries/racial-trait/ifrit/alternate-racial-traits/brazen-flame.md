+++
id = "ref/racial-trait/ifrit/alternate-racial-traits/brazen-flame"
kind = "racial_trait"
title = "Brazen Flame"
source_ids = ["inner-sea-races"]
section = ["Races", "Ifrits", "Alternate Racial Traits"]
tags = ["alternate", "ifrit"]
relations = [
  { kind = "part", target = "ref/race/ifrit", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ifrit", replaces = ["spell-like-ability", "energy-resistance"] },
]
+++

An unusual number of ifrits hail from the Brazen Peaks area, home to the remains of Xotani the
Firebleeder, and their flames infuse their weapons in mortal combat, rather than protect them or
grant spells. An ifrit with this racial trait deals 1 point of fire damage with its melee attacks.
This racial trait replaces the energy resistance and spell-like ability traits.
