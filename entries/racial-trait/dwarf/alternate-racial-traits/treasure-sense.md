+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/treasure-sense"
kind = "racial_trait"
title = "Treasure Sense"
source_ids = ["legacy-of-dragons"]
section = ["Races", "Dwarves", "Draconic Racial Traits", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "legacy-of-dragons"
page = "10"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["stability", "stonecunning"], note = "The book prints \"stonecutting\"." },
]
+++

**Race Point (RP) cost:** 2 RP

Some dwarves have learned to sense the presence of material wealth with dragonlike precision. This
ability functions as [scent](ref/umr/scent), except it can detect only precious metals (copper,
silver, and gold) and creatures primarily made of such materials. This trait replaces stability and
stonecutting.
