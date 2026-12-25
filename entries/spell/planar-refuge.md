+++
id = "ref/spell/planar-refuge"
kind = "spell"
title = "Planar Refuge"
aon = "SpellDisplay.aspx?ItemName=Planar%20Refuge"
source_ids = ["heroes-of-the-wild"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "planar_refuge", path = "json/spells7.json" },
]
[[sources]]
publication = "heroes-of-the-wild"
page = "31"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Cleric", level = 7 },
  { class = "Druid", level = 7 },
  { class = "Oracle", level = 7 },
  { class = "Shaman", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Summoner", level = 6 },
  { class = "Witch", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 hour"
components = "V, S, M (precious stones worth 500 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "50-ft.-radius area of safe environment" },
]
duration = "1 day/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Make a 50-ft. safe wild haven on another plane. Edible plants grow there.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 6: Summoner\
7: Arcanist, Cleric, Druid, Oracle, Shaman, Sorcerer, Witch, Wizard
Casting time: 1 hour
Components: V, S, M (precious stones worth 500 gp)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 day/level
Saving throw: none
Spell resistance: no
Effect: 50-ft.-radius area of safe environment
Subschool: creation
:::

This spell enforces the rules of the Material Plane on other planes of existence. Upon casting this
spell on another plane, a spherical pocket of wilderness terrain forms around the designated point.
The affected area defies the local climate and planar traits, suppressing any harmful environmental
effects such as toxicity, extreme temperatures, or lack of air (though this spell doesn't affect
gravity). The area also becomes lush with edible plants whose appearance, taste, and smell bear
characteristics distinct to the environment. On a negative-dominant plane, for example, the plants
grow ghastly white leaves and taste bitter. Though planar refuge can be cast on any plane of
existence other than the Material Plane, it requires a body of solid matter at least as large as its
area to function.

Planar refuge can be made permanent with a [permanency](ref/spell/permanency) spell cast by a caster
of 11th level or higher at a cost of 7,500 gp.
