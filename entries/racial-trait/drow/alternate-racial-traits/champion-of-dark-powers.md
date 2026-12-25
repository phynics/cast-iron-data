+++
id = "ref/racial-trait/drow/alternate-racial-traits/champion-of-dark-powers"
kind = "racial_trait"
title = "Champion of Dark Powers"
source_ids = ["agents-of-evil"]
section = ["Races", "Drow", "Alternate Racial Traits"]
tags = ["alternate", "drow"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
]
[[sources]]
publication = "agents-of-evil"
page = "24"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", changes = ["spell-resistance"] },
]
+++

Some drow offer themselves to dark patrons, particularly demon lords. Drow with this racial trait
apply their spell resistance only against spells with the good or healing descriptor or against
spells cast by a divine spellcaster who worships a good-aligned deity. Anytime a drow with this
racial trait casts a spell with the evil descriptor, the DC to resist the spell's effects increases
by 2. This modifies the spell resistance racial trait.
