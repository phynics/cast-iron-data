+++
id = "ref/spell/companion-transportation"
kind = "spell"
title = "Companion Transposition"
aon = "SpellDisplay.aspx?ItemName=Companion%20Transportation"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "companion_transportation", path = "json/spells12.json" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "228"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["teleportation"]
levels = [
  { class = "Antipaladin", level = 4 },
  { class = "Arcanist", level = 5 },
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 4 },
  { class = "Paladin", level = 4 },
  { class = "Ranger", level = 4 },
  { class = "Shaman", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, F (a feather, tuft of fur, or similar memento from your target)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Target", value = "yourself and one animal companion, familiar, or spirit animal within range" },
]
duration = "instantaneous"
saving_throw = "none (harmless)"
spell_resistance = "no"
summary = { text = "Swap places with your animal companion, familiar, or spirit animal via teleportation.", publication = "ultimate-wilderness", page = "222" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Antipaladin, Hunter, Paladin, Ranger\
5: Arcanist, Druid, Shaman, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, F (a feather, tuft of fur, or similar memento from your target)
Range: long (400 ft. + 40 ft./level)
Duration: instantaneous
Saving throw: none (harmless)
Spell resistance: no
Target: yourself and one animal companion, familiar, or spirit animal within range
Subschool: teleportation
:::

You trade places with the other target, teleporting as if you were both affected by dimension door.
Both you and the other target arrive in a square you choose in the other's former space. If the
targets are different sizes, they must appear in locations that cover previously occupied squares.
As with dimension door, after casting this spell, you can't take any other actions until your next
turn, and the other target is staggered until the end of its next turn due to the transposition.
