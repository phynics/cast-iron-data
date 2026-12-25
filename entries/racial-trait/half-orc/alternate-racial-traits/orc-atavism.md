+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/orc-atavism"
kind = "racial_trait"
title = "Orc Atavism"
source_ids = ["inner-sea-races"]
section = ["Races", "Half-Orcs", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "212"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["ability-scores", "intimidating", "orc-blood", "orc-ferocity"], note = "A -2 penalty applies to one mental ability score of the choice of the player.", gives = { ability_modifiers = { strength = 2 }, subtypes = ["orc"] } },
]
+++

Some half-orcs have much stronger orc blood than human blood. Such half-orcs count as only half-orcs
and orcs (not also humans) for any effect related to race. They gain a +2 bonus to Strength and a -2
penalty to one mental ability score of their choice. Finally, they gain the
[ferocity](ref/umr/ferocity) universal monster ability. This racial trait replaces the half-orc's
usual racial ability score modifiers, as well as intimidating, orc blood, and orc ferocity.
