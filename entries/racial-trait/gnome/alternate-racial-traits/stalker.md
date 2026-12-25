+++
id = "ref/racial-trait/gnome/alternate-racial-traits/stalker"
kind = "racial_trait"
title = "Stalker"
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
  { race = "ref/race/gnome", replaces = ["defensive-training", "hatred", "obsessive"] },
]
+++

Some gnomes become obsessed with specific individuals. Once per day, such a gnome can observe a
creature for 10 minutes. After that, she gains a +1 bonus on Bluff, Knowledge, Perception, Sense
Motive, and Survival checks against that creature. She also gains a +1 bonus on weapon attack and
damage rolls against that creature. These bonuses last for 1 day. This racial trait replaces
defensive training, hatred, and obsessive.
