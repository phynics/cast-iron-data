+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/human-raised"
kind = "racial_trait"
title = "Human-Raised"
source_ids = ["inner-sea-races"]
section = ["Races", "Half-Orcs", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "212"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["orc-ferocity", "weapon-familiarity"] },
]
gives = { traits = ["ref/racial-trait/human/skilled"] }
+++

Some half-orcs raised as humans lack their cousins' ferocity and training in orc weapons, but pick
up a bit of their human parents' skills. They gain the human's
[skilled](ref/racial-trait/human/skilled) racial trait. This racial trait replaces orc ferocity and
weapon familiarity.
