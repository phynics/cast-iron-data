+++
id = "ref/spell/sculpted-cape"
kind = "spell"
title = "Sculpted Cape"
aon = "SpellDisplay.aspx?ItemName=Sculpted%20Cape"
source_ids = ["adventurers-armory-2"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sculpted_cape", path = "json/spells15.json" },
]
[[sources]]
publication = "adventurers-armory-2"
page = "21"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, F (cape or loose outer garment)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Your cape holds its shape; unworn, it gives cover. Holds 1 lb. per caster level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bard, Hunter, Occultist, Ranger, Shaman, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, F (cape or loose outer garment)
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

Your cape, cloak, or shawl stiffens and maintains its shape even if removed. A sculpted cape has
[hardness](ref/rule/breaking-things#sec-smashing-an-object) 2 and a number of hit points equal to
your caster level, and it can support 1 pound of weight per caster level. An unworn sculpted cape
can provide cover.
