+++
id = "ref/spell/web-bolt"
kind = "spell"
title = "Web Bolt"
aon = "SpellDisplay.aspx?ItemName=Web%20Bolt"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "web_bolt", path = "json/spells11.json" },
]
access = [
  { who = "ref/race/drow", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "107"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bloodrager", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "fist-sized blob of webbing" },
]
duration = "1 minute/level"
saving_throw = "Reflex negates, see text"
spell_resistance = "no"
summary = { text = "A web ball traps one creature near a solid surface. Breaking free dissolves the web.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Arcanist, Bloodrager, Magus, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: Reflex negates, see text
Spell resistance: no
Effect: fist-sized blob of webbing
Subschool: creation
:::

> _[Drow](ref/race/drow) have access to the following spell._

You launch a ball of webbing at a target, which must make a save or be affected as if by a web spell
occupying only the creature's space. If the creature saves or breaks free of the webbing, the
remaining webs dissolve and the square is not considered difficult terrain. The spell has no effect
if the target is not on or adjacent to a solid surface that can support the webbing.
