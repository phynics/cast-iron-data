+++
id = "ref/racial-trait/halfling/alternate-racial-traits/secretive-survivor"
kind = "racial_trait"
title = "Secretive Survivor"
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
  { race = "ref/race/halfling", replaces = ["sure-footed"] },
]
+++

Halflings from poor and desperate communities, most often in big cities, must take what they need
without getting caught in order to survive. They gain a +2 racial bonus on Bluff and Stealth checks.
This racial trait replaces sure-footed.
