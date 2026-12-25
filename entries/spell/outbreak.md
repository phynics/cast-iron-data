+++
id = "ref/spell/outbreak"
kind = "spell"
title = "Outbreak"
aon = "SpellDisplay.aspx?ItemName=Outbreak"
source_ids = ["villain-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "outbreak", path = "json/spells7.json" },
]
access = [
  { who = "ref/faith/urgathoa", strength = "common" },
]
[[sources]]
publication = "villain-codex"
page = "69"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Area", value = "20-ft. burst" },
]
duration = "instantaneous"
saving_throw = "Fortitude partial"
spell_resistance = "yes"
summary = { text = "Diseased creatures cough and infect those nearby. A save means only 1 round fatigued.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 2: Antipaladin, Cleric, Druid, Hunter, Oracle, Warpriest\
3: Arcanist, Bloodrager, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Fortitude partial
Spell resistance: yes
Area: 20-ft. burst
:::

You cause any diseased creatures in the area to become extremely contagious. Any affected creature
is overcome by a fit of wracking coughs, causing it to become fatigued and exposing any creatures
within 10 feet of the diseased creature to the diseases it carries. On a successful save, a creature
is fatigued for 1 round and doesn't have a chance to infect nearby creatures.
