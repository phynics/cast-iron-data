+++
id = "ref/racial-trait/human/alternate-racial-traits/tribalistic"
kind = "racial_trait"
title = "Tribalistic"
source_ids = ["inner-sea-races"]
section = ["Races", "Humans", "Alternate Racial Traits"]
tags = ["alternate", "human"]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "214"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", changes = ["languages"], note = "The human starts with only the language of an ethnicity that has its own language.", gives = { bonus_languages = ["Common", "Giant", "Goblin", "Halfling"] } },
]
+++

Many humans naturally form into cliques or tribes, and these humans work exceptionally well with
those they view as fellow tribe members. Such humans gain a +2 racial bonus on attack rolls and
skill checks to use the aid another action to aid humans of the same ethnicity. Humans with this
racial trait must hail from an ethnicity that has its own language other than Common, and they only
start with that language; if they have high Intelligence scores, they can select their bonus
languages from among Common, Giant, Goblin, and Halfling. This racial trait alters starting and
bonus languages.
