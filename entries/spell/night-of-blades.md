+++
id = "ref/spell/night-of-blades"
kind = "spell"
title = "Night of Blades"
aon = "SpellDisplay.aspx?ItemName=Night%20of%20Blades"
source_ids = ["inner-sea-gods", "faiths-of-corruption"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "night_of_blades", path = "json/spells7.json" },
]
access = [
  { who = "ref/faith/norgorber", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "237"
[[sources]]
publication = "faiths-of-corruption"
page = "29"

[fields]
kind = "spell"
school = "evocation"
levels = [
  { class = "Antipaladin", level = 4 },
  { class = "Arcanist", level = 3 },
  { class = "Hunter", level = 4 },
  { class = "Inquisitor", level = 3 },
  { class = "Ranger", level = 4 },
  { class = "Sorcerer", level = 3 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "wall of blades up to 10 ft. long/level and 10 ft. tall" },
]
duration = "1 minute/level (D)"
saving_throw = "Reflex half"
spell_resistance = "yes"
summary = { text = "Wall of whirling blades: 1d4/level (max 10d4). The wall does not move.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Arcanist, Inquisitor, Sorcerer, Summoner, Unchained Summoner, Wizard\
4: Antipaladin, Hunter, Ranger
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level (D)
Saving throw: Reflex half
Spell resistance: yes
Effect: wall of blades up to 10 ft. long/level and 10 ft. tall
:::

Useful primarily to those who skulk in the darkness, this spell is a temporary trap for the unwary.
You create an immobile wall of tiny black blades that whirl and tear into creatures like a cyclone.
Anyone who enters this space takes 1d4 points of damage per caster level (maximum 10d4), though a
successful Reflex save halves the damage. The spell cannot be cast so that it appears in a space
already occupied by Small or larger creatures.

> _This spell is associated with [Norgorber](ref/faith/norgorber)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
