+++
id = "ref/spell/titanic-anchoring"
kind = "spell"
title = "Titanic Anchoring"
aon = "SpellDisplay.aspx?ItemName=Titanic%20Anchoring"
source_ids = ["pathfinder-91-battle-of-bloodmarch-hills"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "titanic_anchoring", path = "json/spells10.json" },
]
access = [
  { name = "Giants", strength = "common" },
]
[[sources]]
publication = "pathfinder-91-battle-of-bloodmarch-hills"
page = "71"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Antipaladin", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Paladin", level = 3 },
  { class = "Ranger", level = 3 },
  { class = "Warpriest", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a shaving of oak root)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Foes of your size or less can't move or trip you. +10 CMD when larger foes try it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Antipaladin, Bloodrager, Cleric, Hunter, Magus, Oracle, Paladin, Ranger, Warpriest
Casting time: 1 standard action
Components: V, S, M (a shaving of oak root)
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

You become grounded and nearly immovable. You are immune to the pull and push special abilities, and
all bull rush, grapple, overrun, reposition, and trip combat maneuvers made by creatures your size
or smaller always fail. You gain a +10 bonus to your CMD against those combat maneuver checks made
by creatures larger than you.
