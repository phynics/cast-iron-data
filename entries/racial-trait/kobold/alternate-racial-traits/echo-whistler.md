+++
id = "ref/racial-trait/kobold/alternate-racial-traits/echo-whistler"
kind = "racial_trait"
title = "Echo Whistler"
source_ids = ["kobolds-of-golarion"]
section = ["Races", "Kobolds", "Alternate Racial Traits"]
tags = ["alternate", "kobold"]
relations = [
  { kind = "part", target = "ref/race/kobold", label = "alternate" },
]
[[sources]]
publication = "kobolds-of-golarion"
page = "7"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/kobold", replaces = ["crafty"] },
]
+++

By observing the noises in underground tunnels, you learned to uncannily mimic any voice or sound
you heard. Three times per day, you can attempt to trick someone in this way by making a Bluff check
against the listener's Sense Motive check. You get a +2 circumstance bonus on this check if you're
in tunnels or other structures where your voice can echo. This racial trait replaces crafty.
