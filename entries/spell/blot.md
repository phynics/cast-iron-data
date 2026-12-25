+++
id = "ref/spell/blot"
kind = "spell"
title = "Blot"
aon = "SpellDisplay.aspx?ItemName=Blot"
source_ids = ["goblins-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blot", path = "json/spells2.json" },
]
access = [
  { who = "ref/race/goblin", strength = "common" },
]
[[sources]]
publication = "goblins-of-golarion"
page = "28"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a bit of cloth made wet with saliva)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Area", value = "10 ft.-radius burst" },
]
duration = "24 hours"
saving_throw = "Will negates (object)"
spell_resistance = "yes (object)"
summary = { text = "Turns writing in a 10-ft. burst into smears. Acts as dispel on magic writing.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Arcanist, Bard, Cleric, Oracle, Red Mantis Assassin, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M (a bit of cloth made wet with saliva)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 24 hours
Saving throw: Will negates (object)
Spell resistance: yes (object)
Area: 10 ft.-radius burst
:::

This spell reduces all types of writing and other recognizable symbols found on any sort of surface
within range into illegible smears. It affects books, carvings on stone, or even tattoos with equal
ease. It does not affect writing that is not actually on a surface, such as an illusion, projection,
reflection, or anything similar. Spellbooks and magical items that contain writing (such as scrolls)
gain a saving throw to resist the effects of this spell. Against magical writing created by spell
effects (such as [glyphs of warding](ref/spell/glyph-of-warding) or
[symbols](ref/spell/symbol-of-death)), blot instead functions as a
[dispel magic](ref/spell/dispel-magic) spell capable of targeting all such spell effects in the
area. This spell has no effect on writing found on artifacts or similarly unique surfaces.
