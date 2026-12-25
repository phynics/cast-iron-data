+++
id = "ref/spell/draconic-malice"
kind = "spell"
title = "Draconic Malice"
aon = "SpellDisplay.aspx?ItemName=Draconic%20Malice"
source_ids = ["legacy-of-dragons"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "draconic_malice", path = "json/spells13.json" },
]
access = [
  { name = "Dragons", strength = "common" },
  { name = "Dragon worshipers", strength = "common" },
]
[[sources]]
publication = "legacy-of-dragons"
page = "29"

[fields]
kind = "spell"
school = "enchantment"
descriptors = ["draconic"]
levels = [
  { class = "Antipaladin", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Shaman", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Effect", value = "10-foot aura centered on you" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "no"
summary = { text = "Aura strips fear immunity against your fear powers. Your demoralize checks too.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 3: Antipaladin, Arcanist, Bloodrager, Bard, Cleric, Inquisitor, Mesmerist, Oracle, Psychic, Shaman, Skald, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: no
Effect: 10-foot aura centered on you
Descriptors: draconic
:::

You surround yourself with a palpable aura of draconic fear and dread. Living creatures within this
aura that are normally immune to fear or mind-affecting abilities lose those immunities against your
spells, [spell-like abilities](ref/umr/spell-like-abilities), and supernatural abilities that create
fear effects, as well as any Intimidate checks you attempt to demoralize foes.

If you have the antipaladin aura of cowardice class feature, this spell instead changes the penalty
imposed by aura of cowardice to -6 for its duration.
