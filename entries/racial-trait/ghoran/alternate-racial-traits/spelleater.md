+++
id = "ref/racial-trait/ghoran/alternate-racial-traits/spelleater"
kind = "racial_trait"
title = "Spelleater"
source_ids = ["ultimate-wilderness"]
section = ["Races", "Ghorans", "Alternate Racial Traits"]
tags = ["alternate", "ghoran"]
relations = [
  { kind = "part", target = "ref/race/ghoran", label = "alternate" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "16"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ghoran", replaces = ["natural-magic", "past-life-knowledge"] },
]
+++

Ghorans were originally created to survive and thrive in a magic-blasted wasteland, and over the
centuries some ghorans have adapted greater abilities to overcome magic in general. Once per day,
the ghoran can cast _[dispel magic](ref/spell/dispel-magic)_ as a spell-like ability, with a caster
level equal to the ghoran's character level. If the ghoran's favored class is a spellcasting class,
the ghoran gains a +2 racial bonus on dispel checks.

This replaces past-life knowledge and nature magic.
