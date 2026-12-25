+++
id = "ref/racial-trait/tiefling/alternate-racial-traits/smite-good"
kind = "racial_trait"
title = "Smite Good"
source_ids = ["agents-of-evil"]
section = ["Races", "Tieflings", "Alternate Racial Traits"]
tags = ["alternate", "tiefling"]
relations = [
  { kind = "part", target = "ref/race/tiefling", label = "alternate" },
]
[[sources]]
publication = "agents-of-evil"
page = "25"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/tiefling", replaces = ["spell-like-ability", "fiendish-sorcery"] },
]
+++

Once per day, a tiefling with this racial trait can smite a good-aligned creature. As a swift
action, the tiefling chooses one target within sight to smite. If this target is good, the tiefling
adds her Charisma bonus (if any) to attack rolls against the target and gains a bonus on damage
rolls against the target equal to her number of Hit Dice. This effect lasts until the first time the
tiefling successfully hits her designated target. This racial trait replaces fiendish sorcery and
the tiefling's spell-like ability.
