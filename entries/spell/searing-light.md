+++
id = "ref/spell/searing-light"
kind = "spell"
title = "Searing Light"
aon = "SpellDisplay.aspx?ItemName=Searing%20Light"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "searing_light", path = "json/spells15.json" },
]
[[sources]]
publication = "core-rulebook"
page = "338"

[fields]
kind = "spell"
school = "evocation"
levels = [
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Warpriest", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "ray" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Ray deals 1d8/two levels damage (more against undead).", publication = "core-rulebook", page = "227" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Cleric, Inquisitor, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: instantaneous
Saving throw: none
Spell resistance: yes
Effect: ray
:::

Focusing divine power like a ray of the sun, you project a blast of light from your open palm. You
must succeed on a ranged touch attack to strike your target. A creature struck by this ray of light
takes 1d8 points of damage per two caster levels (maximum 5d8). An undead creature takes 1d6 points
of damage per caster level (maximum 10d6), and an undead creature particularly vulnerable to bright
light takes 1d8 points of damage per caster level (maximum 10d8). A construct or inanimate object
takes only 1d6 points of damage per two caster levels (maximum 5d6).
