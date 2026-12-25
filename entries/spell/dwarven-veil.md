+++
id = "ref/spell/dwarven-veil"
kind = "spell"
title = "Dwarven Veil"
aon = "SpellDisplay.aspx?ItemName=Dwarven%20Veil"
source_ids = ["dwarves-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "dwarven_veil", path = "json/spells13.json" },
]
access = [
  { who = "ref/faith/bolka", strength = "typical" },
]
[[sources]]
publication = "dwarves-of-golarion"
page = "22"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Target gets +2 on checks to influence dwarves. The target is still recognizable.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Cleric, Oracle, Paladin, Warpriest
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one creature
:::

> _In order to prepare this spell, the caster must spend an hour performing a ritual in which he
> beseeches [Torag](ref/faith/torag) (or a member of his family) for the aid of
> [Bolka](ref/faith/bolka). For 24 hours after the ritual, the caster may prepare spells of the
> requested deity. The caster may only attune himself to one additional deity at a time._

This spell enhances the target's dwarven or dwarf-like qualities, making it appear more attractive,
personable, and worthy of respect and admiration by dwarves. The target is still recognizable as
itself. The target gains a +2 circumstance bonus to checks to influence dwarves (such as Diplomacy,
Intimidate, and so on).
