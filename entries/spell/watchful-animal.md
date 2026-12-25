+++
id = "ref/spell/watchful-animal"
kind = "spell"
title = "Watchful Animal"
aon = "SpellDisplay.aspx?ItemName=Watchful%20Animal"
source_ids = ["spymasters-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "watchful_animal", path = "json/spells11.json" },
]
access = [
  { who = "ref/rule/aff-i-school", strength = "common" },
]
[[sources]]
publication = "spymasters-handbook"
page = "22"

[fields]
kind = "spell"
school = "divination"
subschools = ["scrying"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
  { class = "Ranger", level = 4 },
  { class = "Shaman", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "10 minutes"
components = "V, S, M/DF (a desiccated fly)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "magical sensor" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Companion or familiar becomes your scrying spy. It acts like a greater insect spy.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 4: Arcanist, Druid, Hunter, Ranger, Shaman, Sorcerer, Witch, Wizard
Casting time: 10 minutes
Components: V, S, M/DF (a desiccated fly)
Range: medium (100 ft. + 10 ft./level)
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Effect: magical sensor
Subschool: scrying
:::

You place a scrying sensor on your animal companion or familiar. This allows the animal companion or
familiar to function as if it were an insect summoned by the greater insect spy spell. The animal
companion or familiar does not change shape, nor does it lose the ability to make its own decisions,
but it receives orders and gives answers as per insects summoned by that spell, and you can sense
its direction and distance and receive sensory input from it as with that spell.
