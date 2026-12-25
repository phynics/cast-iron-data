+++
id = "ref/carried/advanced-race-guide/races/catfolk/alternate-racial-traits/climber"
kind = "racial_trait"
title = "Climber"
source_ids = ["advanced-race-guide"]
section = ["Races", "Catfolk", "Alternate Racial Traits"]
tags = ["alternate", "catfolk"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Catfolk/Alternate Racial Traits/Climber", path = "advanced_race_guide/racial_trait/catfolk/climber.json" },
]
relations = [
  { kind = "part", target = "ref/race/catfolk", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "91"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/catfolk", replaces = ["sprinter"] },
]
gives = { speeds = { climb = 20 } }
+++

Catfolk hunters excel at hunting prey from trees and other high vantage points. Catfolk with this
racial trait possess a climb speed of 20 feet (along with the +8 racial bonus on Climb checks a
climb speed affords). This racial trait replaces sprinter.
