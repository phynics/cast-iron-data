+++
id = "ref/carried/advanced-race-guide/races/ifrits/alternate-racial-traits/efreeti-magic"
kind = "racial_trait"
title = "Efreeti Magic"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ifrits", "Alternate Racial Traits"]
tags = ["alternate", "ifrit"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ifrits/Alternate Racial Traits/Efreeti Magic", path = "advanced_race_guide/racial_trait/ifrit/efreeti_magic.json" },
]
relations = [
  { kind = "part", target = "ref/race/ifrit", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "126"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ifrit", replaces = ["spell-like-ability"] },
]
+++

Some ifrits inherit an efreeti ancestor's ability to magically change a creature's size. They can
cast either _[enlarge person](ref/spell/enlarge-person)_ or
_[reduce person](ref/spell/reduce-person)_ (the ifrit chooses when using this ability) once per day
as a [spell-like ability](ref/umr/spell-like-abilities) (caster level equals the ifrit's level). The
ifrit can use this ability to affect other ifrits as though they were humanoid creatures. This
racial trait replaces the spell-like ability racial trait.
