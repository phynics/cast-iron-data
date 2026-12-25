+++
id = "ref/spell/blend"
kind = "spell"
title = "Blend"
aon = "SpellDisplay.aspx?ItemName=Blend"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blend", path = "json/spells12.json" },
]
access = [
  { who = "ref/race/elf", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "29"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Alchemist", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Investigator", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+4 Stealth, no cover needed, at half speed or less. Ends if you attack.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Alchemist, Arcanist, Druid, Hunter, Investigator, Magus, Mesmerist, Psychic, Ranger, Red Mantis Assassin, Shaman, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: S
Range: personal
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Target: you
Subschool: glamer
:::

> _Most know of elven magic for its power, but those who delve deeper discover its elegance and ties
> to the natural world. The following spell is just one that the [elves](ref/race/elf) are known
> for._

You draw upon your elven link to the wilderness to change the coloration of yourself and your
equipment to match that of your surroundings. This grants you a +4 circumstance bonus on Stealth
checks and allows you to make Stealth checks without cover or concealment, but only while you move
no more than half your base speed or less. If you move more than half your base speed on your turn,
you gain no benefit from this spell until the start of your next turn. If you make an attack, this
spell ends (as invisibility).
