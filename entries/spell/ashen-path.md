+++
id = "ref/spell/ashen-path"
kind = "spell"
title = "Ashen Path"
aon = "SpellDisplay.aspx?ItemName=Ashen%20Path"
source_ids = ["blood-of-the-ancients"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ashen_path", path = "json/spells.json" },
]
access = [
  { who = "ref/race/elf", strength = "common" },
]
[[sources]]
publication = "blood-of-the-ancients"
page = "15"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "living creature touched" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Breathe fouled air; see through smoke to 60 ft. +4 vs. smoke, dust and spore magic.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Arcanist, Cleric, Druid, Hunter, Oracle, Ranger, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Target: living creature touched
:::

You grant the creature touched the ability to breathe with ease air that is contaminated with ash,
spores, smoke, dust, or the like. The creature suffers no ill effects from natural airborne
irritants or contaminants and gains a +4 bonus on saving throws against magical effects that involve
any of these contaminants. In addition, the creature can see through magical obscuring effects
caused by dense ash, smoke, fog, or similar concealment up to a distance of 60 feet, although this
spell does nothing to enhance sight in dark or shadowy conditions. You can cast this spell on
multiple creatures, but if you do, divide the duration evenly among all the creatures you touch (to
a minimum duration of 10 minutes per target).
