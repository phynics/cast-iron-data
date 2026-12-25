+++
id = "ref/spell/lighten-object"
kind = "spell"
title = "Lighten Object"
aon = "SpellDisplay.aspx?ItemName=Lighten%20Object"
source_ids = ["inner-sea-gods", "faiths-of-balance"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "lighten_object", path = "json/spells6.json" },
]
access = [
  { who = "ref/faith/gorum", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "236"
[[sources]]
publication = "faiths-of-balance"
page = "28"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Summoner", level = 1 },
  { class = "Unchained Summoner", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, M (goose down)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "1 object of up to 1 cubic ft./level" },
]
duration = "1 minute/level"
saving_throw = "Will negates (object)"
spell_resistance = "yes (object)"
summary = { text = "Halve an object's weight; armor penalty drops 1. Works on 1 cubic foot per level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bard, Cleric, Magus, Oracle, Red Mantis Assassin, Skald, Sorcerer, Summoner, Unchained Summoner, Warpriest, Wizard
Casting time: 1 standard action
Components: V, M (goose down)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: Will negates (object)
Spell resistance: yes (object)
Target: 1 object of up to 1 cubic ft./level
:::

The target's weight decreases by half. If this spell is cast on armor, the armor's armor check
penalty decreases by 1, though its categorization as light, medium, or heavy does not change.

> _This spell is associated with [Gorum](ref/faith/gorum)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
