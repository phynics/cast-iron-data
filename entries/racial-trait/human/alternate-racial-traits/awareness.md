+++
id = "ref/racial-trait/human/alternate-racial-traits/awareness"
kind = "racial_trait"
title = "Awareness"
source_ids = ["inner-sea-races"]
section = ["Races", "Humans", "Alternate Racial Traits"]
tags = ["alternate", "human"]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "213"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", replaces = ["bonus-feat"] },
]
+++

Humans raised within monastic traditions or communities that encourage mindfulness seem to shrug off
many dangers more easily than other humans. They gain a +1 racial bonus on all saving throws and
concentration checks. This racial trait replaces humans' bonus feat.
