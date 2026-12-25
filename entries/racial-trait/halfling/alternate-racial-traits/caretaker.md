+++
id = "ref/racial-trait/halfling/alternate-racial-traits/caretaker"
kind = "racial_trait"
title = "Caretaker"
source_ids = ["inner-sea-races"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "212"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["halfling-luck", "sure-footed", "weapon-familiarity"] },
]
+++

Humans often entrust halfling families with the care of children and animals, a task that has helped
them develop keen insight. Such halflings gain a +2 racial bonus on Sense Motive checks. In
addition, when they acquire an animal companion, bonded mount, cohort, or familiar, that creature
gains a +2 bonus to one ability score of the character's choice. This racial trait replaces halfling
luck, sure-footed, and weapon familiarity.
