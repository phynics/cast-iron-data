+++
id = "ref/spell/hungry-earth"
kind = "spell"
title = "Hungry Earth"
aon = "SpellDisplay.aspx?ItemName=Hungry%20Earth"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hungry_earth", path = "json/spells5.json" },
]
access = [
  { who = "ref/monster/ghoul", strength = "common" },
]
[[sources]]
publication = "monster-codex"
page = "81"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "20-foot-radius spread" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Ground grapples and buries all in a 20-ft. radius. Buried creatures can suffocate.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Arcanist, Druid, Hunter, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Area: 20-foot-radius spread
:::

The ground attempts to pull creatures beneath its surface as if hungry for the flesh of mortals.

Immediately, and at the beginning of each of your turns, every creature touching the ground within
the area of the spell is the target of a grapple combat maneuver. Creatures that enter the area of
effect are also automatically attacked. The ground does not provoke attacks of opportunity. The
earth's CMB is equal to 5 + your caster level for the purpose of this combat maneuver check. Attempt
the combat maneuver check only once each round and apply the result to all creatures in the area of
effect.

Each time the ground succeeds at a combat maneuver check to grapple a foe, it drags the creature
farther down, eventually forcing the creature below its surface. With the first successful check,
the target gains the grappled condition. Grappled opponents can't move without first breaking the
grapple (doing so requires a successful DC 20 combat maneuver or Escape Artist check). The ground
receives a +5 bonus on combat maneuver checks to grapple opponents it is already grappling. After
the second successful grapple combat maneuver check, the grappled creature is pulled to the ground
and becomes prone. On the third successful grapple combat maneuver check, the creature is fully
buried and must hold its breath or begin suffocating.

A buried creature can't attempt to escape unless the effect ends or it breaks the grapple. The DC to
escape the grapple increases to 25 for a creature that has been pulled beneath the earth.
