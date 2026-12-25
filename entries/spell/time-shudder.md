+++
id = "ref/spell/time-shudder"
kind = "spell"
title = "Time Shudder"
aon = "SpellDisplay.aspx?ItemName=Time%20Shudder"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "time_shudder", path = "json/spells10.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "196"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Summoner", level = 2 },
  { class = "Unchained Summoner", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a tiny hourglass)"
range = "30 ft."
effects = [
  { label = "Area", value = "30-ft.-radius emanation centered on you" },
]
duration = "1 round"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Nearby creatures are affected by haste or slow each round.", publication = "advanced-class-guide", page = "166" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Arcanist, Magus, Psychic, Red Mantis Assassin, Sorcerer, Summoner, Unchained Summoner, Wizard
Casting time: 1 standard action
Components: V, S, M (a tiny hourglass)
Range: 30 ft.
Duration: 1 round
Saving throw: none
Spell resistance: yes
Area: 30-ft.-radius emanation centered on you
:::

You cause a ripple in time that affects all creatures in the area. At the start of each creature's
turn, there is a 50% chance the creature is hasted (as haste); otherwise it is slowed (as slow).
