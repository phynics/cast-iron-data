+++
id = "ref/racial-trait/gnome/alternate-racial-traits/vivacious"
kind = "racial_trait"
title = "Vivacious"
source_ids = ["inner-sea-races"]
section = ["Races", "Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "211"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["gnome-magic", "keen-senses"] },
]
+++

Some gnomes retain a trace of the vitality of the First World. These gnomes recover 50% more hit
points (minimum 1) whenever they recover hit points from rest. Whenever they are healed of hit point
damage by a spell, they heal an additional amount equal to 1/2 the spell's caster level (minimum 0).
The extra healing does not apply to spells that grant fast healing or similar effects. This racial
trait replaces gnome magic and keen senses.
