+++
id = "ref/spell/boneshaker"
kind = "spell"
title = "Boneshaker"
aon = "SpellDisplay.aspx?ItemName=Boneshaker"
source_ids = ["horror-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "boneshaker", path = "json/spells2.json" },
]
[[sources]]
publication = "horror-adventures"
page = "110"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Antipaladin", level = 1 },
  { class = "Arcanist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Spiritualist", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, F (a human-shaped fetish made of bones)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one living creature or undead creature with a skeleton" },
]
duration = "instantaneous"
saving_throw = "Fortitude negates or partial (see text)"
spell_resistance = "yes"
summary = { text = "Momentarily control a living or undead creature's skeleton.", publication = "horror-adventures", page = "99" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 1: Antipaladin\
2: Arcanist, Cleric, Inquisitor, Oracle, Sorcerer, Spiritualist, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, F (a human-shaped fetish made of bones)
Range: medium (100 ft. + 10 ft./level)
Duration: instantaneous
Saving throw: Fortitude negates or partial (see text)
Spell resistance: yes
Target: one living creature or undead creature with a skeleton
:::

By using a bone fetish like a marionette, you take control of a target creature's skeleton. This has
a variety of effects depending on whether the target is living or undead.

A living creature has its skeleton rattle within its flesh, causing it grievous harm. The target
takes 3d6 points of damage, plus 1d6 additional points of damage per 2 caster levels you have. In
addition, you can move the target 5 feet. This movement doesn't provoke attacks of opportunity. A
successful saving throw halves the damage and negates the movement.

An undead creature takes no damage. Instead, you manipulate the undead, forcing it to take an
immediate action to either move up to its speed (provoking attacks of opportunity as normal) or make
a single attack against a creature of your choice in its reach. Either of these is the most basic
version of the action the creature can take (it doesn't activate any special abilities that it could
apply to the movement or attack, such as grab). A successful saving throw negates this effect. A
mindless undead creature doesn't receive a save against this effect.
