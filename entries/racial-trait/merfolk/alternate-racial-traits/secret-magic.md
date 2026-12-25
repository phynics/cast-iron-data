+++
id = "ref/racial-trait/merfolk/alternate-racial-traits/secret-magic"
kind = "racial_trait"
title = "Secret Magic"
source_ids = ["inner-sea-races"]
section = ["Races", "Merfolk", "Alternate Racial Traits"]
tags = ["alternate", "merfolk"]
relations = [
  { kind = "part", target = "ref/race/merfolk", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "216"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/merfolk", replaces = ["armor"], changes = ["slow-speed"], gives = { speeds = { swim = 40 } } },
]
+++

Merfolk sometimes manifest magical powers they are unwilling to explain to non-merfolk, leading
scholars to speculate that the magic originates from the merfolk's rumored eldritch patrons. Such
merfolk have only a 40-foot swim speed, but they add +1 to the DC of any enchantment spells they
cast, and if they have a Charisma score of 13 or higher, they gain the ability to cast the following
spell-like abilities: At will—_[speak with animals](ref/spell/speak-with-animals)_ (aquatic animals
only); 1/day—_[fins to feet](ref/spell/fins-to-feet)_ (self only),
_[hydraulic push](ref/spell/hydraulic-push)_. This racial trait replaces the armor racial trait and
alters the merfolk's movement speed.
