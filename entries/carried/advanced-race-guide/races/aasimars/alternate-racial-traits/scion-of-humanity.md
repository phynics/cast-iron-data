+++
id = "ref/carried/advanced-race-guide/races/aasimars/alternate-racial-traits/scion-of-humanity"
kind = "racial_trait"
title = "Scion of Humanity"
source_ids = ["advanced-race-guide"]
section = ["Races", "Aasimars", "Alternate Racial Traits"]
tags = ["alternate", "aasimar"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Aasimars/Alternate Racial Traits/Scion of Humanity", path = "advanced_race_guide/racial_trait/aasimar/scion_of_humanity.json" },
]
relations = [
  { kind = "part", target = "ref/race/aasimar", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "85"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/aasimar", changes = ["native-outsider", "languages"], note = "Counts as humanoid (human) as well as outsider (native).", gives = { languages = ["Common"] } },
]
+++

Some aasimars' heavenly ancestry is extremely distant. An aasimar with this racial trait counts as
an outsider (native) and a humanoid (human) for any effect related to race, including feat
prerequisites and spells that affect humanoids. She can pass for human without using the Disguise
skill. This racial trait replaces the Celestial language and alters the native subtype.
