+++
id = "ref/racial-trait/elf/alternate-racial-traits/elven-arrogance"
kind = "racial_trait"
title = "Elven Arrogance"
source_ids = ["inner-sea-races"]
section = ["Races", "Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "211"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", changes = ["elven-immunities", "languages"], note = "An elf from Tian Xia can select Senzar instead of Sylvan.", gives = { languages = ["Elven"], bonus_languages = ["Azlanti", "Celestial", "Draconic", "Sylvan"] } },
]
+++

Some elves are so convinced of elven superiority, or else otherwise so xenophobic, that they have
difficulty seeing the point in communicating with "lesser" races. Their racial bonus on saving
throws against enchantments increases by 1 (to +3) against such effects from non-elf humanoids, but
they begin play speaking only Elven, and if they have high Intelligence scores, they can select
bonus languages from only Azlanti, Celestial, Draconic, and Sylvan (or Senzar instead of Sylvan if
they hail from Tian Xia).
