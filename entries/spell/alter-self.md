+++
id = "ref/spell/alter-self"
kind = "spell"
title = "Alter Self"
aon = "SpellDisplay.aspx?ItemName=Alter%20Self"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "alter_self", path = "json/spells.json" },
]
[[sources]]
publication = "core-rulebook"
page = "240"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Summoner", level = 2 },
  { class = "Unchained Summoner", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a piece of the creature whose form you plan to assume)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Assume form of a Small or Medium humanoid.", publication = "core-rulebook", page = "224" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Arcanist, Bard, Investigator, Magus, Medium, Mesmerist, Psychic, Red Mantis Assassin, Shaman, Skald, Sorcerer, Summoner, Unchained Summoner, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a piece of the creature whose form you plan to assume)
Range: personal
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
Subschool: polymorph
:::

When you cast this spell, you can assume the form of any Small or Medium creature of the humanoid
type. If the form you assume has any of the following abilities, you gain the listed ability:
[darkvision](ref/rule/darkvision) 60 feet, [low-light vision](ref/rule/low-light-vision), scent, and
swim 30 feet.

_Small creature:_ If the form you take is that of a Small humanoid, you gain a +2 size bonus to your
Dexterity.

_Medium creature:_ If the form you take is that of a Medium humanoid, you gain a +2 size bonus to
your Strength.
