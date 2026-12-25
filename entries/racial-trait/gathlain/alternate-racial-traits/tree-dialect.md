+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/tree-dialect"
kind = "racial_trait"
title = "Tree Dialect"
source_ids = ["ultimate-wilderness"]
section = ["Races", "Gathlains", "Alternate Racial Traits"]
tags = ["alternate", "gathlain"]
relations = [
  { kind = "part", target = "ref/race/gathlain", label = "alternate" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "10"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gathlain", replaces = ["spell-like-abilities"] },
]
+++

A rare few gathlains are born with the knowledge of an ancient way of speech that allows them to
communicate with trees. Once per day, they can cast
_[speak with plants](ref/spell/speak-with-plants)_ (trees only) as a spell-like ability with a
caster level equal to the gathlain's character level.

This replaces spell-like abilities.
