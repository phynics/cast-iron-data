+++
id = "ref/racial-trait/human/alternate-racial-traits/giant-ancestry"
kind = "racial_trait"
title = "Giant Ancestry"
source_ids = ["horror-adventures"]
section = ["Races", "Humans", "Alternate Racial Traits"]
tags = ["alternate", "human"]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "41"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", replaces = ["skilled"] },
]
+++

Humans with ogre or troll ancestry end up having hulking builds and asymmetrical features. Such
humans gain a +1 bonus on combat maneuver checks and to CMD, but a -2 penalty on Stealth checks.
This racial trait replaces skilled.
