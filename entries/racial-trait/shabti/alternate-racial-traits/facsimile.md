+++
id = "ref/racial-trait/shabti/alternate-racial-traits/facsimile"
kind = "racial_trait"
title = "Facsimile"
source_ids = ["plane-hoppers-handbook"]
section = ["Races", "Shabti", "Alternate Racial Traits"]
tags = ["alternate", "shabti"]
relations = [
  { kind = "part", target = "ref/race/shabti", label = "alternate" },
]
[[sources]]
publication = "plane-hoppers-handbook"
page = "23"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/shabti", replaces = ["immune-to-undeath"], changes = ["native-outsider"], note = "Counts as humanoid (human) as well as outsider (native)." },
]
+++

A few shabti are made with such skill they are nearly perfect copies of a mortal. Shabti with this
racial trait appear to be human, save perhaps for minor features like unusual skin color. They count
as humanoid (human) as well as outsider (native) for all purposes (such as humanoid-affecting spells
like _[charm person](ref/spell/charm-person)_).

This racial trait replaces immune to undeath and alters the native subtype.
