+++
id = "ref/racial-trait/halfling/alternate-racial-traits/creepy-doll"
kind = "racial_trait"
title = "Creepy Doll"
source_ids = ["horror-adventures"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "40"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["keen-senses", "sure-footed"] },
]
+++

Glassy eyes and porcelain skin make some halflings look more like dolls than living creatures. If
they cease moving and pretend to be a doll while they aren't being observed, they can use the
Stealth skill without cover or concealment. A successful Stealth check still allows other creatures
to notice the halfling; they just believe the halfling is a doll, similar to the
[freeze](ref/umr/freeze) universal monster ability (without being able to take 20). In addition,
they take no size penalty on Intimidate checks against larger humanoids. The racial trait replaces
keen senses and sure-footed.
