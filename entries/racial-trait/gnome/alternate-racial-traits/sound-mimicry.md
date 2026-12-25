+++
id = "ref/racial-trait/gnome/alternate-racial-traits/sound-mimicry"
kind = "racial_trait"
title = "Sound Mimicry"
source_ids = ["heroes-from-the-fringe"]
section = ["Races", "Gnomes", "Segada Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "heroes-from-the-fringe"
page = "16"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["weapon-familiarity"] },
]
+++

Gnomes with this racial trait are skilled at imitating sounds and voices. Doing so requires a Bluff
check opposed by the listener's Sense Motive check, and the gnome gains a +4 racial bonus on Bluff
checks to mimic sounds (including accents and speech patterns) she has listened to for at least 10
minutes. Listeners unfamiliar with a particular sound take a -4 penalty on the Sense Motive check.

This replaces weapon familiarity.
