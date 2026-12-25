+++
id = "ref/carried/advanced-race-guide/races/ifrits/alternate-racial-traits/forge-hardened"
kind = "racial_trait"
title = "Forge-Hardened"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ifrits", "Alternate Racial Traits"]
tags = ["alternate", "ifrit"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ifrits/Alternate Racial Traits/Forge-Hardened", path = "advanced_race_guide/racial_trait/ifrit/forge-hardened.json" },
]
relations = [
  { kind = "part", target = "ref/race/ifrit", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "126"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ifrit", replaces = ["spell-like-ability"] },
]
+++

Not all ifrits are descended from efreet—some instead descend from azers or even salamanders. Such
ifrits gain a +2 racial bonus on Craft (armor and weapons) checks and saves to resist fatigue and
exhaustion. This racial trait replaces the [spell-like ability](ref/umr/spell-like-abilities) racial
trait.
