+++
id = "ref/spell/firestream"
kind = "spell"
title = "Firestream"
aon = "SpellDisplay.aspx?ItemName=Firestream"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "firestream", path = "json/spells4.json" },
]
access = [
  { who = "ref/race/ifrit", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "131"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["fire"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "20 ft."
effects = [
  { label = "Area", value = "20-ft. line" },
]
duration = "concentration, up to 1 round/level; see text"
saving_throw = "Reflex half"
spell_resistance = "yes"
summary = { text = "20-ft. line of fire deals 2d6; re-aim each round. Needs concentration to keep going.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Arcanist, Bloodrager, Magus, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: 20 ft.
Duration: concentration, up to 1 round/level; see text
Saving throw: Reflex half
Spell resistance: yes
Area: 20-ft. line
Descriptors: fire
:::

> _[Ifrits](ref/race/ifrit) have access to the following spell._

A rushing stream of fire sprays from your outstretched hand, dealing 2d6 points of fire damage to
every creature in the area. Each round you continue to concentrate on the spell, you can select a
new area for it to affect.

Firestream sets fire to combustibles and damages objects in the area. It can melt metals with low
melting points, such as lead, gold, copper, silver, and bronze. If the damage caused to an
interposing barrier shatters or breaks through it, the firestream may continue beyond the barrier if
the area permits; otherwise it stops at the barrier just as any other spell effect does.
