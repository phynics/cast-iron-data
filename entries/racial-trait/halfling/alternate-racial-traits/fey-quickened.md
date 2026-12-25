+++
id = "ref/racial-trait/halfling/alternate-racial-traits/fey-quickened"
kind = "racial_trait"
title = "Fey-Quickened"
source_ids = ["legacy-of-the-first-world"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["fearless", "keen-senses"] },
]
+++

Some fey-blooded halflings are faster than their kin, yet retain a sharp eye for danger. These
halflings gain [Run](ref/feat/run) as a bonus feat and a +2 racial bonus on initiative checks. This
racial trait replaces fearless and keen senses.
