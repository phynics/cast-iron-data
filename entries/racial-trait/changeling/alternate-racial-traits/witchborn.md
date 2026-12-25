+++
id = "ref/racial-trait/changeling/alternate-racial-traits/witchborn"
kind = "racial_trait"
title = "Witchborn"
source_ids = ["inner-sea-races"]
section = ["Races", "Changelings", "Alternate Racial Traits"]
tags = ["alternate", "changeling"]
relations = [
  { kind = "part", target = "ref/race/changeling", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/changeling", changes = ["ability-scores"], gives = { ability_modifiers = { constitution = -2, intelligence = 2, charisma = 2 } } },
]
+++

Most changelings are talented witches. They gain a +2 bonus to Intelligence and Charisma instead of
a +2 bonus to Wisdom and Charisma. This racial trait alters the changeling's racial ability score
modifiers.
