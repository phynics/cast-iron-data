+++
id = "ref/eq-material/blightburn"
kind = "item"
title = "Blightburn"
source_ids = ["heroes-of-the-darklands", "kobolds-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blightburn", path = "json/equipment_special_materials.json" },
]
access = [
  { who = "ref/race/kobold", strength = "common" },
]
[[sources]]
publication = "heroes-of-the-darklands"
page = "24"
[[sources]]
publication = "kobolds-of-golarion"
page = "29"

[fields]
kind = "item"
category = "Special Materials"
+++

The mineral blightburn is the deadliest radioactive substance in the Darklands. It's a highly
radioactive crystalline mineral that grows in isolated pockets throughout the Darklands, from
Nar-Voth all the way down to Orv. When exposed to air, blightburn crystals give off a deep green
glow as bright as a candle. Any creature coming into physical contact with a blightburn crystal
takes 2d6 points of fire damage per round, and creatures within 60 feet of blightburn crystals are
exposed to [blightburn sickness](ref/disease/blightburn-sickness). Blightburn radiation interferes
with spells of the teleportation subschool. A character attempting to teleport into or out of an
area of blightburn radiation must succeed at a caster level check (DC = the Fortitude save DC for
the radiation) to successfully cast the spell.

|Radiation Level|Fort DC|Initial Effect|Secondary Effect|
| --- | --- | --- | --- |
|Low|13|1 [Con drain](ref/rule/ability-damage-drain)|1 Cha damage/day|
|Medium|17|1d4 Con drain|1d4 Cha damage/day|
|High|22|2d4 Con drain|1d6 Cha damage/day|
|Severe|30|4d6 Con drain|2d6 Cha damage/day|

> **Also see:** [Blightburn sickness](ref/disease/blightburn-sickness)
