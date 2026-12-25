+++
id = "ref/spell/path-of-the-winds"
kind = "spell"
title = "Path of the Winds"
aon = "SpellDisplay.aspx?ItemName=Path%20of%20the%20Winds"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "path_of_the_winds", path = "json/spells7.json" },
]
access = [
  { who = "ref/race/sylph", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "160"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["air"]
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Druid", level = 6 },
  { class = "Hunter", level = 6 },
  { class = "Sorcerer", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 standard action"
components = "V, S"
range = "100 ft."
effects = [
  { label = "Effect", value = "40-ft.-high downdraft of wind in a 100-foot line" },
]
duration = "concentration + 1 round"
saving_throw = "Fortitude negates"
spell_resistance = "yes"
summary = { text = "Windstorm clears a 100-ft. path, then walls it. Blows Small or smaller things aside.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 6: Arcanist, Druid, Hunter, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: 100 ft.
Duration: concentration + 1 round
Saving throw: Fortitude negates
Spell resistance: yes
Effect: 40-ft.-high downdraft of wind in a 100-foot line
Descriptors: air
:::

> _[Sylphs](ref/race/sylph) have access to the following spell._

With a sweeping gesture, you call forth mighty winds to clear a path ahead of you. The winds are the
equivalent of a windstorm. During the first round of the spell, the winds sweep the designated area
clear of anything of Small or smaller size, blowing it outward to the sides of the spell's effect
(50% chance of landing on either side). You may move within the effect without penalty, though all
other creatures are subject to the wind's effects. On the second and all later rounds of the spell,
the edges of the effect are treated as a wind wall. If the effect includes a body of water or other
liquid, the winds create a channel up to 40 feet deep into the surface of the liquid. On your turn
as a move action, you can move the effect of this spell, either rotating it at one of its ends up to
45 degrees, or moving it up to 50 feet in line with its current orientation (toward you or away from
you).
