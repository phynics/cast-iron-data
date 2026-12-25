+++
id = "ref/spell/surefoot-boots"
kind = "spell"
title = "Surefoot Boots"
aon = "SpellDisplay.aspx?ItemName=Surefoot%20Boots"
source_ids = ["adventurers-armory-2"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "surefoot_boots", path = "json/spells10.json" },
]
[[sources]]
publication = "adventurers-armory-2"
page = "21"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Shaman", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, F (footwear)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Balance checks count as if you rolled a 20.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Druid, Hunter, Occultist, Ranger, Shaman
Casting time: 1 standard action
Components: V, S, F (footwear)
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

You touch your boots, shoes, or other footwear and imbue them with the ability to find purchase on
even the most treacherous ground. While the spell is in effect, the footwear's wearer treats any
Acrobatics skill check to balance as though the wearer had rolled a 20.
