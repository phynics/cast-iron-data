+++
id = "ref/spell/inveigle-person"
kind = "spell"
title = "Inveigle Person"
aon = "SpellDisplay.aspx?ItemName=Inveigle%20Person"
source_ids = ["inner-sea-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "inveigle_person", path = "json/spells14.json" },
]
[[sources]]
publication = "inner-sea-intrigue"
page = "60"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["charm"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, M (a drop of alcohol)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one humanoid creature" },
]
duration = "1 hour/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Humanoid treats all living creatures as friendly. A hostile act against it ends this.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 3: Bard, Mesmerist, Psychic, Skald\
4: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, M (a drop of alcohol)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level
Saving throw: Will negates
Spell resistance: yes
Target: one humanoid creature
Subschool: charm
Descriptors: mind-affecting
:::

You cause the target to become extremely amiable. The target treats all other living creatures as if
it were friendly toward them. Any overtly hostile or harmful act toward the target by any living
creature ends the spell.

An inveigled creature attempts to fulfill multiple requests in the same manner as it would favors
for its true friends. If such requests conflict, it usually chooses the more reasonable
option-overriding this preference requires succeeding at an opposed Charisma check, as if under
multiple forms of mental control.
