+++
id = "ref/racial-trait/ghoran/alternate-racial-traits/intoxicating-aroma"
kind = "racial_trait"
title = "Intoxicating Aroma"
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
  { race = "ref/race/ghoran", replaces = ["natural-magic"] },
]
+++

Some ghorans have an incredibly distracting scent. Once per day, as a spell-like ability, a ghoran
with this racial trait can emit an intoxicating aroma that causes creatures within 30 feet to be
fascinated for 1d4 rounds. Each target creature within range can attempt a Will save (DC = 10 + half
the ghoran's character level + the ghoran's Charisma modifier) to negate the effect.

This replaces natural magic.
