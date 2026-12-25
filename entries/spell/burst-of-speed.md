+++
id = "ref/spell/burst-of-speed"
kind = "spell"
title = "Burst of Speed"
aon = "SpellDisplay.aspx?ItemName=Burst%20of%20Speed"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "burst_of_speed", path = "json/spells2.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "225"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Antipaladin", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Medium", level = 3 },
  { class = "Paladin", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Ranger", level = 3 },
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
summary = { text = "You gain increased speed, and your movement ignores attacks of opportunity and allows you to move through the space of creatures larger than you are.", publication = "ultimate-combat", page = "210" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Antipaladin, Bloodrager, Hunter, Inquisitor, Investigator, Magus, Medium, Paladin, Psychic, Ranger
Casting time: 1 swift action
Components: V
Range: personal
Duration: see text
Saving throw: none
Spell resistance: no
Target: you
:::

Until the end of your turn, you gain a +20 foot bonus to speed (or +10 foot bonus if you are wearing
Medium or Heavy armor), your movement does not provoke attacks of opportunity, and you can move
through the space of creatures that are larger than you are, but you cannot end your movement this
round in a space occupied by a creature.
