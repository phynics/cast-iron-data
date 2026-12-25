+++
id = "ref/racial-trait/gnome/alternate-racial-traits/dirty-trickster"
kind = "racial_trait"
title = "Dirty Trickster"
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
  { race = "ref/race/gnome", replaces = ["defensive-training", "hatred", "keen-senses"] },
]
+++

All gnomes love pranks, but some specialize in those improvised during battle. These gnomes gain a
+2 racial bonus on [dirty trick](ref/rule/dirty-trick) combat maneuvers. They need not meet the
Intelligence requirement to select [Combat Expertise](ref/feat/combat-expertise),
[Improved Dirty Trick](ref/feat/improved-dirty-trick), and any feat with Improved Dirty Trick as a
prerequisite. This racial trait replaces defensive training, hatred, and keen senses.
