+++
id = "ref/carried/advanced-race-guide/races/ratfolk/alternate-racial-traits/skulk"
kind = "racial_trait"
title = "Skulk"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ratfolk", "Alternate Racial Traits"]
tags = ["alternate", "ratfolk"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ratfolk/Alternate Racial Traits/Skulk", path = "advanced_race_guide/racial_trait/ratfolk/skulk.json" },
]
relations = [
  { kind = "part", target = "ref/race/ratfolk", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "150"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ratfolk", replaces = ["tinker"] },
]
+++

Some ratfolk can blend easily into their environments, and move with surprising grace. Ratfolk gain
a +2 racial bonus on Stealth checks, and take only a –5 penalty on Stealth checks made to hide from
creatures they have distracted with a Bluff check (rather than the normal –10 penalty). This racial
trait replaces tinker.
