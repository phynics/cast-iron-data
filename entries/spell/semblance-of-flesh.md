+++
id = "ref/spell/semblance-of-flesh"
kind = "spell"
title = "Semblance of Flesh"
aon = "SpellDisplay.aspx?ItemName=Semblance%20of%20Flesh"
source_ids = ["pathfinder-86-lords-of-rust"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "semblance_of_flesh", path = "json/spells15.json" },
]
access = [
  { who = "ref/faith/brigh", strength = "typical" },
]
[[sources]]
publication = "pathfinder-86-lords-of-rust"
page = "75"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "construct touched" },
]
duration = "10 minutes/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Make a construct look like a living creature. +10 on Disguise when disguising it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 10 minutes/level (D)
Saving throw: none
Spell resistance: no
Target: construct touched
Subschool: glamer
:::

> _Clerics of [Brigh](ref/faith/brigh) have access to the following spell._

You make the target construct appear to be a living creature of flesh and bone, regardless of its
actual materials. You can make it seem 1 foot shorter or taller, and appear thin, fat, or anywhere
in between. Its bodily configuration does not change; for example, a centaur-like construct looks
like a centaur rather than a human. The extent of the apparent change (such as flesh color, hair
color, apparent age, and so on) is up to you.

The spell does not provide the abilities or mannerisms of the chosen form, nor does it alter the
perceived tactile or audible properties of the construct. If you use this spell to create a
disguise, the construct gains a +10 bonus on the Disguise check. A creature that interacts with the
glamer receives a Will save to recognize it as an illusion.
