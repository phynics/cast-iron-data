+++
id = "ref/carried/advanced-race-guide/races/gnomes/alternate-racial-rules/alternate-racial-traits/fell-magic"
kind = "racial_trait"
title = "Fell Magic"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gnomes", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gnomes/Alternate Racial Rules/Alternate Racial Traits/Fell Magic", path = "advanced_race_guide/racial_trait/gnome/fell_magic.json" },
]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "32"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["gnome-magic"] },
]
+++

Gnomes add +1 to the DC of any saving throws against necromancy spells that they cast. Gnomes with
Wisdom scores of 11 or higher also gain the following spell-like abilities: 1/day—_bleed_,
_[chill touch](ref/spell/chill-touch)_, _[detect poison](ref/spell/detect-poison)_, and
_[touch of fatigue](ref/spell/touch-of-fatigue)_. The caster level for these effects is equal to the
gnome's level. The DC for these spells is equal to 10 + the spell's level + the gnome's Wisdom
modifier. This racial trait replaces gnome magic.
