+++
id = "ref/racial-trait/gillman/alternate-racial-traits/deep-gillman"
kind = "racial_trait"
title = "Deep Gillman"
source_ids = ["inner-sea-races"]
section = ["Races", "Gillmen", "Alternate Racial Traits"]
tags = ["alternate", "gillman"]
relations = [
  { kind = "part", target = "ref/race/gillman", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gillman", replaces = ["amphibious", "enchantment-resistance"] },
]
gives = { senses = [{ sense = "darkvision", range = 60 }] }
+++

Some gillmen live in the deeper ocean and almost never visit the land above the sea. Such gillmen
gain darkvision to a range of 60 feet and resist cold 5, in order to survive the lightless depths.
This racial trait replaces amphibious and enchantment resistance.
