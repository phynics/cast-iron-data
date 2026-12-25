+++
id = "ref/spell/harvest-knowledge"
kind = "spell"
title = "Harvest Knowledge"
aon = "SpellDisplay.aspx?ItemName=Harvest%20Knowledge"
source_ids = ["inner-sea-temples"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "harvest_knowledge", path = "json/spells5.json" },
]
access = [
  { who = "ref/faith/calistria", strength = "typical" },
]
[[sources]]
publication = "inner-sea-temples"
page = "62"

[fields]
kind = "spell"
school = "divination"
descriptors = ["mind-affecting"]
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Antipaladin", level = 4 },
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 4 },
  { class = "Inquisitor", level = 4 },
  { class = "Investigator", level = 4 },
  { class = "Mesmerist", level = 4 },
  { class = "Psychic", level = 4 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a piece of lodestone)"
range = "touch (see text)"
effects = [
  { label = "Target", value = "one creature or object; see text" },
]
duration = "concentration, up to 1 minute/level"
saving_throw = "Will negates; see text"
spell_resistance = "no"
summary = { text = "Tap a touched mind for answers or Knowledge. Will saves can resist.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 4: Alchemist, Antipaladin, Arcanist, Bard, Inquisitor, Investigator, Mesmerist, Psychic, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a piece of lodestone)
Range: touch (see text)
Duration: concentration, up to 1 minute/level
Saving throw: Will negates; see text
Spell resistance: no
Target: one creature or object; see text
Descriptors: mind-affecting
:::

You touch a creature and temporarily absorb its knowledge for yourself. If the target fails its
saving throw, you can sort through its lore and memories. You can retrieve one answer to a specific
question per minute, as through sifting through the creature's surface thoughts with detect
thoughts. Alternatively, you can tap into the target's learned experiences and attempt one Knowledge
check in a skill in which the target has at least 1 rank, using the target's total skill modifier.
Each Knowledge check requires 1 minute and allows the target another Will save to resist the effect.
If the target successfully resists, the spell does not end, but you are unable to attempt another
Knowledge check for that skill using this spell. You can also use this spell against targets trapped
in magic items or spells that hold their bodies or souls, such as an iron flask or the spell trap
the soul, by touching the associated receptacle.
