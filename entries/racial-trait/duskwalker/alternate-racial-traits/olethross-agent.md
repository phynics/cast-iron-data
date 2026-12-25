+++
id = "ref/racial-trait/duskwalker/alternate-racial-traits/olethross-agent"
kind = "racial_trait"
title = "Olethros's Agent"
source_ids = ["plane-hoppers-handbook"]
section = ["Races", "Duskwalkers", "Alternate Racial Traits"]
tags = ["alternate", "duskwalker"]
relations = [
  { kind = "part", target = "ref/race/duskwalker", label = "alternate" },
]
[[sources]]
publication = "plane-hoppers-handbook"
page = "16"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/duskwalker", replaces = ["ward-against-corruption"] },
]
+++

A few duskwalkers take on more of their patrons' aspects than others. A duskwalker blessed by an
olethros is an agent of fate beyond compare. Once per day as a free action, upon making a successful
attack, a duskwalker with this racial trait can ignore an amount of DR equal to 10 + his Charisma
modifier for that attack. This racial trait replaces ward against corruption.
