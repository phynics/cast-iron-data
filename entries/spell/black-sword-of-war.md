+++
id = "ref/spell/black-sword-of-war"
kind = "spell"
title = "Black Sword of War"
aon = "SpellDisplay.aspx?ItemName=Black%20Sword%20of%20War"
source_ids = ["pathfinder-71-rasputin-must-die"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "black_sword_of_war", path = "json/spells12.json" },
]
access = [
  { who = "ref/faith/szuriel", strength = "typical" },
]
[[sources]]
publication = "pathfinder-71-rasputin-must-die"
page = "75"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Antipaladin", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Ranger", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, F"
range = "touch"
effects = [
  { label = "Target", value = "piercing or slashing manufactured weapon touched" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates (harmless) (object)"
spell_resistance = "yes (harmless) (object)"
summary = { text = "Weapon deals bleed equal to 1/2 level (max 5). Piercing or slashing weapons only.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 3: Antipaladin, Arcanist, Cleric, Hunter, Oracle, Ranger, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, F
Range: touch
Duration: 1 minute/level (D)
Saving throw: Will negates (harmless) (object)
Spell resistance: yes (harmless) (object)
Target: piercing or slashing manufactured weapon touched
:::

> _[Szuriel's](ref/faith/szuriel) priests have access to the following spell._

The target weapon turns a glossy black color and deals bleed damage if it deals hit point damage to
a creature. The amount of bleed damage is equal to 1/2 your caster level (maximum bleed 5).
