+++
id = "ref/spell/litany-of-sloth"
kind = "spell"
title = "Litany of Sloth"
aon = "SpellDisplay.aspx?ItemName=Litany%20of%20Sloth"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "litany_of_sloth", path = "json/spells6.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "235"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["language-dependent", "mind-affecting"]
levels = [
  { class = "Antipaladin", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Paladin", level = 1 },
]
casting_time = "1 swift action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Single target cannot make attacks of opportunity for 1 round.", publication = "ultimate-combat", page = "211" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Antipaladin, Inquisitor, Paladin
Casting time: 1 swift action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: language-dependent, mind-affecting
:::

With a litany against the wages of sloth, you slow the target's defenses. The target cannot make
attacks of opportunity or cast spells defensively.

While subject to this spell, the target cannot be the target of another spell that has the word
"litany" in the title.
