+++
id = "ref/spell/compassionate-ally"
kind = "spell"
title = "Compassionate Ally"
aon = "SpellDisplay.aspx?ItemName=Compassionate%20Ally"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "compassionate_ally", path = "json/spells12.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "211"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "mind-affecting"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target compelled to help injured ally.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Arcanist, Bard, Cleric, Medium, Mesmerist, Oracle, Psychic, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: emotion, mind-affecting
:::

At the sight of an injured ally, the target immediately disengages from its current course of action
and rushes to provide aid. If the target possesses curative spells or magic items, it utilizes them
to help the injured ally. If not, the target provides aid by performing a Heal check. The target
remains with the injured ally to assure her safety and refuses to leave the ally's side until her
wounds are fully treated or the spell ends, but can otherwise defend itself and make attacks.
