+++
id = "ref/spell/ash-storm"
kind = "spell"
title = "Ash Storm"
aon = "SpellDisplay.aspx?ItemName=Ash%20Storm"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ash_storm", path = "json/spells.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "207"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["fire"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a pinch of ash)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Area", value = "cylinder (40-ft. radius, 20 ft. high)" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Hamper vision and movement.", publication = "ultimate-magic", page = "199" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Arcanist, Druid, Hunter, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a pinch of ash)
Range: long (400 ft. + 40 ft./level)
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Area: cylinder (40-ft. radius, 20 ft. high)
Subschool: creation
Descriptors: fire
:::

Driving ash blocks all sight (even [darkvision](ref/rule/darkvision)) within the spell's area of
effect, and falling cinders cause the ground in the area to become difficult terrain.
