+++
id = "ref/racial-trait/ghoran/alternate-racial-traits/natural-camouflage"
kind = "racial_trait"
title = "Natural Camouflage"
source_ids = ["wilderness-origins"]
section = ["Races", "Ghorans", "Alternate Racial Traits"]
tags = ["alternate", "ghoran"]
relations = [
  { kind = "part", target = "ref/race/ghoran", label = "alternate" },
]
[[sources]]
publication = "wilderness-origins"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ghoran", replaces = ["natural-armor"] },
]
+++

Some ghorans evolve by reseeding themselves in different locations. With each new seed, these
ghorans take on some of the traits of the areas surrounding their new growth. Ghorans with this
racial trait choose one terrain from the ranger's favored terrain list other than planes, urban, or
water. These ghorans gain a +4 racial bonus on Stealth checks when in their chosen terrain.

This replaces natural armor.
