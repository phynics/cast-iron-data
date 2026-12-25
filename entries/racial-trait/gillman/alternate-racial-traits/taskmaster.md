+++
id = "ref/racial-trait/gillman/alternate-racial-traits/taskmaster"
kind = "racial_trait"
title = "Taskmaster"
source_ids = ["blood-of-the-sea"]
section = ["Races", "Gillmen", "Alternate Racial Traits"]
tags = ["alternate", "gillman"]
relations = [
  { kind = "part", target = "ref/race/gillman", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-sea"
page = "9"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gillman", replaces = ["enchantment-resistance"] },
]
+++

The aboleth fleshcrafters created some gillmen as overseers among their kin, allowing them to exude
pheromones into the air or water. Generations later, the descendants of these taskmaster gillmen
retain the ability to influence others. Gillmen with this trait gain a +2 racial bonus on Diplomacy
checks. This racial trait replaces enchantment resistance.
