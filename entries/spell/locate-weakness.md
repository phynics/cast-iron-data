+++
id = "ref/spell/locate-weakness"
kind = "spell"
title = "Locate Weakness"
aon = "SpellDisplay.aspx?ItemName=Locate%20Weakness"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "locate_weakness", path = "json/spells6.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "236"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Hunter", level = 2 },
  { class = "Inquisitor", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Occultist", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Ranger", level = 2 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a pickled predator's eye)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "You roll damage twice when you roll damage for a critical hit and take the best damage.", publication = "ultimate-combat", page = "215" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Hunter, Ranger\
3: Arcanist, Bloodrager, Inquisitor, Magus, Occultist, Psychic, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a pickled predator's eye)
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

You can sense your foes' weak points, granting you greater damage with critical hits. Whenever you
score a critical hit, roll the attack's damage dice (but not extra or precision damage dice) twice
and take the highest result.
