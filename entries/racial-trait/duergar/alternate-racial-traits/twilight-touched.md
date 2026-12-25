+++
id = "ref/racial-trait/duergar/alternate-racial-traits/twilight-touched"
kind = "racial_trait"
title = "Twilight-Touched"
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
  { race = "ref/race/duergar", changes = ["spell-like-abilities"], note = "Replaces only invisibility." },
]
+++

While most duergar have the power to become invisible, a few are instead able to extinguish the
light around them. Duergar with this racial trait can use
_[dust of twilight](ref/spell/dust-of-twilight)_ once per day as a
[spell-like ability](ref/umr/spell-like-abilities), using their character level as their caster
level. This racial trait replaces the _invisibility_ spell-like ability.
