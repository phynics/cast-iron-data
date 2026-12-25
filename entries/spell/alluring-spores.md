+++
id = "ref/spell/alluring-spores"
kind = "spell"
title = "Alluring Spores"
aon = "SpellDisplay.aspx?ItemName=Alluring%20Spores"
source_ids = ["legacy-of-the-first-world"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "alluring_spores", path = "json/spells.json" },
]
access = [
  { who = "ref/faith/the-green-mother", strength = "common" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "17"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Witch", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a clump of pollen)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "20-ft.-radius spread" },
]
duration = "1 minute/level"
saving_throw = "Fortitude negates"
spell_resistance = "yes"
summary = { text = "Spores give -1 or -2 on saves vs your enchantments. Affects a 20-ft.-radius spread.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Druid, Hunter, Shaman, Witch
Casting time: 1 standard action
Components: V, S, M/DF (a clump of pollen)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level
Saving throw: Fortitude negates
Spell resistance: yes
Area: 20-ft.-radius spread
Subschool: creation
:::

This spell creates a burst of spores that weaken the mind. Creatures within the area must succeed at
a Fortitude save or take a -1 penalty on saving throws against your enchantment spells or effects
for the duration of this spell. This penalty increases to -2 for any creature that is (or could be)
sexually attracted to you.
