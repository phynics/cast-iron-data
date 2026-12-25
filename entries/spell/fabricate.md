+++
id = "ref/spell/fabricate"
kind = "spell"
title = "Fabricate"
aon = "SpellDisplay.aspx?ItemName=Fabricate"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fabricate", path = "json/spells4.json" },
]
[[sources]]
publication = "core-rulebook"
page = "280"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Occultist", level = 5 },
  { class = "Psychic", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "see text"
components = "V, S, M (the original material, which costs the same amount as the raw materials required to craft the item to be created)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "up to 10 cu. ft./level; see text" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Transforms raw materials into finished items.", publication = "core-rulebook", page = "236" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Arcanist, Occultist, Psychic, Sorcerer, Wizard
Casting time: see text
Components: V, S, M (the original material, which costs the same amount as the raw materials required to craft the item to be created)
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: up to 10 cu. ft./level; see text
:::

You convert material of one sort into a product that is of the same material. Creatures or magic
items cannot be created or transmuted by the fabricate spell. The quality of items made by this
spell is commensurate with the quality of material used as the basis for the new fabrication. If you
work with a mineral, the target is reduced to 1 cubic foot per level instead of 10 cubic feet.

You must make an appropriate Craft check to fabricate articles requiring a high degree of
craftsmanship.

Casting requires 1 round per 10 cubic feet of material to be affected by the spell.
