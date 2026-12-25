+++
id = "ref/spell/vortex"
kind = "spell"
title = "Vortex"
aon = "SpellDisplay.aspx?ItemName=Vortex"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vortex", path = "json/spells11.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "254"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["water"]
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Druid", level = 7 },
  { class = "Shaman", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a stirring spoon)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Effect", value = "whirlpool 50 ft. deep, 30 ft. wide at top, and 5 ft. wide at base" },
]
duration = "1 round/level (D)"
saving_throw = "Reflex negates, see text"
spell_resistance = "yes"
summary = { text = "Creates a whirlpool in water.", publication = "advanced-players-guide", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 7: Arcanist, Druid, Shaman, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a stirring spoon)
Range: long (400 ft. + 40 ft./level)
Duration: 1 round/level (D)
Saving throw: Reflex negates, see text
Spell resistance: yes
Effect: whirlpool 50 ft. deep, 30 ft. wide at top, and 5 ft. wide at base
Descriptors: water
:::

You create a powerful and immobile whirlpool in any body of liquid large enough to contain the
spell's effect. Any Large or smaller creature that comes in contact with the spell effect must
succeed on a Reflex save or take 3d6 points of bludgeoning damage. A Medium or smaller creature that
fails its first save must succeed on a second one or be pulled into the whirlpool and held suspended
in its powerful currents, taking 1d8 points of damage each round on your turn with no save allowed.
You may direct the whirlpool to eject any carried creatures whenever you wish. A boat that is equal
in length or shorter than the vortex's width that passes through a vortex takes 6d6 points of damage
and is caught up by the current. If the boat's captain makes a DC 25 Profession (sailor) check (or
if the boat is longer than the vortex's width), the boat takes only half damage and is not caught up
by the vortex.
