+++
id = "ref/spell/aldori-alacrity"
kind = "spell"
title = "Aldori Alacrity"
aon = "SpellDisplay.aspx?ItemName=Aldori%20Alacrity"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "aldori_alacrity", path = "json/spells.json" },
]
access = [
  { who = "ref/rule/aff-swordmasters", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "27"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Skald", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (ginger root shavings)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+10 ft. speed, +1 dodge AC; 5-ft. step in rough ground. Doesn't stack with haste.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Bard, Investigator, Magus, Skald
Casting time: 1 standard action
Components: V, S, M (ginger root shavings)
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

This spell's energy quickens your steps, allowing fancy footwork. You gain a +10-foot enhancement
bonus to your speed and a +1 dodge bonus to your AC. These bonuses do not stack with those granted
by haste or similar effects. While under the effects of Aldori alacrity, you can take 5-foot steps
in difficult terrain.
