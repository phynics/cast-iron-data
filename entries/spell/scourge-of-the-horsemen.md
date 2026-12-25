+++
id = "ref/spell/scourge-of-the-horsemen"
kind = "spell"
title = "Scourge of the Horsemen"
aon = "SpellDisplay.aspx?ItemName=Scourge%20of%20the%20Horsemen"
source_ids = ["book-of-the-damned-volume-3-horsemen-of-the-apocalypse"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "scourge_of_the_horsemen", path = "json/spells8.json" },
]
[[sources]]
publication = "book-of-the-damned-volume-3-horsemen-of-the-apocalypse"
page = "39"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["acid", "evil"]
levels = [
  { class = "Arcanist", level = 9 },
  { class = "Cleric", level = 9 },
  { class = "Oracle", level = 9 },
  { class = "Sorcerer", level = 9 },
  { class = "Wizard", level = 9 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "30-ft. burst" },
]
duration = "instantaneous"
saving_throw = "Fortitude half"
spell_resistance = "yes"
summary = { text = "1d4 negative levels and 1d6/level acid (max 20d6). Fortitude save for half.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 9: Arcanist, Cleric, Oracle, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: instantaneous
Saving throw: Fortitude half
Spell resistance: yes
Area: 30-ft. burst
Descriptors: acid, evil
:::

This spell blasts the area with a horrific combination of soul-rending energy and physical
corrosion. Creatures in the area of effect gain 1d4 negative levels, and take 1d6 points of acid
damage per caster level (maximum 20d6).
