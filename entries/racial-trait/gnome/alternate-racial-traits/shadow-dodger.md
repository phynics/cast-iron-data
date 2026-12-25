+++
id = "ref/racial-trait/gnome/alternate-racial-traits/shadow-dodger"
kind = "racial_trait"
title = "Shadow Dodger"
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
  { race = "ref/race/gnome", replaces = ["defensive-training", "illusion-resistance"] },
]
+++

Gnomes with this trait gain a +4 dodge bonus to their AC against incorporeal creatures and partially
real creatures and objects, such as those created by
_[shadow conjuration](ref/spell/shadow-conjuration)_, but only if successfully disbelieved. This
racial trait replaces defensive training and illusion resistance.
