+++
id = "ref/spell/chastise"
kind = "spell"
title = "Chastise"
aon = "SpellDisplay.aspx?ItemName=Chastise"
source_ids = ["faction-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "chastise", path = "json/spells2.json" },
]
access = [
  { who = "ref/rule/aff-vangard", strength = "common" },
  { who = "ref/rule/aff-lawknights", strength = "common" },
]
[[sources]]
publication = "faction-guide"
page = "61"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+5 to persuade by threat of trouble with the law. Bluff, Diplomacy and Intimidate.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bard, Red Mantis Assassin, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

You gain a +5 bonus on Bluff, Diplomacy, and Intimidate checks to convince a listener that they will
get in trouble with their superiors or with the law if they don't do what you ask.

This spell is primarily used by the [Eagle Knights](ref/rule/aff-vangard), though they did not
create it; [Hellknights](ref/rule/aff-lawknights) also use it extensively to gather information and
foster cooperation.
