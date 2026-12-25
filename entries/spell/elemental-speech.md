+++
id = "ref/spell/elemental-speech"
kind = "spell"
title = "Elemental Speech"
aon = "SpellDisplay.aspx?ItemName=Elemental%20Speech"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "elemental_speech", path = "json/spells4.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "218"

[fields]
kind = "spell"
school = "divination"
descriptors = ["air", "earth", "fire", "water"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Mesmerist", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (iron filings)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "You can speak with elementals and some creatures.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: divination \[air, earth, fire, or water\]
Level: 2: Arcanist, Druid, Hunter, Sorcerer, Wizard\
3: Bard, Cleric, Mesmerist, Oracle, Skald, Warpriest
Casting time: 1 standard action
Components: V, S, M (iron filings)
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

This spell enables you to converse with creatures associated with a chosen element, including but
not limited to true elemental creatures. This spell gains the elemental subtype based on the version
of the spell you cast. Elemental speech does not guarantee a friendly reaction; it merely enables
communication. You may converse with all creatures of the selected type with an Intelligence score
of 1 or greater, even if they do not understand one another.

When cast as an air spell, you can converse in Auran and with any creature that has the air subtype
or a fly speed.

When cast as an earth spell, you can converse in Terran and with any creature that has the earth
subtype or a burrow speed.

When cast as a fire spell, you can converse in Ignan and with any creature that has the fire
subtype.

When cast as a water spell, you can converse in Aquan and with any creature that has the water
subtype or a swim speed.
