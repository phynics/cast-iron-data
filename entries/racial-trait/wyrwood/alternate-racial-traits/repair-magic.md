+++
id = "ref/racial-trait/wyrwood/alternate-racial-traits/repair-magic"
kind = "racial_trait"
title = "Repair Magic"
source_ids = ["inner-sea-races"]
section = ["Races", "Wyrwoods", "Alternate Racial Traits"]
tags = ["alternate", "wyrwood"]
relations = [
  { kind = "part", target = "ref/race/wyrwood", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "217"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/wyrwood", replaces = ["darkvision"] },
]
+++

Some wyrwoods have developed magic to keep them more self-sufficient. They can use
_[make whole](ref/spell/make-whole)_ as a spell-like ability once per day. This racial trait
replaces darkvision.
