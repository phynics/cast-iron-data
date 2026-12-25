+++
id = "ref/racial-trait/halfling/alternate-racial-traits/skulker"
kind = "racial_trait"
title = "Skulker"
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
  { race = "ref/race/halfling", replaces = ["fearless", "weapon-familiarity"] },
]
+++

Oppressed halflings train from a young age to take advantage of times when their oppressors ignore
them. Such halflings gain a +1 racial bonus on attacks against foes who are denied their Dexterity
bonus to AC. This racial trait replaces fearless and weapon familiarity.
