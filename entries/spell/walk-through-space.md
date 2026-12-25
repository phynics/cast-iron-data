+++
id = "ref/spell/walk-through-space"
kind = "spell"
title = "Walk through Space"
aon = "SpellDisplay.aspx?ItemName=Walk%20through%20Space"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "walk_through_space", path = "json/spells11.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "248"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["teleportation"]
levels = [
  { class = "Alchemist", level = 6 },
  { class = "Arcanist", level = 7 },
  { class = "Investigator", level = 6 },
  { class = "Magus", level = 6 },
  { class = "Psychic", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Summoner", level = 6 },
  { class = "Witch", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 standard action"
components = "V, S, M (a wren's egg)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "You can spend a move action to teleport 30 feet or to stand while prone without provoking attacks of opportunity.", publication = "ultimate-combat", page = "211" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 6: Alchemist, Investigator, Magus, Summoner\
7: Arcanist, Psychic, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a wren's egg)
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
Subschool: teleportation
:::

When under the effects of this spell, you can teleport up to 30 feet as a move action. You must end
this movement in an unoccupied space that you can stand on within line of sight. Alternatively, you
can spend a move action to teleport to a standing position from lying prone. Teleporting does not
provoke attacks of opportunity.
