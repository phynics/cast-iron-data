+++
id = "ref/spell/hardening"
kind = "spell"
title = "Hardening"
aon = "SpellDisplay.aspx?ItemName=Hardening"
source_ids = ["pathfinder-campaign-setting"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hardening", path = "json/spells5.json" },
]
[[sources]]
publication = "pathfinder-campaign-setting"
page = "207"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Sorcerer", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "one item of a volume no greater than 10 cu. ft./level" },
]
duration = "permanent"
saving_throw = "none"
spell_resistance = "yes (object)"
summary = { text = "Raise an item's hardness by 1 per 2 caster levels. Metal or mineral: 1 cu. ft./level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 6: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: permanent
Saving throw: none
Spell resistance: yes (object)
Target: one item of a volume no greater than 10 cu. ft./level
:::

This spell increases the [hardness](ref/rule/breaking-things#sec-smashing-an-object) of materials by
1 point per 2 caster levels. The hardening spell does not in any way affect resistance to other
forms of transformation.

This spell affects up to 10 cubic feet per level. If cast upon a metal or mineral, the spell affects
1 cubic foot per level.
