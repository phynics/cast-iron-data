+++
id = "ref/spell/stone-call"
kind = "spell"
title = "Stone Call"
aon = "SpellDisplay.aspx?ItemName=Stone%20Call"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "stone_call", path = "json/spells9.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "247"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["earth"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "cylinder (40-ft. radius, 20 ft. high)" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "2d6 damage to all creatures in area.", publication = "advanced-players-guide", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Arcanist, Bloodrager, Druid, Hunter, Magus, Ranger, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, DF
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Area: cylinder (40-ft. radius, 20 ft. high)
Subschool: creation
Descriptors: earth
:::

A rain of dirt, gravel, and small pebbles fills the area, dealing 2d6 points of bludgeoning damage
to every creature in the area. This damage only occurs once, when the spell is cast. For the
remaining duration of the spell, this debris covers the ground, making the entire area difficult
terrain. At the end of the duration, the rocks disappear, leaving no after-effects (other than the
damage dealt).
