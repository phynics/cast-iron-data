+++
id = "ref/spell/illusory-crowd"
kind = "spell"
title = "Illusory Crowd"
aon = "SpellDisplay.aspx?ItemName=Illusory%20Crowd"
source_ids = ["heroes-of-the-streets"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "illusory_crowd", path = "json/spells14.json" },
]
[[sources]]
publication = "heroes-of-the-streets"
page = "30"

[fields]
kind = "spell"
school = "illusion"
subschools = ["figment"]
levels = [
  { class = "Bard", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M (a shirt button)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "one 10-ft. cube of illusory people" },
]
duration = "1 minute/level (D)"
saving_throw = "Will disbelief (if interacted with)"
spell_resistance = "no"
summary = { text = "Illusory crowd hinders movement and gives cover. Disbelievers pass through freely.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Bard, Shaman, Skald, Witch
Casting time: 1 standard action
Components: V, S, M (a shirt button)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level (D)
Saving throw: Will disbelief (if interacted with)
Spell resistance: no
Effect: one 10-ft. cube of illusory people
Subschool: figment
:::

This spell creates an illusion of a stationary group of people milling about. They can be of any
humanoid race or ethnicity you are familiar with, and they speak a language of your choice that you
know. To anyone not paying close attention, their conversations sound perfectly normal but are in
fact repetitive and essentially meaningless. The crowd appears to be a group of typical citizens,
and cannot duplicate any specific group, guild, or military squad.

The crowd affects movement and provides cover like a real crowd, but anyone who disbelieves the
illusion can move and attack through the crowd without impediment. Each round a creature enters or
makes an attack through a crowd-filled square, it can attempt a save to disbelieve the illusion.
Similarly, any creature that spends a round listening to or talking to the crowd can attempt a save
to disbelieve the illusion. If the group is placed in any terrain other than urban, each creature
attempting a save to disbelieve the spell gains a +5 bonus on the save.
