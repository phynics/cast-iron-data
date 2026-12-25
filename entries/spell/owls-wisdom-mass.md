+++
id = "ref/spell/owls-wisdom-mass"
kind = "spell"
title = "Mass Owl's Wisdom"
aon = "SpellDisplay.aspx?ItemName=Owl%27s%20Wisdom%2C%20Mass"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "owls_wisdom_mass", path = "json/spells7.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/owls-wisdom" },
]
[[sources]]
publication = "core-rulebook"
page = "318"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Cleric", level = 6 },
  { class = "Druid", level = 6 },
  { class = "Hunter", level = 6 },
  { class = "Oracle", level = 6 },
  { class = "Psychic", level = 6 },
  { class = "Shaman", level = 6 },
  { class = "Sorcerer", level = 6 },
  { class = "Summoner", level = 4 },
  { class = "Unchained Summoner", level = 6 },
  { class = "Warpriest", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (feathers or droppings from an owl)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature/level, no two of which can be more than 30 ft. apart" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes"
summary = { text = "As owl's wisdom, affects 1 subject/level.", publication = "core-rulebook", page = "228" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Summoner\
6: Arcanist, Cleric, Druid, Hunter, Oracle, Psychic, Shaman, Sorcerer, Unchained Summoner, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (feathers or droppings from an owl)
Range: close (25 ft. + 5 ft./2 levels)
Target: one creature/level, no two of which can be more than 30 ft. apart
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: yes
:::

### Mass Owl's Wisdom

This spell functions like [owl's wisdom](ref/spell/owls-wisdom), except that it affects multiple
creatures.
