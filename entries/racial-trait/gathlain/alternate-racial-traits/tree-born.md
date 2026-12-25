+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/tree-born"
kind = "racial_trait"
title = "Tree-Born"
source_ids = ["ultimate-wilderness"]
section = ["Races", "Gathlains", "Alternate Racial Traits"]
tags = ["alternate", "gathlain"]
relations = [
  { kind = "part", target = "ref/race/gathlain", label = "alternate" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "10"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gathlain", changes = ["ability-scores", "normal-speed", "flight"], gives = { ability_modifiers = { dexterity = 2, charisma = 2 }, speeds = { land = 20, fly = 30 }, fly_maneuverability = "clumsy" } },
]
+++

Some gathlains take after their tree ancestors, standing more firmly but moving more slowly. They
have no Constitution penalty but have a base speed of 20 feet and a fly speed of 30 feet (clumsy
maneuverability).

This replaces the penalty to Constitution and alters speed.
