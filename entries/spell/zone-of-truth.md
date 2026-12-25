+++
id = "ref/spell/zone-of-truth"
kind = "spell"
title = "Zone of Truth"
aon = "SpellDisplay.aspx?ItemName=Zone%20of%20Truth"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "zone_of_truth", path = "json/spells16.json" },
]
[[sources]]
publication = "core-rulebook"
page = "371"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Medium", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Area", value = "20-ft.-radius emanation" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Subjects within range cannot lie.", publication = "core-rulebook", page = "227" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Cleric, Inquisitor, Medium, Oracle, Paladin, Psychic, Warpriest, Witch
Casting time: 1 standard action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Area: 20-ft.-radius emanation
Subschool: compulsion
Descriptors: mind-affecting
:::

Creatures within the emanation area (or those who enter it) can't speak any deliberate and
intentional lies. Each potentially affected creature is allowed a save to avoid the effects when the
spell is cast or when the creature first enters the emanation area. Affected creatures are aware of
this enchantment. Therefore, they may avoid answering questions to which they would normally respond
with a lie, or they may be evasive as long as they remain within the boundaries of the truth.
Creatures who leave the area are free to speak as they choose.
