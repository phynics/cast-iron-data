+++
id = "ref/racial-trait/human/alternate-racial-traits/rationalize"
kind = "racial_trait"
title = "Rationalize"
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
  { race = "ref/race/human", replaces = ["bonus-feat"] },
]
+++

Humans have the ability to assuage their own fears by convincing themselves that what they saw or
read is not real. Humans with this trait gain a +3 bonus on saving throws against effects that cause
[sanity](ref/rule/sanity) damage. This racial trait replaces the bonus feat trait.
