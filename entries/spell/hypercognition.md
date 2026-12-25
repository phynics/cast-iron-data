+++
id = "ref/spell/hypercognition"
kind = "spell"
title = "Hypercognition"
aon = "SpellDisplay.aspx?ItemName=Hypercognition"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hypercognition", path = "json/spells5.json" },
]
[[sources]]
publication = "occult-adventures"
page = "172"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Medium", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Rapidly recall everything you know about a subject.", publication = "occult-adventures", page = "145" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Medium, Psychic\
3: Alchemist, Bard, Investigator, Skald\
4: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V
Range: personal
Duration: see text
Saving throw: none
Spell resistance: no
Target: you
:::

You rapidly catalog and collate all available data on a person, place, thing, or event, calling to
mind scraps of memory and assembling clues in a logical and systematic order. Immediately after
casting the spell, you can begin spending the necessary time to perform an Intelligence check, a
Linguistics check to detect a forgery or decipher a hidden message, or a Knowledge check. If the
check requires at least 3 rounds, you can perform it five times as quickly (minimum 1 round). If the
check required fewer than 3 rounds, you can perform it instantly. Either way, you gain an insight
bonus on the check equal to your caster level (maximum bonus +10), but this bonus can't raise your
result above what you could have achieved on a natural 20.
