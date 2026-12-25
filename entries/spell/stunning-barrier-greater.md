+++
id = "ref/spell/stunning-barrier-greater"
kind = "spell"
title = "Greater Stunning Barrier"
aon = "SpellDisplay.aspx?ItemName=Stunning%20Barrier%2C%20Greater"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "stunning_barrier_greater", path = "json/spells16.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/stunning-barrier" },
]
[[sources]]
publication = "advanced-class-guide"
page = "195"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Paladin", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level or until discharged"
saving_throw = "none and Will negates (see text)"
spell_resistance = "no and yes (see text)"
summary = { text = "Magical field grants a +2 bonus to AC and on saves, and stuns multiple creatures attacking you.", publication = "advanced-class-guide", page = "164" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Arcanist, Cleric, Inquisitor, Oracle, Paladin, Psychic, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Target: you
Duration: 1 round/level or until discharged
Saving throw: none and Will negates (see text)
Spell resistance: no and yes (see text)
:::

### Greater Stunning Barrier

This spell functions as [stunning barrier](ref/spell/stunning-barrier), except as noted above, and
it provides a +2 bonus to AC and on saving throws. It is not discharged until it has stunned a
number of creatures equal to your caster level.
