+++
id = "ref/spell/life-current"
kind = "spell"
title = "Life Current"
aon = "SpellDisplay.aspx?ItemName=Life%20Current"
source_ids = ["aquatic-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "life_current", path = "json/spells6.json" },
]
[[sources]]
publication = "aquatic-adventures"
page = "60"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
descriptors = ["water"]
levels = [
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Paladin", level = 3 },
  { class = "Ranger", level = 3 },
  { class = "Shaman", level = 3 },
  { class = "Warpriest", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "current or portion of current" },
]
duration = "1 round"
saving_throw = "Will half"
spell_resistance = "yes"
summary = { text = "Water current heals the living and harms undead. Up to 6d6, by the current's speed.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Cleric, Druid, Hunter, Oracle, Paladin, Ranger, Shaman, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round
Saving throw: Will half
Spell resistance: yes
Area: current or portion of current
Subschool: healing
Descriptors: water
:::

_Aquatic Adventures_ (p. 60) limits the affected current to 20 feet wide and 100 feet long.

You infuse the current with positive energy. At the start of their turn when the current moves them,
living creatures in the current's area heal 1d6 hit points per 10 feet of the current's speed
(maximum 6d6). Undead creatures in the current instead take an equal amount of damage.
