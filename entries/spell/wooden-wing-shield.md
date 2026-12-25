+++
id = "ref/spell/wooden-wing-shield"
kind = "spell"
title = "Wooden Wing Shield"
aon = "SpellDisplay.aspx?ItemName=Wooden%20Wing%20Shield"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "wooden_wing_shield", path = "json/spells16.json" },
]
access = [
  { who = "ref/race/gathlain", strength = "typical" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "14"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bloodrager", level = 4 },
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
  { class = "Magus", level = 5 },
  { class = "Shaman", level = 4 },
  { class = "Summoner", level = 4 },
]
casting_time = "1 immediate action"
components = "S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level or until you move"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Your wings form a shield that gives +4 AC. The spell ends if you move.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Bloodrager, Druid, Hunter, Shaman, Summoner\
5: Magus
Casting time: 1 immediate action
Components: S
Range: personal
Duration: 1 round/level or until you move
Saving throw: none
Spell resistance: no
Target: you
:::

> _[Gathlains](ref/race/gathlain) have access to the following spell._

Your wings transmute into a wooden barrier resembling a tower shield to block attacks, granting you
a +4 shield bonus to AC. If you move, the spell ends immediately.
