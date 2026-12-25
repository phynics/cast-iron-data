+++
id = "ref/racial-trait/gnome/alternate-racial-traits/student-of-the-city"
kind = "racial_trait"
title = "Student of the City"
source_ids = ["heroes-of-the-streets"]
section = ["Races", "Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "heroes-of-the-streets"
page = "8"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["obsessive"] },
]
+++

Gnomes of the city learn all they can from newcomers and tend to make contacts in all quarters. They
gain a +2 racial bonus on Knowledge (local) checks, and can use that skill to gather information in
place of Diplomacy. This racial trait replaces obsessive.
