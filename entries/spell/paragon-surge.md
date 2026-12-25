+++
id = "ref/spell/paragon-surge"
kind = "spell"
title = "Paragon Surge"
aon = "SpellDisplay.aspx?ItemName=Paragon%20Surge"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "paragon_surge", path = "json/spells7.json" },
]
access = [
  { who = "ref/race/half-elf", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "48"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Magus", level = 4 },
  { class = "Medium", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Paladin", level = 4 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal (half-elf only)"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Half-elf gains +2 Dex and Int and one feat. You pick the feat when casting.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Arcanist, Bloodrager, Cleric, Investigator, Medium, Oracle, Red Mantis Assassin, Sorcerer, Warpriest, Witch, Wizard\
4: Magus, Paladin
Casting time: 1 standard action
Components: V, S
Range: personal (half-elf only)
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
Subschool: polymorph
:::

> _[Half-elves](ref/race/half-elf) have access to the following spell._

You surge with ancestral power, temporarily embodying all the strengths of both elvenkind and
humankind simultaneously, and transforming into a paragon of both races, something greater than elf
or human alone. Unlike with most polymorph effects, your basic form does not change, so you keep all
extraordinary and supernatural abilities of your half-elven form as well as all of your gear.

For the duration of the spell, you receive a +2 enhancement bonus to Dexterity and Intelligence and
are treated as if you possessed any one feat for which you meet the prerequisites, chosen when you
cast this spell. The first time each day that you cast this spell, you must select a feat and make
all the associated choices that come with it. Once that choice is made, it is set for the day and
additional castings must make the exact same decisions.
