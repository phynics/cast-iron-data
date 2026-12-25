+++
id = "ref/carried/advanced-race-guide/races/sylphs/alternate-racial-traits/weather-savvy"
kind = "racial_trait"
title = "Weather Savvy"
source_ids = ["advanced-race-guide"]
section = ["Races", "Sylphs", "Alternate Racial Traits"]
tags = ["alternate", "sylph"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Sylphs/Alternate Racial Traits/Weather Savvy", path = "advanced_race_guide/racial_trait/sylph/weather_savvy.json" },
]
relations = [
  { kind = "part", target = "ref/race/sylph", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "157"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/sylph", replaces = ["spell-like-ability"] },
]
+++

Some sylphs are so in tune with the air and sky that they can sense the slightest change in
atmospheric conditions. Sylphs with this trait can spend a full-round action to predict the weather
in an area for the next 24 hours. The sylph's prediction is always accurate, but cannot account for
spells or supernatural effects that might alter the forecast. This racial trait replaces the sylph's
[spell-like ability](ref/umr/spell-like-abilities) racial trait.
