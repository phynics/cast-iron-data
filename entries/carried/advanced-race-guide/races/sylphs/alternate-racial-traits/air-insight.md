+++
id = "ref/carried/advanced-race-guide/races/sylphs/alternate-racial-traits/air-insight"
kind = "racial_trait"
title = "Air Insight"
source_ids = ["advanced-race-guide"]
section = ["Races", "Sylphs", "Alternate Racial Traits"]
tags = ["alternate", "sylph"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Sylphs/Alternate Racial Traits/Air Insight", path = "advanced_race_guide/racial_trait/sylph/air_insight.json" },
]
relations = [
  { kind = "part", target = "ref/race/sylph", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "156"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/sylph", replaces = ["air-affinity"] },
]
+++

Sylph spellcasters sometimes find that their elemental heritage makes creatures of air more willing
to serve them. _[Summon monster](ref/spell/summon-monster)_ and
_[summon nature's ally](ref/spell/summon-natures-ally)_ spells that the sylph casts last 2 rounds
longer than normal when used to summon creatures with the air subtype. This racial trait replaces
air affinity.
