+++
id = "ref/spell/air-breathing"
kind = "spell"
title = "Air Breathing"
aon = "SpellDisplay.aspx?ItemName=Air%20Breathing"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "air_breathing", path = "json/spells.json" },
]
access = [
  { who = "ref/race/sahuagin", strength = "common" },
]
[[sources]]
publication = "monster-codex"
page = "189"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Shaman", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (flower or piece of grass)"
range = "touch"
effects = [
  { label = "Target", value = "living aquatic creatures touched" },
]
duration = "2 hours/level; see text"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Touched aquatic creatures can also breathe air. Those touched split the duration.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Arcanist, Bloodrager, Cleric, Druid, Hunter, Investigator, Magus, Oracle, Psychic, Shaman, Sorcerer, Summoner, Unchained Summoner, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (flower or piece of grass)
Range: touch
Duration: 2 hours/level; see text
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: living aquatic creatures touched
:::

The transmuted creatures can breathe air freely. Divide the duration evenly among all the creatures
you touch. The spell doesn't make creatures unable to breathe water.
