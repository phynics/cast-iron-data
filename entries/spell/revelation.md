+++
id = "ref/spell/revelation"
kind = "spell"
title = "Revelation"
aon = "SpellDisplay.aspx?ItemName=Revelation"
source_ids = ["seekers-of-secrets"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "revelation", path = "json/spells8.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "seekers-of-secrets"
page = "17"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 round"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level; see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Up to +10 insight on one puzzle, device or trap. It may give a clue instead.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Bard, Skald\
3: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Wizard
Casting time: 1 round
Components: V, S
Range: personal
Duration: 1 round/level; see text
Saving throw: none
Spell resistance: no
Target: you
:::

You gain a brief understanding of the workings of a single puzzle, device, or trap, gaining an
insight bonus equal to your caster level (maximum +10) on checks to disable, manipulate or solve the
object in question. Your insight is ineffable; you are unable to communicate your understanding to
others. At the GM's option, this spell may instead give you a clue or other piece of useful
information. In this case you may communicate the clue to others and retain knowledge of it after
the spell's duration has expired.
