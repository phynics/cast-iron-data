+++
id = "ref/spell/deadeyes-lore"
kind = "spell"
title = "Deadeye's Lore"
aon = "SpellDisplay.aspx?ItemName=Deadeye%27s%20Lore"
source_ids = ["ultimate-combat", "faiths-of-purity"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "deadeyes_lore", path = "json/spells3.json" },
]
access = [
  { who = "ref/faith/erastil", strength = "common" },
]
[[sources]]
publication = "ultimate-combat"
page = "226"
[[sources]]
publication = "faiths-of-purity"
page = "28"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 round"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 hour/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Gain a +4 bonus on Survival and move full speed while tracking.", publication = "ultimate-combat", page = "212" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Bard, Cleric, Druid, Hunter, Inquisitor, Oracle, Ranger, Skald, Warpriest
Casting time: 1 round
Components: V, S
Range: personal
Duration: 1 hour/level
Saving throw: none
Spell resistance: no
Target: you
:::

While subject to this spell, you take upon yourself the mantle of the hunter, channeling the
insights of the spirits of the wild. You gain a +4 sacred bonus on all Survival checks for the
duration of the spell, and you do not have to move at half your speed while traveling through the
wilderness or while tracking.
