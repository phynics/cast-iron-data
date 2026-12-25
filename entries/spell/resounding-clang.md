+++
id = "ref/spell/resounding-clang"
kind = "spell"
title = "Resounding Clang"
aon = "SpellDisplay.aspx?ItemName=Resounding%20Clang"
source_ids = ["people-of-the-river"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "resounding_clang", path = "json/spells8.json" },
]
access = [
  { name = "River Kingdoms", strength = "typical" },
  { name = "Numeria", strength = "typical" },
]
[[sources]]
publication = "people-of-the-river"
page = "27"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bard", level = 2 },
  { class = "Skald", level = 2 },
]
casting_time = "1 standard action"
components = "S, F (bell, chimes, gong, or cymbals)"
range = "30 ft."
effects = [
  { label = "Area", value = "30-ft.-radius burst, centered on you" },
]
duration = "1 round/level"
saving_throw = "Reflex negates"
spell_resistance = "yes (object)"
summary = { text = "Metal weapons, tools and armor hamper users. -1 penalty, growing with caster level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Bard, Skald
Casting time: 1 standard action
Components: S, F (bell, chimes, gong, or cymbals)
Range: 30 ft.
Duration: 1 round/level
Saving throw: Reflex negates
Spell resistance: yes (object)
Area: 30-ft.-radius burst, centered on you
:::

You create a loud, resonating clangor that causes metallic objects to vibrate wildly. Affected
creatures wielding metal weapons take a -1 penalty on attack rolls, while creatures using metallic
tools take a -1 penalty on associated skill checks. Creatures wearing metal armor increase the armor
check penalty of their armor by 1. These penalties increase by 1 at 8th caster level and every 4
caster levels thereafter (to a maximum of -4 at 16th level).

To be affected by the spell, an item must be composed primarily of metal. Nonmetallic objects with
metal components (such as studded leather armor or padded armor with armor spikes) are not affected.
Creatures made of metal take the penalties described above on attack rolls, damage rolls, skill
checks, and Reflex saves.
