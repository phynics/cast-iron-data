+++
id = "ref/spell/angelic-aspect-lesser"
kind = "spell"
title = "Lesser Angelic Aspect"
aon = "SpellDisplay.aspx?ItemName=Angelic%20Aspect%2C%20Lesser"
source_ids = ["champions-of-purity"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "angelic_aspect_lesser", path = "json/spells.json" },
]
[[sources]]
publication = "champions-of-purity"
page = "28"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["good"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "You get acid/cold resist 5 and ward off evil. Also grants low-light vision.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Arcanist, Cleric, Oracle, Paladin, Red Mantis Assassin, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Target: you
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Descriptors: good
:::

You take on an aspect of an angelic being, including some of its physical characteristics. You gain
[low-light vision](ref/rule/low-light-vision), resistance to acid 5, resistance to cold 5, and the
benefits of [protection from evil](ref/spell/protection-from-evil).
