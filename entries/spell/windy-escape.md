+++
id = "ref/spell/windy-escape"
kind = "spell"
title = "Windy Escape"
aon = "SpellDisplay.aspx?ItemName=Windy%20Escape"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "windy_escape", path = "json/spells16.json" },
]
access = [
  { who = "ref/race/sylph", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "160"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["air"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bloodrager", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 immediate action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Turn vaporous: DR 10/magic against one attack. Also immune to its crits and poison.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bloodrager, Bard, Druid, Hunter, Magus, Red Mantis Assassin, Skald, Sorcerer, Wizard
Casting time: 1 immediate action
Components: V, S
Range: personal
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: you
Descriptors: air
:::

> _[Sylphs](ref/race/sylph) have access to the following spell._

You respond to an attack by briefly becoming vaporous and insubstantial, allowing the attack to pass
harmlessly through you. You gain DR 10/magic against this attack and are immune to any poison, sneak
attacks, or critical hit effect from that attack.

You cannot use windy escape against an attack of opportunity you provoked by casting a spell, using
a [spell-like ability](ref/umr/spell-like-abilities), or using any other magical ability that
provokes an attack of opportunity when used.
