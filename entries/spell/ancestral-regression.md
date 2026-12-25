+++
id = "ref/spell/ancestral-regression"
kind = "spell"
title = "Ancestral Regression"
aon = "SpellDisplay.aspx?ItemName=Ancestral%20Regression"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ancestral_regression", path = "json/spells.json" },
]
access = [
  { who = "ref/race/drow", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "107"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Antipaladin", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "willing drow touched" },
]
duration = "24 hours (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Drow becomes a surface elf with low-light vision. +10 on Disguise to pass as an elf.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Cleric, Investigator, Oracle, Psychic, Warpriest, Witch\
3: Antipaladin, Arcanist, Red Mantis Assassin, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 24 hours (D)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: willing drow touched
Subschool: polymorph
:::

> _[Drow](ref/race/drow) have access to the following spell._

The target drow transforms into a surface elf. The drow loses her [darkvision](ref/rule/darkvision)
and light-blindness racial traits and gains the [low-light vision](ref/rule/low-light-vision) racial
trait in their place. The alignment and personality of the drow are not affected by the
transformation, but the spell conceals her alignment as an undetectable alignment spell. The spell
grants the target a +10 bonus on Disguise checks to pass as an elf, though she appears to be an
elven analog of herself and can be recognized as such by other drow who know her.
