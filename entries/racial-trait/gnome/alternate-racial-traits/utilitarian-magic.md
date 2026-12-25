+++
id = "ref/racial-trait/gnome/alternate-racial-traits/utilitarian-magic"
kind = "racial_trait"
title = "Utilitarian Magic"
source_ids = ["inner-sea-races"]
section = ["Races", "Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "211"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["gnome-magic"] },
]
+++

Some gnomes develop practical magic to assist them with their obsessive projects. These gnomes add 1
to the DC of any saving throws against transmutation spells they cast. If their Intelligence score
is 11 or higher, they also gain the following spell-like abilities:
1/day—_[mage hand](ref/spell/mage-hand)_, _[open/close](ref/spell/open-close)_,
_[prestidigitation](ref/spell/prestidigitation)_, and _[unseen servant](ref/spell/unseen-servant)_.
The DC for these spells is equal to 10 + the spell's level + the gnome's Intelligence modifier. This
racial trait replaces gnome magic.
