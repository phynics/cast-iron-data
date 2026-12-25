+++
id = "ref/spell/ears-of-the-city"
kind = "spell"
title = "Ears of the City"
aon = "SpellDisplay.aspx?ItemName=Ears%20of%20the%20City"
source_ids = ["heroes-of-the-streets"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ears_of_the_city", path = "json/spells13.json" },
]
[[sources]]
publication = "heroes-of-the-streets"
page = "30"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a small piece of a brick)"
range = "touch"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Learn local rumors from a flood of past voices. Concentrating blinds and deafens.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Arcanist, Bard, Cleric, Inquisitor, Oracle, Shaman, Skald, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a small piece of a brick)
Range: touch
Duration: 1 round/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one creature
:::

The target of this spell sees and hears a stream of past scenes and pieces of conversations related
to local people and events. The flashes are so brief that it is impossible to identify individual
people or places, but when the target concentrates on a particular topic or individual, she can
piece together a coherent narrative told in a multitude of changing voices in her mind.

Each round for the duration of the spell, the target can attempt a Diplomacy check to gather
information as though she had spent 1d4 hours talking to local people. Since the information
gathering doesn't involve actual interaction with people, only observation, the target can use her
Perception skill instead of her Diplomacy skill. While thus concentrating, the target is effectively
blind and deaf.
