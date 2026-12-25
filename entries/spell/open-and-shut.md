+++
id = "ref/spell/open-and-shut"
kind = "spell"
title = "Open and Shut"
aon = "SpellDisplay.aspx?ItemName=Open%20and%20Shut"
source_ids = ["ultimate-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "open_and_shut", path = "json/spells7.json" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "220"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 swift action"
components = "V, S, F (a doornail, doorknob, or hinge)"
range = "touch"
effects = [
  { label = "Target", value = "one door, window, or similar portal no more than 10 feet by 10 feet in area" },
]
duration = "1 round/level (D)"
saving_throw = "Will disbelief"
spell_resistance = "no"
summary = { text = "Obfuscate whether a door is open or closed.", publication = "ultimate-intrigue", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Arcanist, Bard, Inquisitor, Skald, Sorcerer, Witch, Wizard
Casting time: 1 swift action
Components: V, S, F (a doornail, doorknob, or hinge)
Range: touch
Duration: 1 round/level (D)
Saving throw: Will disbelief
Spell resistance: no
Target: one door, window, or similar portal no more than 10 feet by 10 feet in area
Subschool: glamer
:::

You alter the appearance of a door and disguise whether it is open or closed. You can cause the
touched door to appear closed regardless of whether it is open or closed, to appear open regardless
of whether it is open or closed, or to appear to open or close. After you cast the spell, you can
change between these options as a move action. Creatures using a move action to open or shut the
door can attempt a Will save to disbelieve the illusion.

Regardless of how you alter the appearance of the door, creatures that believe the illusion take a
-5 penalty on Perception checks regarding the door itself or creatures on the other side of the
door.

This spell affects windows, gates, and similar openings in the same way it affects doors.
