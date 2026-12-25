+++
id = "ref/spell/reverse-gravity"
kind = "spell"
title = "Reverse Gravity"
aon = "SpellDisplay.aspx?ItemName=Reverse%20Gravity"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "reverse_gravity", path = "json/spells8.json" },
]
[[sources]]
publication = "core-rulebook"
page = "335"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Druid", level = 8 },
  { class = "Psychic", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (lodestone and iron fillings)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "up to one 10-ft. cube/level (S)" },
]
duration = "1 round/level (D)"
saving_throw = "none, see text"
spell_resistance = "no"
summary = { text = "Objects and creatures fall upward.", publication = "advanced-players-guide", page = "195" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 7: Arcanist, Psychic, Sorcerer, Wizard\
8: Druid
Casting time: 1 standard action
Components: V, S, M/DF (lodestone and iron fillings)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level (D)
Saving throw: none, see text
Spell resistance: no
Area: up to one 10-ft. cube/level (S)
:::

This spell reverses gravity in an area, causing unattached objects and creatures in the area to fall
upward and reach the top of the area in 1 round. If a solid object (such as a ceiling) is
encountered in this fall, [falling objects](ref/rule/falling-objects) and creatures strike it in the
same manner as they would during a normal downward fall. If an object or creature reaches the top of
the area without striking anything, it remains there, oscillating slightly, until the spell ends. At
the end of the spell duration, affected objects and creatures fall downward.

Provided it has something to hold onto, a creature caught in the area can attempt a Reflex save to
secure itself when the spell strikes. Creatures who can fly or levitate can keep themselves from
falling.
