+++
id = "ref/spell/savage-maw"
kind = "spell"
title = "Savage Maw"
aon = "SpellDisplay.aspx?ItemName=Savage%20Maw"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "savage_maw", path = "json/spells8.json" },
]
access = [
  { who = "ref/race/half-orc", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "59"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Antipaladin", level = 1 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Ranger", level = 1 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (d), special (see below)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Gain a 1d4 bite that causes bleed on a critical. A final roar can demoralize foes.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Antipaladin, Hunter, Ranger\
2: Cleric, Druid, Inquisitor, Magus, Oracle, Psychic, Warpriest
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level (d), special (see below)
Saving throw: none
Spell resistance: no
Target: you
:::

> _[Half-orcs](ref/race/half-orc) have access to the following spell._

Your teeth extend and sharpen, transforming your mouth into a maw of razor-sharp fangs. You gain a
bite attack that deals 1d4 points of damage plus your Strength modifier. If you confirm a critical
hit with this attack, it also deals 1 point of bleed damage. If you already have a bite attack, your
bite deals 2 points of bleed damage on a critical hit. You are considered proficient with this
attack. If used as part of a full-attack action, the bite is considered a secondary attack, is made
at your full base attack bonus -5, and adds half your Strength modifier to its damage.

You can end this spell before its normal duration by making a bestial roar as a swift action. When
you do, you can make an Intimidate check to demoralize all foes within a 30-foot radius that can
hear the roar.
