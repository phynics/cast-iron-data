+++
id = "ref/racial-trait/fetchling/alternate-racial-traits/unnerving-gaze"
kind = "racial_trait"
title = "Unnerving Gaze"
source_ids = ["agents-of-evil"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
relations = [
  { kind = "part", target = "ref/race/fetchling", label = "alternate" },
]
[[sources]]
publication = "agents-of-evil"
page = "24"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/fetchling", replaces = ["spell-like-abilities"] },
]
+++

Some fetchlings gain an upsetting gaze attack that they can activate three times per day as a
standard action, affecting all creatures within a 30-foot cone that can see. All creatures that meet
the fetchling's unnerving gaze are shaken for 1 round (DC = 10 + 1/2 the fetchling's character
level + her Charisma modifier; Will negates). When the fetchling reaches 9th level, her gaze instead
causes creatures to be staggered. When the fetchling reaches 13th level, her gaze instead causes
creatures to be stunned. Unnerving gaze is a mind-affecting fear effect. This racial trait replaces
the fetchling's spell-like abilities.
