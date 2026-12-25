+++
id = "ref/spell/dungeonsight"
kind = "spell"
title = "Dungeonsight"
aon = "SpellDisplay.aspx?ItemName=Dungeonsight"
source_ids = ["dragonslayers-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "dungeonsight", path = "json/spells13.json" },
]
[[sources]]
publication = "dragonslayers-handbook"
page = "28"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 4 },
  { class = "Cleric", level = 5 },
  { class = "Inquisitor", level = 4 },
  { class = "Oracle", level = 5 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, F (a small glass orb worth 150 gp)"
range = "personal"
effects = [
  { label = "Area", value = "60-ft.-radius emanation" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "See the layout and secret doors within 60 ft. Does not show creatures or contents.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 4: Bard, Inquisitor, Skald\
5: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, F (a small glass orb worth 150 gp)
Range: personal
Duration: instantaneous
Saving throw: none
Spell resistance: no
Area: 60-ft.-radius emanation
:::

You receive a clear and memorable view of the layout of chambers, barriers, and connecting passages
within the area of effect. This spell does not reveal the contents or inhabitants of any of these
locations, only the basic architecture of the space. For example, a staircase leading up to a pair
of doors would be apparent, but the iron golems guarding the doors would not. This spell does
identify the locations of secret doors and hidden passages but gives no clue as to the means of
opening or accessing them.
