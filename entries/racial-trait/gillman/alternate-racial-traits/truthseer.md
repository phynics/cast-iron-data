+++
id = "ref/racial-trait/gillman/alternate-racial-traits/truthseer"
kind = "racial_trait"
title = "Truthseer"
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

Gillmen with this racial trait gain a +2 racial bonus on saving throws against non-aboleth illusion
spells or effects, but they take a -2 penalty on such saving throws against aboleth sources. This
racial trait replaces enchantment resistance.
