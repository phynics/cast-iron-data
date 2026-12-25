+++
id = "ref/spell/hidden-blades"
kind = "spell"
title = "Hidden Blades"
aon = "SpellDisplay.aspx?ItemName=Hidden%20Blades"
source_ids = ["magic-tactics-toolbox"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hidden_blades", path = "json/spells5.json" },
]
[[sources]]
publication = "magic-tactics-toolbox"
page = "25"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Summoner", level = 2 },
  { class = "Unchained Summoner", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a shard of glass)"
range = "touch"
effects = [
  { label = "Target", value = "weapon or ammunition touched; see text" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless) (object)"
spell_resistance = "yes (harmless) (object)"
summary = { text = "Turn a weapon invisible; +20 to conceal it. Also +5 on Bluff to feint with it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Alchemist, Antipaladin, Arcanist, Bard, Inquisitor, Investigator, Magus, Skald, Sorcerer, Summoner, Unchained Summoner, Wizard
Casting time: 1 standard action
Components: V, S, M (a shard of glass)
Range: touch
Duration: 10 minutes/level
Saving throw: Will negates (harmless) (object)
Spell resistance: yes (harmless) (object)
Target: weapon or ammunition touched; see text
Subschool: glamer
:::

You render a target weapon or up to 50 pieces of ammunition invisible, granting the wielder a +20
bonus on Sleight of Hand checks made to conceal the weapon or ammunition and a +5 circumstance bonus
on Bluff checks to feint with the weapon or ammunition.
