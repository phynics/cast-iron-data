+++
id = "ref/carried/advanced-race-guide/races/aasimars/alternate-racial-traits/immortal-spark"
kind = "racial_trait"
title = "Immortal Spark"
source_ids = ["advanced-race-guide"]
section = ["Races", "Aasimars", "Alternate Racial Traits"]
tags = ["alternate", "aasimar"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Aasimars/Alternate Racial Traits/Immortal Spark", path = "advanced_race_guide/racial_trait/aasimar/immortal_spark.json" },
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
  { race = "ref/race/aasimar", replaces = ["skilled", "spell-like-ability"] },
]
+++

Aasimars with this racial trait defy the powers of death. They gain a +2 bonus on Knowledge
(history) checks and saving throws against death effects and can use
_[lesser age resistance](ref/spell/age-resistance-lesser)_ once per day as a
[spell-like ability](ref/umr/spell-like-abilities). This racial trait replaces the skilled and
spell-like ability racial traits.
