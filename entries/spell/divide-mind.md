+++
id = "ref/spell/divide-mind"
kind = "spell"
title = "Divide Mind"
aon = "SpellDisplay.aspx?ItemName=Divide%20Mind"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "divide_mind", path = "json/spells13.json" },
]
[[sources]]
publication = "occult-adventures"
page = "164"

[fields]
kind = "spell"
school = "enchantment"
descriptors = ["mind-affecting"]
levels = [
  { class = "Psychic", level = 9 },
]
casting_time = "1 standard action"
components = "V"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Partition your mind, allowing you to roll twice on Will saves and Int checks, and to take extra mental actions.", publication = "occult-adventures", page = "152" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 9: Psychic
Casting time: 1 standard action
Components: V
Range: personal
Duration: 1 minute
Saving throw: none
Spell resistance: no
Target: you
Descriptors: mind-affecting
:::

You partition your mind to maximize your mental power. Until the spell ends, you roll twice and use
the higher result for all Will saves, Intelligence checks, and Intelligence-based skill checks. In
addition, as a swift action you can have your second mind perform any purely mental action that
normally requires a standard action or a move action. This includes casting psychic spells, using
[spell-like abilities](ref/umr/spell-like-abilities), and concentrating on spells. Spells and
spell-like abilities cast or used by your secondary mind this way can't exceed 5th level.
