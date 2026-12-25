+++
id = "ref/racial-trait/dhampir/alternate-racial-traits/heir-to-undying-nobility"
kind = "racial_trait"
title = "Heir to Undying Nobility"
source_ids = ["inner-sea-races"]
section = ["Races", "Dhampirs", "Alternate Racial Traits"]
tags = ["alternate", "dhampir"]
relations = [
  { kind = "part", target = "ref/race/dhampir", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dhampir", replaces = ["spell-like-ability"] },
]
+++

Descended from undead nobility, perhaps from Geb, Nidal, or Ustalav, some dhampirs inherit a bit of
their ancestors' ability to control living beings. They can use _[command](ref/spell/command)_ and
_[charm person](ref/spell/charm-person)_ each once per day. This racial trait replaces the
spell-like ability racial trait.
