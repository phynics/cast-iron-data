+++
id = "ref/carried/advanced-race-guide/races/aasimars/alternate-racial-traits/heavenborn"
kind = "racial_trait"
title = "Heavenborn"
source_ids = ["advanced-race-guide"]
section = ["Races", "Aasimars", "Alternate Racial Traits"]
tags = ["alternate", "aasimar"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Aasimars/Alternate Racial Traits/Heavenborn", path = "advanced_race_guide/racial_trait/aasimar/heavenborn.json" },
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

Born in the celestial realms, aasimars with this racial trait gain a +2 bonus on Knowledge (planes)
checks and they cast spells with the good or light descriptor at +1 caster level. This racial trait
replaces the skilled and [spell-like ability](ref/umr/spell-like-abilities) racial traits.
