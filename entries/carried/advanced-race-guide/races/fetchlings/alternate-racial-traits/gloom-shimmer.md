+++
id = "ref/carried/advanced-race-guide/races/fetchlings/alternate-racial-traits/gloom-shimmer"
kind = "racial_trait"
title = "Gloom Shimmer"
source_ids = ["advanced-race-guide"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Fetchlings/Alternate Racial Traits/Gloom Shimmer", path = "advanced_race_guide/racial_trait/fetchling/gloom_shimmer.json" },
]
relations = [
  { kind = "part", target = "ref/race/fetchling", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "108"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/fetchling", changes = ["spell-like-abilities"], note = "Replaces only shadow walk." },
]
+++

Some fetchlings can manipulate shadowy energy in order to displace their location instead of
transporting between shadows. Upon reaching 9th level, instead of gaining
_[shadow walk](ref/spell/shadow-walk)_ as a [spell-like ability](ref/umr/spell-like-abilities),
these fetchlings gain _[displacement](ref/spell/displacement)_ as a spell-like ability usable twice
per day. For this ability, a fetchling's caster level is equal to his total Hit Dice. This racial
trait modifies the spell-like ability racial trait.
