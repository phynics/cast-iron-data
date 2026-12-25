+++
id = "ref/spell/lose-the-trail"
kind = "spell"
title = "Lose the Trail"
aon = "SpellDisplay.aspx?ItemName=Lose%20the%20Trail"
source_ids = ["inner-sea-gods", "faiths-of-corruption"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "lose_the_trail", path = "json/spells6.json" },
]
access = [
  { who = "ref/faith/norgorber", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "236"
[[sources]]
publication = "faiths-of-corruption"
page = "28"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one creature/level" },
]
duration = "1 hour/level (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Tracking the targets gets harder: DC +2 per level. Covers one creature per level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Arcanist, Hunter, Ranger, Red Mantis Assassin, Sorcerer, Wizard\
2: Antipaladin
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level (D)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Targets: one creature/level
Subschool: glamer
:::

The target or targets of this spell can obscure their tracks when fleeing from a pursuer. This
increases the DC of any Survival checks made to track the spell's targets by 2 per level of the
caster.

> _This spell is associated with [Norgorber](ref/faith/norgorber)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
