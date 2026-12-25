+++
id = "ref/spell/heart-of-the-mammoth"
kind = "spell"
title = "Heart of the Mammoth"
aon = "SpellDisplay.aspx?ItemName=Heart%20of%20the%20Mammoth"
source_ids = ["dragonslayers-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "heart_of_the_mammoth", path = "json/spells5.json" },
]
[[sources]]
publication = "dragonslayers-handbook"
page = "29"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Cleric", level = 8 },
  { class = "Druid", level = 8 },
  { class = "Oracle", level = 8 },
  { class = "Sorcerer", level = 8 },
  { class = "Witch", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 standard action"
components = "V, S, F (a fetish of mammoth hair soaked in dragon's blood)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 round/level"
saving_throw = "Will (harmless)"
spell_resistance = "no"
summary = { text = "+8 Str and Con, +4 Will saves, immune to fear. Doubles threat range on dragons.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 8: Arcanist, Cleric, Druid, Oracle, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, F (a fetish of mammoth hair soaked in dragon's blood)
Range: touch
Duration: 1 round/level
Saving throw: Will (harmless)
Spell resistance: no
Target: creature touched
:::

The target creature becomes stronger, hardier, and imbued with the courage of the greatest megafauna
of the tundra. The spell grants a +8 enhancement bonus to Strength and Constitution, immunity to
fear, a +4 morale bonus to Will saves, and doubles the critical threat range of all its attacks
against creatures of the dragon type (this does not stack with
[Improved Critical](ref/feat/improved-critical), keen edge, or similar effects).
