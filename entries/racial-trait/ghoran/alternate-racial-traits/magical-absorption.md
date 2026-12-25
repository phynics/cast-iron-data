+++
id = "ref/racial-trait/ghoran/alternate-racial-traits/magical-absorption"
kind = "racial_trait"
title = "Magical Absorption"
source_ids = ["wilderness-origins"]
section = ["Races", "Ghorans", "Alternate Racial Traits"]
tags = ["alternate", "ghoran"]
relations = [
  { kind = "part", target = "ref/race/ghoran", label = "alternate" },
]
[[sources]]
publication = "wilderness-origins"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ghoran", replaces = ["natural-magic", "past-life-knowledge"] },
]
+++

Many ghorans are resistant to magic or able to dispel it. Some ghorans even gain nourishment from
absorbing magic. Whenever such a ghoran succeeds at a saving throw against a spell or spell-like
ability, she regains 1 hit point per level of the spell, though this affects the ghoran only if she
is above 0 hit points. A ghoran can use this ability a number of times per day equal to her level.

This replaces past-life knowledge and nature magic.
