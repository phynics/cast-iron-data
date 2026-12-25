+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/siege-survivor"
kind = "racial_trait"
title = "Siege Survivor"
source_ids = ["inner-sea-races"]
section = ["Races", "Dwarves", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "210"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["greed", "hatred", "hardy"] },
]
+++

Dwarves who make their homes in the Sky Citadels are trained to outlast sieges and serve as vigilant
guards. They gain [Endurance](ref/feat/endurance) as a bonus feat. In addition, during rounds in
which they have not moved, they gain a +1 racial bonus on attack rolls against foes who also did not
move since their last turn. This racial trait replaces greed, hardy, and hatred.
