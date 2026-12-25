+++
id = "ref/spell/recharge-innate-magic"
kind = "spell"
title = "Recharge Innate Magic"
aon = "SpellDisplay.aspx?ItemName=Recharge%20Innate%20Magic"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "recharge_innate_magic", path = "json/spells8.json" },
]
access = [
  { who = "ref/race/gnome", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "39"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Investigator", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Regain racial spell-like ability uses. One use of each 0- and 1st-level one.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Alchemist, Arcanist, Bard, Cleric, Druid, Hunter, Inquisitor, Investigator, Magus, Mesmerist, Oracle, Psychic, Red Mantis Assassin, Skald, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: you
:::

> _[Gnomes](ref/race/gnome) have access to the following spell._

You channel magic energy into your own aura, recharging your innate magic abilities. You regain one
use of all 0-level and 1st-level [spell-like abilities](ref/umr/spell-like-abilities) you can use as
a result of a racial trait.
