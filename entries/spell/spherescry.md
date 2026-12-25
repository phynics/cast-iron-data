+++
id = "ref/spell/spherescry"
kind = "spell"
title = "Spherescry"
aon = "SpellDisplay.aspx?ItemName=Spherescry"
source_ids = ["classic-treasures-revisited"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "spherescry", path = "json/spells9.json" },
]
[[sources]]
publication = "classic-treasures-revisited"
page = "45"

[fields]
kind = "spell"
school = "divination"
subschools = ["scrying"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 hour"
components = "V, S, AF (onyx sphere worth at least 50 gp)"
range = "see text"
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "See and hear through spheres that ate your flesh. You perceive 20 ft. around each sphere.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 3: Arcanist, Sorcerer, Wizard
Casting time: 1 hour
Components: V, S, AF (onyx sphere worth at least 50 gp)
Range: see text
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Subschool: scrying
:::

This spell allows remote viewing through spheres that have previously consumed some portion of the
spellcaster's body: a single digit of a finger or toe at a minimum. The caster can view and listen
to events within a 20-foot radius of the associated sphere; this radius follows the sphere if the
sphere moves. Unlike a true scrying spell, no other spells operate through the associated sphere,
but spherescry produces no indication of its activity on the target and cannot be discovered by
normal methods of magical detection.
