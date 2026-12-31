+++
id = "ref/spell/denounce"
kind = "spell"
title = "Denounce"
aon = "SpellDisplay.aspx?ItemName=Denounce"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "denounce", path = "json/spells3.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "215"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["language-dependent", "mind-affecting"]
levels = [
  { class = "Bard", level = 4 },
  { class = "Inquisitor", level = 4 },
  { class = "Mesmerist", level = 4 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 4 },
]
casting_time = "1 standard action"
components = "V"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Area", value = "30-ft.-radius burst" },
]
duration = "1 hour/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Worsens attitudes toward target creature.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 4: Bard, Inquisitor, Mesmerist, Skald\
5: Psychic
Casting time: 1 standard action
Components: V
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level
Saving throw: Will negates
Spell resistance: yes
Area: 30-ft.-radius burst
Subschool: compulsion
Descriptors: language-dependent, mind-affecting
:::

You speak out against a single creature within line of sight and turn possible allies against it by
drawing upon the power of your voice and conviction. Creatures in the area who can see the denounced
creature must make a Will saving throw or have their starting
[attitude](ref/rule/change-others-attitudes) toward the denounced creature worsened by two levels.
For example, creatures previously indifferent to the subject turn unfriendly. Diplomacy checks made
to reverse the effects of denounce are made at a -10 penalty.
