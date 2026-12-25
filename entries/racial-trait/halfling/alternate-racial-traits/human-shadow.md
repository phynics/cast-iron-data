+++
id = "ref/racial-trait/halfling/alternate-racial-traits/human-shadow"
kind = "racial_trait"
title = "Human Shadow"
source_ids = ["inner-sea-races"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "213"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["keen-senses", "sure-footed"] },
]
+++

Halflings seem to pop up wherever humans are found, in part because they actively support and move
with human explorers, settlers, and travelers without drawing attention to themselves. These
halflings can use Stealth to hide behind creatures at least one size category larger than
themselves, without any other source of concealment or cover. As long as the halflings are within 30
feet of a human, they gain a +2 racial bonus on Sleight of Hand checks and Stealth checks. This
racial trait replaces keen senses and sure-footed.
