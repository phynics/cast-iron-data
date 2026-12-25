+++
id = "ref/racial-trait/kitsune/alternate-racial-traits/duplicitous"
kind = "racial_trait"
title = "Duplicitous"
source_ids = ["inner-sea-races"]
section = ["Races", "Kitsune", "Alternate Racial Traits"]
tags = ["alternate", "kitsune"]
relations = [
  { kind = "part", target = "ref/race/kitsune", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/kitsune", replaces = ["kitsune-magic"] },
]
+++

Many kitsune prefer to avoid the attention they often attract from human neighbors and attempt to
convince all around them that they are human. They gain a +2 racial bonus on Bluff and Disguise
checks. This racial trait replaces kitsune magic.
