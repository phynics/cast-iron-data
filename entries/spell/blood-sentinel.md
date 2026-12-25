+++
id = "ref/spell/blood-sentinel"
kind = "spell"
title = "Blood Sentinel"
aon = "SpellDisplay.aspx?ItemName=Blood%20Sentinel"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blood_sentinel", path = "json/spells2.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "176"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a life-sized animal sculpture of a familiar made of clay, cloth, stone, or wood, plus mandrake root worth 25 gp)"
range = "touch"
effects = [
  { label = "Target", value = "one animal sculpture" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no (harmless)"
summary = { text = "Animate an animal sculpture to be your temporary familiar.", publication = "advanced-class-guide", page = "162" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Arcanist, Investigator, Red Mantis Assassin, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a life-sized animal sculpture of a familiar made of clay, cloth, stone, or wood, plus mandrake root worth 25 gp)
Range: touch
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no (harmless)
Target: one animal sculpture
:::

After casting this spell, you pour a few drops of your blood and saliva into the mouth of the animal
sculpture material component, temporarily giving it life. The animal is bonded to you as if it were
a familiar, and it has the abilities of a familiar (use your caster level as your effective wizard
level to determine its abilities), but it does not grant you the [Alertness](ref/feat/alertness)
feat or the special ability of its animal type. If your blood sentinel is slain, you take 2 points
of Intelligence drain and the blood sentinel's body becomes a destroyed statue. This spell has no
effect if you already have a familiar or another blood sentinel.
