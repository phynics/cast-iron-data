+++
id = "ref/racial-trait/sylph/alternate-racial-traits/secretive"
kind = "racial_trait"
title = "Secretive"
source_ids = ["inner-sea-races"]
section = ["Races", "Sylphs", "Alternate Racial Traits"]
tags = ["alternate", "sylph"]
relations = [
  { kind = "part", target = "ref/race/sylph", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "216"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/sylph", replaces = ["spell-like-ability", "energy-resistance"] },
]
+++

Sylphs gain a +2 racial bonus on saving throws against enchantment and divination spells and
effects. This racial trait replaces energy resistance and the spell-like ability racial trait.
