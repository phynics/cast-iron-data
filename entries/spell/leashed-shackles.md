+++
id = "ref/spell/leashed-shackles"
kind = "spell"
title = "Leashed Shackles"
aon = "SpellDisplay.aspx?ItemName=Leashed%20Shackles"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "leashed_shackles", path = "json/spells6.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "226"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["force"]
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Inquisitor", level = 4 },
  { class = "Psychic", level = 6 },
  { class = "Sorcerer", level = 6 },
  { class = "Spiritualist", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 minute/level"
saving_throw = "Reflex negates"
spell_resistance = "yes"
summary = { text = "Target is restricted to a specific location.", publication = "ultimate-magic", page = "200" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 4: Inquisitor\
6: Arcanist, Psychic, Sorcerer, Spiritualist, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level
Saving throw: Reflex negates
Spell resistance: yes
Target: one creature
Descriptors: force
:::

You create shackles of force that attach to the target's limbs. You designate an object or location
within 30 feet of the target for the shackles to anchor themselves to; this must be the ground, a
wall, or a sturdy structure for the anchoring to occur. The target is entangled, and cannot move
more than 30 feet from the anchor point of the spell. The shackle itself cannot be attacked (though
it can be dispelled), but if the object or area it is attached to is broken, the target is free to
move away (though it is still entangled).
