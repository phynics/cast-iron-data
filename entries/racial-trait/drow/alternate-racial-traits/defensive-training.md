+++
id = "ref/racial-trait/drow/alternate-racial-traits/defensive-training"
kind = "racial_trait"
title = "Defensive Training"
source_ids = ["inner-sea-races"]
section = ["Races", "Drow", "Alternate Racial Traits"]
tags = ["alternate", "drow"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["drow-immunities", "keen-senses", "poison-use"] },
]
+++

Many drow cities are frequently beset by attacks from aberrations, prompting the residents train
themselves to defend against them. Drow gain a +4 dodge bonus to AC against aberrations. This racial
trait replaces drow immunities, keen senses, and poison use.
