+++
id = "ref/racial-trait/halfling/alternate-racial-traits/unlucky-halfling"
kind = "racial_trait"
title = "Unlucky Halfling"
source_ids = ["inner-sea-races"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "213"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["halfling-luck"] },
]
+++

These halflings take a -1 penalty on saving throws but also gain a +1 racial bonus to the caster
level and save DC of all curse spells and spell-like abilities. In addition, such halflings can use
_[ill omen](ref/spell/ill-omen)_ as a spell-like ability once per day. This racial trait replaces
halfling luck.
