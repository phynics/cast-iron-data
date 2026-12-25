+++
id = "ref/carried/advanced-race-guide/races/sylphs/alternate-racial-traits/sky-speaker"
kind = "racial_trait"
title = "Sky Speaker"
source_ids = ["advanced-race-guide"]
section = ["Races", "Sylphs", "Alternate Racial Traits"]
tags = ["alternate", "sylph"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Sylphs/Alternate Racial Traits/Sky Speaker", path = "advanced_race_guide/racial_trait/sylph/sky_speaker.json" },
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
  { race = "ref/race/sylph", replaces = ["spell-like-ability"] },
]
+++

Sylphs with this racial trait feel kinship toward the creatures of the air, and can use
_[speak with animals](ref/spell/speak-with-animals)_ once per day to speak to birds or other flying
animals. Her caster level for these effects is equal to her level. This racial trait replaces the
sylph's [spell-like ability](ref/umr/spell-like-abilities) racial trait.
