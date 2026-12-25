+++
id = "ref/carried/advanced-race-guide/races/tieflings/alternate-racial-traits/soul-seer"
kind = "racial_trait"
title = "Soul Seer"
source_ids = ["advanced-race-guide"]
section = ["Races", "Tieflings", "Alternate Racial Traits"]
tags = ["alternate", "tiefling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Tieflings/Alternate Racial Traits/Soul Seer", path = "advanced_race_guide/racial_trait/tiefling/soul_seer.json" },
]
relations = [
  { kind = "part", target = "ref/race/tiefling", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "169"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/tiefling", replaces = ["spell-like-ability", "fiendish-sorcery"] },
]
+++

Rare tieflings have a peculiar sight that allows them to see the state of a creature's soul. They
can use _[deathwatch](ref/spell/deathwatch)_ at will as
[spell-like ability](ref/umr/spell-like-abilities). This racial trait replaces the spell-like
ability and fiendish sorcery racial traits.
