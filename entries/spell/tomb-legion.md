+++
id = "ref/spell/tomb-legion"
kind = "spell"
title = "Tomb Legion"
aon = "SpellDisplay.aspx?ItemName=Tomb%20Legion"
source_ids = ["faction-guide", "osirion-land-of-the-pharaohs"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tomb_legion", path = "json/spells10.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/shambler" },
]
access = [
  { who = "ref/rule/f-gravepath", strength = "common" },
  { name = "Osirion", strength = "common" },
]
[[sources]]
publication = "faction-guide"
page = "61"
[[sources]]
publication = "osirion-land-of-the-pharaohs"
page = "27"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["evil"]
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Cleric", level = 8 },
  { class = "Oracle", level = 8 },
  { class = "Sorcerer", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "three or more advanced mummies, no two of which can be more than 30 ft. apart; see text" },
]
duration = "7 days or 7 months (d); see text"
saving_throw = "none"
spell_resistance = "no"
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 8: Arcanist, Cleric, Oracle, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 7 days or 7 months (d); see text
Saving throw: none
Spell resistance: no
Effect: three or more advanced mummies, no two of which can be more than 30 ft. apart; see text
Descriptors: evil
:::

This spell functions like [shambler](ref/spell/shambler), except that it calls into existence 1d4+2
advanced mummies rather than shambling mounds.

Though the spell has fallen out of favor among the [Risen Guard](ref/rule/f-second-life) because the
Ruby Prince frowns on the use of undead, this spell is popular among followers of the
[Whispering Way](ref/rule/f-gravepath).
