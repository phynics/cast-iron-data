+++
id = "ref/racial-trait/changeling/alternate-racial-traits/hag-magic-inner-sea-races"
kind = "racial_trait"
title = "Hag Magic"
source_ids = ["inner-sea-races"]
section = ["Races", "Changelings", "Alternate Racial Traits"]
tags = ["alternate", "changeling"]
relations = [
  { kind = "part", target = "ref/race/changeling", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "214"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/changeling", replaces = ["natural-armor"] },
]
+++

Some changelings have an innate talent for magic. They can choose one 1st- or 0-level spell from the
witch spell list that does not have a material component costing more than 1 gp. They can use the
chosen spell as a spell-like ability once per day if it is a 1st-level spell or three times per day
if it is a 0-level spell (caster level equal to the changeling's character level). This racial trait
replaces natural armor.
