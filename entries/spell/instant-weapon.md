+++
id = "ref/spell/instant-weapon"
kind = "spell"
title = "Instant Weapon"
aon = "SpellDisplay.aspx?ItemName=Instant%20Weapon"
source_ids = ["melee-tactics-toolbox"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "instant_weapon", path = "json/spells14.json" },
]
[[sources]]
publication = "melee-tactics-toolbox"
page = "31"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["force"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "0 ft."
effects = [
  { label = "Effect", value = "melee weapon of opaque force" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Create a masterwork melee weapon of pure force. Can strike incorporeal creatures.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Arcanist, Bloodrager, Bard, Cleric, Inquisitor, Magus, Oracle, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: 0 ft.
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Effect: melee weapon of opaque force
Subschool: creation
Descriptors: force
:::

You create a melee weapon sized appropriately for you from opaque force. You are considered
proficient with this weapon, which acts in all ways as a masterwork weapon typical of its type. The
instant weapon has [hardness](ref/rule/breaking-things#sec-smashing-an-object) 20 and the same
number of hit points as a typical weapon of its type. As a force effect, it can strike and damage
incorporeal creatures. If the instant weapon leaves your hand at any time, the spell ends at the
beginning of your next turn.
