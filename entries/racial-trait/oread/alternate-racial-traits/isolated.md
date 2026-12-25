+++
id = "ref/racial-trait/oread/alternate-racial-traits/isolated"
kind = "racial_trait"
title = "Isolated"
source_ids = ["inner-sea-races"]
section = ["Races", "Oreads", "Alternate Racial Traits"]
tags = ["alternate", "oread"]
relations = [
  { kind = "part", target = "ref/race/oread", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "216"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/oread", replaces = ["energy-resistance"], changes = ["languages"], gives = { languages = ["Terran"] } },
]
+++

Many oreads are loners and raise their families in isolated groups, either in deep caverns or high
mountains. They gain a +2 racial bonus on Perception checks and Knowledge (dungeoneering) checks,
and they can use Knowledge (dungeoneering) untrained. They begin play speaking only Terran, rather
than Common and Terran. This racial trait replaces energy resistance and alters the oread's starting
languages.
