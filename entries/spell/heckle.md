+++
id = "ref/spell/heckle"
kind = "spell"
title = "Heckle"
aon = "SpellDisplay.aspx?ItemName=Heckle"
source_ids = ["arcane-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "heckle", path = "json/spells5.json" },
]
[[sources]]
publication = "arcane-anthology"
page = "26"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "mind-affecting"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Magus", level = 3 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a tomato)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "1 creature" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Sour a creature: -2 attacks, saves, mental checks. Attitude worsens by one step.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Arcanist, Bloodrager, Bard, Mesmerist, Psychic, Skald, Sorcerer, Wizard\
3: Magus
Casting time: 1 standard action
Components: V, S, M (a tomato)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Target: 1 creature
Subschool: compulsion
Descriptors: emotion, mind-affecting
:::

You badger and nitpick the subject of your spell until its mood sours. The target's attitude shifts
one category toward hostile regarding you and everyone within 30 feet of the target at the time the
spell is cast. The target also takes a -2 penalty on attack rolls, on saving throws, and on ability
and skill checks that rely on Intelligence, Wisdom, or Charisma.
