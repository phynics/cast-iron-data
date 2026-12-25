+++
id = "ref/racial-trait/duergar/alternate-racial-traits/magical-taskmaster"
kind = "racial_trait"
title = "Magical Taskmaster"
source_ids = ["inner-sea-races"]
section = ["Races", "Duergar", "Alternate Racial Traits"]
tags = ["alternate", "duergar"]
relations = [
  { kind = "part", target = "ref/race/duergar", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/duergar", changes = ["spell-like-abilities"], note = "Replaces only invisibility." },
]
+++

Some duergar demonstrate magic of a more insidious kind than the rest of their kin, a difference
that is often taken to be a sign of Droskar's blessing. They can use
_[charm person](ref/spell/charm-person)_ once per day as a spell-like ability. The save DC is equal
to 10 + 1/2 duergar's Hit Dice + duergar's Wisdom modifier. This racial trait replaces the
_[invisibility](ref/spell/invisibility)_ spell-like ability racial trait.
