+++
id = "ref/spell/fickle-winds"
kind = "spell"
title = "Fickle Winds"
aon = "SpellDisplay.aspx?ItemName=Fickle%20Winds"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fickle_winds", path = "json/spells4.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "219"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["air"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Cleric", level = 5 },
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 3 },
  { class = "Oracle", level = 5 },
  { class = "Ranger", level = 3 },
  { class = "Sorcerer", level = 5 },
  { class = "Spiritualist", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a tiny fan and an exotic feather)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Targets", value = "one or more Medium creatures/level, no two of which can be more than 30 ft. apart" },
]
duration = "1 minute/level (D)"
saving_throw = "none (see text)"
spell_resistance = "yes"
summary = { text = "Wind walls selectively block attacks.", publication = "ultimate-magic", page = "198" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Hunter, Ranger\
5: Arcanist, Cleric, Druid, Oracle, Sorcerer, Spiritualist, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a tiny fan and an exotic feather)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level (D)
Saving throw: none (see text)
Spell resistance: yes
Targets: one or more Medium creatures/level, no two of which can be more than 30 ft. apart
Descriptors: air
:::

You create a mobile cylinder of wind encompassing every target of the spell and protecting them as
wind wall, but not interfering with them in any way. For example, arrows and bolts fired at the
targets are deflected upward and miss, but the targets' own arrows or bolts pass through the wall as
if it were not there.

A Large creature counts as 4 Medium creatures for the purpose of how many targets you can effect
with the spell; a Huge creature counts as 8, a Gargantuan creature as 16, and a Colossal creature
as 32. This spell has no effect within the area of a higher-level wind or weather spell.
