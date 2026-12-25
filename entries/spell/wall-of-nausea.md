+++
id = "ref/spell/wall-of-nausea"
kind = "spell"
title = "Wall of Nausea"
aon = "SpellDisplay.aspx?ItemName=Wall%20of%20Nausea"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "wall_of_nausea", path = "json/spells11.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "199"

[fields]
kind = "spell"
school = "illusion"
subschools = ["pattern"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "transparent wall whose area is up to one 10-ft. square/level" },
]
duration = "1 round/level"
saving_throw = "see text"
spell_resistance = "no"
summary = { text = "Creatures that pass through the wall are nauseated and might fall prone.", publication = "advanced-class-guide", page = "163" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 3: Arcanist, Bard, Psychic, Red Mantis Assassin, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: see text
Spell resistance: no
Effect: transparent wall whose area is up to one 10-ft. square/level
Subschool: pattern
Descriptors: mind-affecting
:::

You create a transparent, shimmering wall through which creatures and objects appear to be wildly
distorted to viewers. Any creature that passes through the wall is immediately assailed by
overwhelming vertigo, becoming nauseated for 1 round unless it succeeds at a Fortitude save; if
nauseated, the creature must also succeed at a DC 12 Acrobatics check or fall prone. Creatures gain
partial concealment (20% miss chance) against creatures on the other side of the wall.

The wall must be vertical and rectangular. It need not touch the ground. The wall must be continuous
and unbroken when formed. If its surface is broken by any object or creature when it is cast, the
spell fails.
