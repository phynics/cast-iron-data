+++
id = "ref/racial-trait/duergar/alternate-racial-traits/ironskinned"
kind = "racial_trait"
title = "Ironskinned"
source_ids = ["monster-codex"]
section = ["Races", "Duergar", "Alternate Racial Traits"]
tags = ["alternate", "duergar"]
relations = [
  { kind = "part", target = "ref/race/duergar", label = "alternate" },
]
[[sources]]
publication = "monster-codex"
page = "44"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/duergar", changes = ["spell-like-abilities"], note = "Replaces only enlarge person." },
]
+++

The soul of the earth infuses some duergar, giving them the ability to harden their skin. Duergar
with this racial trait can use _[ironskin](ref/spell/ironskin)_ once per day as a
[spell-like ability](ref/umr/spell-like-abilities), using their character level as their caster
level. This racial trait replaces the _[enlarge person](ref/spell/enlarge-person)_ spell-like
ability.
