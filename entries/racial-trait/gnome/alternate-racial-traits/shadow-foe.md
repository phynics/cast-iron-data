+++
id = "ref/racial-trait/gnome/alternate-racial-traits/shadow-foe"
kind = "racial_trait"
title = "Shadow Foe"
source_ids = ["horror-adventures"]
section = ["Races", "Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "39"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["defensive-training", "hatred"] },
]
+++

Gnomes with this trait receive a +1 bonus on attack rolls and to their AC against humanoids of the
[dark folk](ref/subtype/dark-folk) and wayang subtypes, and outsiders native to the Shadow Plane.
This racial trait replaces defensive training and hatred.
