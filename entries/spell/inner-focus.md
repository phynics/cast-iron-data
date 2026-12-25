+++
id = "ref/spell/inner-focus"
kind = "spell"
title = "Inner Focus"
aon = "SpellDisplay.aspx?ItemName=Inner%20Focus"
source_ids = ["people-of-the-sands"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "inner_focus", path = "json/spells14.json" },
]
access = [
  { name = "Rahadoum", strength = "common" },
]
[[sources]]
publication = "people-of-the-sands"
page = "21"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Adept", level = 2 },
  { class = "Antipaladin", level = 1 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level"
saving_throw = "none (harmless)"
spell_resistance = "no"
summary = { text = "Cast your spells without showing a divine focus.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Antipaladin, Hunter, Paladin, Ranger\
2: Adept, Cleric, Druid, Inquisitor, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 10 minutes/level
Saving throw: none (harmless)
Spell resistance: no
Target: you
Subschool: glamer
:::

For the duration of this spell, you may ignore any divine focus components of your spells, allowing
you to cast such spells without holding or revealing your holy or unholy symbol.
