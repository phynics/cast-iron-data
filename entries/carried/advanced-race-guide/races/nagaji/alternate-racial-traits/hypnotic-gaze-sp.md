+++
id = "ref/carried/advanced-race-guide/races/nagaji/alternate-racial-traits/hypnotic-gaze-sp"
kind = "racial_trait"
title = "Hypnotic Gaze (Sp)"
source_ids = ["advanced-race-guide"]
section = ["Races", "Nagaji", "Alternate Racial Traits"]
tags = ["alternate", "nagaji"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Nagaji/Alternate Racial Traits/Hypnotic Gaze (Sp)", path = "advanced_race_guide/racial_trait/nagaji/hypnotic_gaze_sp.json" },
]
relations = [
  { kind = "part", target = "ref/race/nagaji", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "196"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/nagaji", replaces = ["serpents-sense"] },
]
+++

The nagaji's gaze is so intense it stops others in their tracks. Once per day, it can attempt to
hypnotize a single target, as per the spell _[hypnotism](ref/spell/hypnotism)_ (caster level equal
to the nagaji's Hit Dice). The DC of this effect is equal to 11 + the nagaji's Charisma modifier.
The effects of the hypnotic gaze only last a single round. This racial trait replaces serpent's
sense.
