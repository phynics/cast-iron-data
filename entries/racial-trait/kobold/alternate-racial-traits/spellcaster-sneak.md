+++
id = "ref/racial-trait/kobold/alternate-racial-traits/spellcaster-sneak"
kind = "racial_trait"
title = "Spellcaster Sneak"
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

Traversing the tunnels near big, nasty, hungry creatures, you learned to keep quiet—and to keep your
spells quiet too. You gain a +2 racial bonus on Stealth checks, and once per day you can gain the
benefit of the [Silent Spell](ref/feat/silent-spell) feat on a spell you cast. This racial trait
replaces crafty.
