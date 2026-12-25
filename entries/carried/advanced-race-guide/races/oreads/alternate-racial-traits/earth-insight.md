+++
id = "ref/carried/advanced-race-guide/races/oreads/alternate-racial-traits/earth-insight"
kind = "racial_trait"
title = "Earth Insight"
source_ids = ["advanced-race-guide"]
section = ["Races", "Oreads", "Alternate Racial Traits"]
tags = ["alternate", "oread"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Oreads/Alternate Racial Traits/Earth Insight", path = "advanced_race_guide/racial_trait/oread/earth_insight.json" },
]
relations = [
  { kind = "part", target = "ref/race/oread", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "144"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/oread", replaces = ["earth-affinity"] },
]
+++

Oread spellcasters sometimes find that their elemental heritage makes creatures of earth more
willing to serve them. _[Summon monster](ref/spell/summon-monster)_ and
_[summon nature's ally](ref/spell/summon-natures-ally)_ spells that such oreads cast last 2 rounds
longer than normal when used to summon creatures with the earth subtype. This racial trait replaces
earth affinity.
