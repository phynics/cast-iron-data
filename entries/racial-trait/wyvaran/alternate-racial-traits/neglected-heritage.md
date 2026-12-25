+++
id = "ref/racial-trait/wyvaran/alternate-racial-traits/neglected-heritage"
kind = "racial_trait"
title = "Neglected Heritage"
source_ids = ["legacy-of-dragons"]
section = ["Races", "Wyvarans", "Alternate Racial Traits"]
tags = ["alternate", "wyvaran"]
relations = [
  { kind = "part", target = "ref/race/wyvaran", label = "alternate" },
]
[[sources]]
publication = "legacy-of-dragons"
page = "18"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/wyvaran", changes = ["languages"], note = "Draconic cannot be a bonus language.", gives = { languages = ["Common"] } },
]
+++

Because of their dwindling population and cultural stagnation, some wyvarans have given up on their
people, favoring a life among other races instead. These wyvarans lose Draconic as a starting
language, but gain a +1 racial bonus on Diplomacy checks when making requests and gathering
information. They can't take Draconic as a bonus language, but can learn it normally with
Linguistics. This ability alters the wyvaran's languages.
