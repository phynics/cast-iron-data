+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/stoic"
kind = "racial_trait"
title = "Stoic"
source_ids = ["horror-adventures"]
section = ["Races", "Half-Orcs", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "40"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["intimidating", "orc-ferocity"] },
]
+++

Some half-orcs learn to suppress their strong emotions. They don't usually gain morale bonuses, but
instead gain a +2 racial bonus on saving throws against emotion and fear effects, and the DC to
intimidate them increases by 2. They can choose to gain morale bonuses when they would normally be
able to do so, but if they do, they lose the benefits from this racial trait for 24 hours. This
racial trait replaces intimidating and orc ferocity.
