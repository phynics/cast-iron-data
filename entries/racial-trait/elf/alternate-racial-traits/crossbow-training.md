+++
id = "ref/racial-trait/elf/alternate-racial-traits/crossbow-training"
kind = "racial_trait"
title = "Crossbow Training"
source_ids = ["pathfinder-124-city-in-the-deep"]
section = ["Races", "Elves", "Mordant Spire Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "pathfinder-124-city-in-the-deep"
page = "79"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["weapon-familiarity"] },
]
+++

Mordant Spire elves train with weapons that can be used underwater. An elf with this trait can
reload a light crossbow as a free action and a heavy crossbow as a move action, provided that she is
proficient with the weapon. If she selects the [Rapid Reload](ref/feat/rapid-reload) feat for a
heavy crossbow, she can reload the weapon as a free action. This racial trait replaces weapon
familiarity.
