+++
id = "ref/carried/advanced-race-guide/races/ifrits/alternate-racial-traits/fire-insight"
kind = "racial_trait"
title = "Fire Insight"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ifrits", "Alternate Racial Traits"]
tags = ["alternate", "ifrit"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ifrits/Alternate Racial Traits/Fire Insight", path = "advanced_race_guide/racial_trait/ifrit/fire_insight.json" },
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

Ifrit spellcasters sometimes find that their elemental heritage makes creatures of fire more willing
to serve them. _[Summon monster](ref/spell/summon-monster)_ and
_[summon nature's ally](ref/spell/summon-natures-ally)_ spells that the ifrit casts last 2 rounds
longer than normal when used to summon creatures with the fire subtype. This racial trait replaces
fire affinity.
