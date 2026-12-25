+++
id = "ref/spell/false-age"
kind = "spell"
title = "False Age"
aon = "SpellDisplay.aspx?ItemName=False%20Age"
source_ids = ["heroes-from-the-fringe"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "false_age", path = "json/spells4.json" },
]
access = [
  { who = "ref/race/half-elf", strength = "typical" },
]
[[sources]]
publication = "heroes-from-the-fringe"
page = "23"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (fine talcum powder)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Shift your age by one category, scores and all. Older or younger; looks change too.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Arcanist, Bard, Investigator, Psychic, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (fine talcum powder)
Range: personal
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Target: you
:::

Half-elves are accustomed to aging at a different rate from those close to them and can temporarily
present themselves at a different age. Select an age category within one step of your actual age
category, either older or younger. Your appearance changes to match your age for the chosen
category. Your ability scores increase or decrease as appropriate for your chosen age category.
