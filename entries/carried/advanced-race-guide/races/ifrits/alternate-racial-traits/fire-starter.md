+++
id = "ref/carried/advanced-race-guide/races/ifrits/alternate-racial-traits/fire-starter"
kind = "racial_trait"
title = "Fire-Starter"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ifrits", "Alternate Racial Traits"]
tags = ["alternate", "ifrit"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ifrits/Alternate Racial Traits/Fire-Starter", path = "advanced_race_guide/racial_trait/ifrit/fire-starter.json" },
]
relations = [
  { kind = "part", target = "ref/race/ifrit", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "126"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ifrit", replaces = ["fire-affinity"] },
]
+++

Ifrits with this racial trait derive sadistic satisfaction from watching others burn. Anytime the
ifrit causes a creature to catch fire, he gains a +1 morale bonus on the next single attack roll,
saving throw, skill check, or ability check that he makes in the next round. The ifrit only gains
this bonus the first time he causes a particular creature to catch fire; subsequent times the
creature catches fire provide no bonus. This racial trait replaces fire affinity.
