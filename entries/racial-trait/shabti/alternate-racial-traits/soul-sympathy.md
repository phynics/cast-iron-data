+++
id = "ref/racial-trait/shabti/alternate-racial-traits/soul-sympathy"
kind = "racial_trait"
title = "Soul Sympathy"
source_ids = ["plane-hoppers-handbook"]
section = ["Races", "Shabti", "Alternate Racial Traits"]
tags = ["alternate", "shabti"]
relations = [
  { kind = "part", target = "ref/race/shabti", label = "alternate" },
]
[[sources]]
publication = "plane-hoppers-handbook"
page = "23"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/shabti", replaces = ["resist-level-drain"] },
]
+++

Crafted to suffer punishments intended for their masters, some shabti can use this mortal connection
to serve as reciprocal conduits. As an immediate action after being afflicted by temporary negative
levels, a shabti with this racial trait can force the creature that inflicted the negative levels to
suffer the same cumulative penalties, hit point loss, and caster level reduction. The shabti can use
this ability only on an enemy within 60 feet and can share penalties with only one creature at a
time. The shabti can sever this link as a free action.

This racial trait replaces resist level drain.
