+++
id = "ref/carried/advanced-race-guide/races/ifrits/alternate-racial-traits/hypnotic"
kind = "racial_trait"
title = "Hypnotic"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ifrits", "Alternate Racial Traits"]
tags = ["alternate", "ifrit"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ifrits/Alternate Racial Traits/Hypnotic", path = "advanced_race_guide/racial_trait/ifrit/hypnotic.json" },
]
relations = [
  { kind = "part", target = "ref/race/ifrit", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "127"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ifrit", replaces = ["fire-affinity"] },
]
+++

Ifrits with this racial trait evoke the entrancing nature of flame, adding +1 to the DC for all
saving throws against spells or effects they cast that inflict the fascinated condition. Once per
day, when a creature rolls a saving throw against such an effect from the ifrit, the ifrit can spend
an immediate action to force that creature to reroll the saving throw and use the second result,
even if it is worse. The ifrit must announce he is using this ability before the results of the
first roll are revealed. This racial trait replaces fire affinity.
