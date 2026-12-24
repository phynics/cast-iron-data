+++
id = "ref/feat/deconstruct-spell"
kind = "feat"
title = "Deconstruct Spell"
aon = "FeatDisplay.aspx?ItemName=Deconstruct%20Spell"
source_ids = ["plane-hoppers-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "deconstruct_spell", path = "json/feat04.json" },
]
relations = [
  { kind = "prerequisite", target = "ref/feat/improved-counterspell", label = "or" },
]
[[sources]]
publication = "plane-hoppers-handbook"
page = "14"

[fields]
kind = "feat"
prerequisites = "Improved Counterspell or ability to cast dispel magic or greater dispel magic, aphorite, crystalline dust racial trait."
prerequisite_feats = ["ref/feat/improved-counterspell"]
benefit = "Once per day when you successfully counterspell or dispel a spell, you can instead deconstruct the spell to regain a number of rounds of your crystalline dust racial trait equal to half the level of the spell. You can't use this feat to gain more than your maximum number of rounds of your crystalline dust racial trait."
+++

You deconstruct a spell into its constituent glyphs, storing them to replenish your crystalline
dust.\
**Prerequisites:** [Improved Counterspell](ref/feat/improved-counterspell) or ability to cast
_[dispel magic](ref/spell/dispel-magic)_ or
_[greater dispel magic](ref/spell/dispel-magic-greater)_, [aphorite](ref/race/aphorite), crystalline
dust racial trait.\
**Benefit:** Once per day when you successfully [counterspell](ref/rule/counterspells) or
[dispel](ref/spell/dispel-magic) a spell, you can instead deconstruct the spell to regain a number
of rounds of your crystalline dust racial trait equal to half the level of the spell. You can't use
this feat to gain more than your maximum number of rounds of your crystalline dust racial trait.
