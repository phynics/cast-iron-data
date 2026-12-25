+++
id = "ref/spell/rubberskin"
kind = "spell"
title = "Rubberskin"
aon = "SpellDisplay.aspx?ItemName=Rubberskin"
source_ids = ["melee-tactics-toolbox"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rubberskin", path = "json/spells8.json" },
]
[[sources]]
publication = "melee-tactics-toolbox"
page = "31"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Arcanist", level = 5 },
  { class = "Investigator", level = 4 },
  { class = "Magus", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M (a piece of rubber or drop of tar)"
range = "personal"
effects = [
  { label = "Effect", value = "see text" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Bludgeoning and falls deal you nonlethal damage. Useless if immune to nonlethal.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Alchemist, Investigator, Magus\
5: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a piece of rubber or drop of tar)
Range: personal
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Effect: see text
:::

Your skin becomes more elastic, distributing crushing damage efficiently. For the duration of the
spell, all bludgeoning and falling damage you take is converted into nonlethal damage. This spell
has no effect if you're immune to nonlethal damage.
