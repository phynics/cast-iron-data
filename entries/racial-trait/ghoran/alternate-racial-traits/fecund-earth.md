+++
id = "ref/racial-trait/ghoran/alternate-racial-traits/fecund-earth"
kind = "racial_trait"
title = "Fecund Earth"
source_ids = ["wilderness-origins"]
section = ["Races", "Ghorans", "Alternate Racial Traits"]
tags = ["alternate", "ghoran"]
relations = [
  { kind = "part", target = "ref/race/ghoran", label = "alternate" },
]
[[sources]]
publication = "wilderness-origins"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ghoran", replaces = ["natural-magic", "past-life-knowledge"] },
]
+++

Ghorans were created to provide nourishment to creatures, but Ghorus also intended for the ghorans
to help the land around them to grow and thrive. Once per day, a ghoran with this racial trait can
cast _[plant growth](ref/spell/plant-growth)_ as a spell-like ability with a caster level equal to
the ghoran's character level.

This replaces past-life knowledge and nature magic.
