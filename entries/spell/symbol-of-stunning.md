+++
id = "ref/spell/symbol-of-stunning"
kind = "spell"
title = "Symbol of Stunning"
aon = "SpellDisplay.aspx?ItemName=Symbol%20of%20Stunning"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "symbol_of_stunning", path = "json/spells10.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/symbol-of-death" },
]
[[sources]]
publication = "core-rulebook"
page = "356"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Cleric", level = 7 },
  { class = "Occultist", level = 5 },
  { class = "Oracle", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Witch", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "10 minutes"
components = "V, S, M (mercury and phosphorus, plus powdered diamond and opal worth a total of 5,000 gp)"
range = "0 ft.; see text"
effects = [
  { label = "Effect", value = "one symbol" },
]
duration = "see text"
saving_throw = "Will negates"
spell_resistance = "yes"
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 5: Occultist\
7: Arcanist, Cleric, Oracle, Sorcerer, Witch, Wizard
Casting time: 10 minutes
Components: V, S, M (mercury and phosphorus, plus powdered diamond and opal worth a total of 5,000 gp)
Range: 0 ft.; see text
Duration: see text
Saving throw: Will negates
Spell resistance: yes
Effect: one symbol
Subschool: compulsion
Descriptors: mind-affecting
:::

This spell functions like [symbol of death](ref/spell/symbol-of-death), except that all creatures
within 60 feet of a symbol of stunning instead become stunned for 1d6 rounds.

_Note:_ Magic traps such as symbol of stunning are hard to detect and disable. While any character
can use Perception to find a symbol, only a character with the trapfinding class feature can use
Disable Device to disarm it. The DC in each case is 25 + spell level, or 32 for symbol of stunning.
