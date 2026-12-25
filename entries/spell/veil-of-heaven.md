+++
id = "ref/spell/veil-of-heaven"
kind = "spell"
title = "Veil of Heaven"
aon = "SpellDisplay.aspx?ItemName=Veil%20of%20Heaven"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "veil_of_heaven", path = "json/spells11.json" },
]
access = [
  { who = "ref/race/aasimar", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "89"

[fields]
kind = "spell"
school = "abjuration"
descriptors = ["good"]
levels = [
  { class = "Paladin", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal or 5 ft.; see text"
effects = [
  { label = "Target", value = "you or all creatures within 5 ft.; see text" },
]
duration = "10 minutes/level (D)"
saving_throw = "Will half"
spell_resistance = "no"
summary = { text = "+2 to AC and saves against evil outsiders. Dismiss it to damage those within 5 feet.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 1: Paladin
Casting time: 1 standard action
Components: V, S, DF
Range: personal or 5 ft.; see text
Duration: 10 minutes/level (D)
Saving throw: Will half
Spell resistance: no
Target: you or all creatures within 5 ft.; see text
Descriptors: good
:::

> _[Aasimars](ref/race/aasimar) have access to the following spell._

You surround yourself with a veil of positive energy, making it harder for evil outsiders to harm
you. For the duration of this spell, you gain a +2 sacred bonus to AC and on saves. Both of these
bonuses apply only against attacks or effects created by outsiders with the evil subtype. You can
dismiss this spell as a swift action to deal 1d8 points of damage + 1 point per paladin level to all
such outsiders within 5 feet. A Will save halves this damage.
