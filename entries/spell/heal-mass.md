+++
id = "ref/spell/heal-mass"
kind = "spell"
title = "Mass Heal"
aon = "SpellDisplay.aspx?ItemName=Heal%2C%20Mass"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "heal_mass", path = "json/spells5.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/heal" },
]
[[sources]]
publication = "core-rulebook"
page = "294"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
levels = [
  { class = "Cleric", level = 9 },
  { class = "Oracle", level = 9 },
  { class = "Shaman", level = 9 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one or more creatures, no two of which can be more than 30 ft. apart" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "As heal, but affects 1 subject/level.", publication = "core-rulebook", page = "229" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 9: Cleric, Oracle, Shaman
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Targets: one or more creatures, no two of which can be more than 30 ft. apart
Duration: instantaneous
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Subschool: healing
:::

### Mass Heal

This spell functions like [heal](ref/spell/heal), except as noted above. The maximum number of hit
points restored to each creature is 250.
