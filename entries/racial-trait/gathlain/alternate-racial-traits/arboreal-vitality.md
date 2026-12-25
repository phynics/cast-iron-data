+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/arboreal-vitality"
kind = "racial_trait"
title = "Arboreal Vitality"
source_ids = ["wilderness-origins"]
section = ["Races", "Gathlains", "Alternate Racial Traits"]
tags = ["alternate", "gathlain"]
relations = [
  { kind = "part", target = "ref/race/gathlain", label = "alternate" },
]
[[sources]]
publication = "wilderness-origins"
page = "10"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gathlain", changes = ["flight"], gives = { speeds = { fly = 20 }, fly_maneuverability = "poor" } },
]
+++

Some gathlains draw exceptional nourishment from any kind of tree through their wings, although
their wings are much more delicate. A gathlain with this racial trait has a fly speed of only 20
feet (poor maneuverability) but gains fast healing 2 for 1 round whenever he is adjacent to a living
tree larger than he is. The gathlain can heal up to 2 hit points per level per day with this
ability, after which it ceases to function.

This modifies the gathlain's fly speed.
