+++
id = "ref/carried/advanced-race-guide/races/humans/alternate-racial-rules/alternate-racial-traits/dual-talent"
kind = "racial_trait"
title = "Dual Talent"
source_ids = ["advanced-race-guide"]
section = ["Races", "Humans", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "human"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Humans/Alternate Racial Rules/Alternate Racial Traits/Dual Talent", path = "advanced_race_guide/racial_trait/human/dual_talent.json" },
]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "72"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", replaces = ["ability-scores", "bonus-feat", "skilled"], note = "The human picks two ability scores and gains +2 in each." },
]
+++

Some humans are uniquely skilled at maximizing their natural gifts. These humans pick two ability
scores and gain a +2 racial bonus in each of those scores. This racial trait replaces the +2 bonus
to any one ability score, the bonus feat, and the skilled traits.
