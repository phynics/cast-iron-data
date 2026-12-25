+++
id = "ref/carried/advanced-race-guide/races/sylphs/alternate-racial-traits/whispering-wind"
kind = "racial_trait"
title = "Whispering Wind"
source_ids = ["advanced-race-guide"]
section = ["Races", "Sylphs", "Alternate Racial Traits"]
tags = ["alternate", "sylph"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Sylphs/Alternate Racial Traits/Whispering Wind", path = "advanced_race_guide/racial_trait/sylph/whispering_wind.json" },
]
relations = [
  { kind = "part", target = "ref/race/sylph", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "157"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/sylph", replaces = ["spell-like-ability"] },
]
+++

Some sylphs are especially thin and wispy, as though they were made more of air than flesh. Sylphs
with this racial trait gain a +4 racial bonus on Stealth checks. This racial trait replaces the
sylph's [spell-like ability](ref/umr/spell-like-abilities) racial trait.
