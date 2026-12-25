+++
id = "ref/racial-trait/human/alternate-racial-traits/psychic-defense"
kind = "racial_trait"
title = "Psychic Defense"
source_ids = ["horror-adventures"]
section = ["Races", "Humans", "Alternate Racial Traits"]
tags = ["alternate", "human"]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "41"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", replaces = ["bonus-feat"] },
]
+++

Humans from cultures steeped in the occult sometimes train their minds to resist outside influence.
They gain a +2 racial bonus on saving throws against psychic spells and spell-like abilities,
including those that originate from the [psychic magic](ref/umr/psychic-magic) ability. This racial
trait replaces the bonus feat trait.
