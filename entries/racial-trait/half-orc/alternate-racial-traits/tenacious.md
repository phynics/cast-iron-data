+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/tenacious"
kind = "racial_trait"
title = "Tenacious"
source_ids = ["heroes-of-the-streets"]
section = ["Races", "Half-Orcs", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "heroes-of-the-streets"
page = "9"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["orc-ferocity"] },
]
+++

City-dwelling half-orcs must often be tenacious to get by. Once per day if a half-orc fails a
Fortitude save, Will save, or Constitution check, he can reroll the save or check. The half-orc must
take the second result, even if it is worse. This racial trait replaces orc ferocity.
