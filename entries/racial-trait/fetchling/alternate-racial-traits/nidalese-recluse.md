+++
id = "ref/racial-trait/fetchling/alternate-racial-traits/nidalese-recluse"
kind = "racial_trait"
title = "Nidalese Recluse"
source_ids = ["blood-of-shadows"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
relations = [
  { kind = "part", target = "ref/race/fetchling", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "6"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/fetchling", changes = ["spell-like-abilities"] },
]
+++

Some fetchlings learn how to deflect unwanted attention. Fetchlings with this racial trait can use
_[sanctuary](ref/spell/sanctuary)_ once per day as a spell-like ability. When such a fetchling
reaches 9th level in any combination of classes, he gains _[nondetection](ref/spell/nondetection)_
(self only) as a spell-like ability usable once per day, and at 13th level, he gains
_[veil](ref/spell/veil)_ (self only) usable once per day. A fetchling's caster level is equal to his
total Hit Dice. This racial trait modifies the fetchling's spell-like abilities racial trait.
