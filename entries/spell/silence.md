+++
id = "ref/spell/silence"
kind = "spell"
title = "Silence"
aon = "SpellDisplay.aspx?ItemName=Silence"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "silence", path = "json/spells9.json" },
]
[[sources]]
publication = "core-rulebook"
page = "343"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 round"
components = "V, S"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Area", value = "20-ft.-radius emanation centered on a creature, object, or point in space" },
]
duration = "1 round/level (D)"
saving_throw = "Will negates; see text or none (object)"
spell_resistance = "yes; see text or no (object)"
summary = { text = "Negates sound in 20-ft. radius.", publication = "advanced-players-guide", page = "191" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Antipaladin, Bard, Cleric, Inquisitor, Mesmerist, Oracle, Psychic, Skald, Warpriest
Casting time: 1 round
Components: V, S
Range: long (400 ft. + 40 ft./level)
Duration: 1 round/level (D)
Saving throw: Will negates; see text or none (object)
Spell resistance: yes; see text or no (object)
Area: 20-ft.-radius emanation centered on a creature, object, or point in space
Subschool: glamer
:::

Upon the casting of this spell, complete silence prevails in the affected area. All sound is
stopped: Conversation is impossible, spells with verbal components cannot be cast, and no noise
whatsoever issues from, enters, or passes through the area. The spell can be cast on a point in
space, but the effect is stationary unless cast on a mobile object. The spell can be centered on a
creature, and the effect then radiates from the creature and moves as it moves. An unwilling
creature can attempt a Will save to negate the spell and can use
[spell resistance](ref/rule/spell-resistance), if any. Items in a creature's possession or magic
items that emit sound receive the benefits of saves and spell resistance, but unattended objects and
points in space do not. Creatures in an area of a silence spell are immune to sonic or
language-based attacks, spells, and effects.
