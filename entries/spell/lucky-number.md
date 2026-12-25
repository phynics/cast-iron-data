+++
id = "ref/spell/lucky-number"
kind = "spell"
title = "Lucky Number"
aon = "SpellDisplay.aspx?ItemName=Lucky%20Number"
source_ids = ["occult-mysteries"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "lucky_number", path = "json/spells6.json" },
]
[[sources]]
publication = "occult-mysteries"
page = "50"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Summoner", level = 1 },
  { class = "Unchained Summoner", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "one willing creature" },
]
duration = "24 hours or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Once, reroll or +2 when a die shows a lucky number. Choose before the outcome is known.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bard, Cleric, Druid, Hunter, Inquisitor, Oracle, Paladin, Red Mantis Assassin, Skald, Sorcerer, Summoner, Unchained Summoner, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 24 hours or until discharged
Saving throw: none
Spell resistance: no
Target: one willing creature
:::

You are able to tweak tiny variables affecting a creature's immediate future in order to grant the
target a bit of luck at the right time. Roll a d20; once during the duration of lucky number, when
the target creature rolls that result (regardless of what type of dice the target rolls), the
creature has the option to either reroll the result or add a +2 luck bonus to the result. The
creature must decide to use this ability before the success or failure of the original roll is
known. A creature can have only one lucky number at a time. If lucky number is cast on a creature
already affected by that spell, the new number replaces the previous one.
