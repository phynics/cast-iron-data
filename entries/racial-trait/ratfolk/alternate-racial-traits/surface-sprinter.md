+++
id = "ref/racial-trait/ratfolk/alternate-racial-traits/surface-sprinter"
kind = "racial_trait"
title = "Surface Sprinter"
source_ids = ["monster-codex"]
section = ["Races", "Ratfolk", "Alternate Racial Traits"]
tags = ["alternate", "ratfolk"]
relations = [
  { kind = "part", target = "ref/race/ratfolk", label = "alternate" },
]
[[sources]]
publication = "monster-codex"
page = "176"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ratfolk", replaces = ["slow-speed", "darkvision"] },
]
gives = { speeds = { land = 30 }, senses = [{ sense = "low-light vision" }] }
+++

Some ratfolk spend as much time as they can aboveground and become very fast runners. This comes at
the cost of their night vision, which becomes less acute after years of sunlight. These ratfolk gain
[low-light vision](ref/rule/low-light-vision) and have a base speed of 30 feet. This racial trait
replaces [darkvision](ref/rule/darkvision) and slow speed.
