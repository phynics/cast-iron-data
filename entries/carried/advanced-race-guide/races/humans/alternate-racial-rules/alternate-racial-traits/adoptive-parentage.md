+++
id = "ref/carried/advanced-race-guide/races/humans/alternate-racial-rules/alternate-racial-traits/adoptive-parentage"
kind = "racial_trait"
title = "Adoptive Parentage"
source_ids = ["advanced-race-guide"]
section = ["Races", "Humans", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "human"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Humans/Alternate Racial Rules/Alternate Racial Traits/Adoptive Parentage", path = "advanced_race_guide/racial_trait/human/adoptive_parentage.json" },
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
  { race = "ref/race/human", replaces = ["bonus-feat"], changes = ["languages"], note = "The human starts with the languages of the chosen race and gains its weapon familiarity." },
]
+++

Humans are sometimes orphaned and adopted by other races. Choose one humanoid race without the human
subtype. You start play with that race's languages and gain that race's weapon familiarity racial
trait (if any). If the race does not have weapon familiarity, you gain either Skill Focus or Weapon
Focus as a bonus feat that is appropriate for that race instead. This racial trait replaces the
bonus feat trait.
