+++
id = "ref/spell/litany-of-defense"
kind = "spell"
title = "Litany of Defense"
aon = "SpellDisplay.aspx?ItemName=Litany%20of%20Defense"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "litany_of_defense", path = "json/spells6.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "234"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Paladin", level = 2 },
]
casting_time = "1 swift action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Doubles armor's enhancement bonus.", publication = "ultimate-combat", page = "211" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Antipaladin, Inquisitor, Paladin
Casting time: 1 swift action
Components: V, S, DF
Range: personal
Duration: 1 round
Saving throw: none
Spell resistance: yes
Target: you
:::

Invoking this litany strengthens your defenses. Any enhancement bonus your armor has is doubled and
you are immune to fear.

While subject to this spell, the target cannot be the target of another spell that has the word
"litany" in the title.
