+++
id = "ref/spell/half-blood-extraction"
kind = "spell"
title = "Half-Blood Extraction"
aon = "SpellDisplay.aspx?ItemName=Half-Blood%20Extraction"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "half_blood_extraction", path = "json/spells5.json" },
]
access = [
  { who = "ref/race/half-orc", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "59"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 5 },
  { class = "Arcanist", level = 5 },
  { class = "Cleric", level = 5 },
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 5 },
  { class = "Investigator", level = 5 },
  { class = "Oracle", level = 5 },
  { class = "Psychic", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 hour"
components = "V, S, M (oils and poisons worth 3,000 gp), DF"
range = "touch"
effects = [
  { label = "Target", value = "willing half-orc touched" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Turn a willing half-orc into a full-blooded orc. Permanently swaps the racial traits.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Alchemist, Arcanist, Cleric, Druid, Hunter, Investigator, Oracle, Psychic, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 hour
Components: V, S, M (oils and poisons worth 3,000 gp), DF
Range: touch
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: willing half-orc touched
:::

> _[Half-orcs](ref/race/half-orc) have access to the following spell._

You transform the target half-orc into a full-blooded orc. The target loses all of its half-orc
racial traits and gains the orc racial traits.
