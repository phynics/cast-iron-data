+++
id = "ref/spell/grace"
kind = "spell"
title = "Grace"
aon = "SpellDisplay.aspx?ItemName=Grace"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "grace", path = "json/spells5.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "226"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 1 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 swift action"
components = "V"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Movement doesn't provoke attacks of opportunity.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 1: Paladin\
2: Cleric, Oracle, Warpriest
Casting time: 1 swift action
Components: V
Range: personal
Duration: see text
Saving throw: none
Spell resistance: no
Target: you
:::

Until the end of your turn, your movement does not provoke attacks of opportunity.
