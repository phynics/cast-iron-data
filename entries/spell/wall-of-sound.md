+++
id = "ref/spell/wall-of-sound"
kind = "spell"
title = "Wall of Sound"
aon = "SpellDisplay.aspx?ItemName=Wall%20of%20Sound"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "wall_of_sound", path = "json/spells11.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "248"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["sonic"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bloodrager", level = 4 },
  { class = "Bard", level = 4 },
  { class = "Magus", level = 4 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Spiritualist", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M (a tuning fork and a quartz crystal)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "translucent wall of sound up to 20 ft. long/level or a ring of sound with a radius of up to 5 ft./two levels; either form 20 ft. high" },
]
duration = "concentration + 1 round/level"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Sonic wall deflects and damages creatures.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 4: Bloodrager, Bard, Magus, Skald\
5: Arcanist, Psychic, Sorcerer, Spiritualist, Wizard
Casting time: 1 standard action
Components: V, S, M (a tuning fork and a quartz crystal)
Range: medium (100 ft. + 10 ft./level)
Duration: concentration + 1 round/level
Saving throw: none
Spell resistance: yes
Effect: translucent wall of sound up to 20 ft. long/level or a ring of sound with a radius of up to 5 ft./two levels; either form 20 ft. high
Descriptors: sonic
:::

A translucent barrier of pure sound springs into existence. This wall is silent except for a faint
hum, but bursts with discordant noise when touched by an object or creature. The wall deflects
arrows, bolts, loose debris, and Small or smaller flying creatures like a wind wall spell, except
these things rebound harmlessly rather than being directed upward. The burst of discordant noise
deals 2d4 points of sonic damage to creatures within 10 feet of the triggering object or creature;
touching or passing through the wall deals 2d6 points of sonic damage + 1 point of sonic damage per
caster level (maximum +20). If you evoke the wall so that it appears where creatures are, each
creature takes damage as if passing through the wall. A silence spell suppresses the wall within its
area, but the wall reappears when the silence ends.
