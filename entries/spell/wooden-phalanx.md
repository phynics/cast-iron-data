+++
id = "ref/spell/wooden-phalanx"
kind = "spell"
title = "Wooden Phalanx"
aon = "SpellDisplay.aspx?ItemName=Wooden%20Phalanx"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "wooden_phalanx", path = "json/spells16.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "249"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 9 },
  { class = "Cleric", level = 9 },
  { class = "Oracle", level = 9 },
  { class = "Sorcerer", level = 9 },
  { class = "Wizard", level = 9 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "three or more wood golems, no two of which can be more than 30 ft. apart (see text)" },
]
duration = "1 hour/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Creates 1d4+2 temporary wood golems to fight for you.", publication = "ultimate-magic", page = "198" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 9: Arcanist, Cleric, Oracle, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 1 hour/level (D)
Saving throw: none
Spell resistance: no
Effect: three or more wood golems, no two of which can be more than 30 ft. apart (see text)
Subschool: creation
:::

You create 1d4+2 [wood golems](ref/monster/golem-wood-golem) with the
[advanced template](ref/template/advanced). The golems willingly aid you in combat or battle,
perform a specific mission, or serve as bodyguards. You can only have one wooden phalanx spell in
effect at one time. If you cast this spell while another casting is still in effect, the previous
casting is dispelled.
