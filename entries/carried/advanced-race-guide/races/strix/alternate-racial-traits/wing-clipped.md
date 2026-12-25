+++
id = "ref/carried/advanced-race-guide/races/strix/alternate-racial-traits/wing-clipped"
kind = "racial_trait"
title = "Wing-Clipped"
source_ids = ["advanced-race-guide"]
section = ["Races", "Strix", "Alternate Racial Traits"]
tags = ["alternate", "strix"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Strix/Alternate Racial Traits/Wing-Clipped", path = "advanced_race_guide/racial_trait/strix/wing-clipped.json" },
]
relations = [
  { kind = "part", target = "ref/race/strix", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "200"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/strix", changes = ["flight"], gives = { speeds = { fly = 20 }, fly_maneuverability = "poor" } },
]
+++

The flight of wing-clipped strix is weaker than normal, whether from deformity or injury. Their fly
speed is 20 feet (poor) instead of the normal fly speed, and they must make a DC 30 Fly check to fly
upward. Ostracized by their tribes and forced to deal with other races, these strix compensate for
their weakness by gaining a +2 racial bonus on Bluff, Climb, and Diplomacy checks.
