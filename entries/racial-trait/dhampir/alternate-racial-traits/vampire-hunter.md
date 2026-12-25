+++
id = "ref/racial-trait/dhampir/alternate-racial-traits/vampire-hunter"
kind = "racial_trait"
title = "Vampire Hunter"
source_ids = ["inner-sea-races"]
section = ["Races", "Dhampirs", "Alternate Racial Traits"]
tags = ["alternate", "dhampir"]
relations = [
  { kind = "part", target = "ref/race/dhampir", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dhampir", replaces = ["manipulative"] },
]
+++

Some dhampirs bear a deep hatred for their undead progenitors and their kin that can never be fully
quenched. They gain a +1 bonus on attack rolls against vampires. This racial trait replaces
manipulative.
