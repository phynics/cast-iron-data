+++
id = "ref/spell/litany-of-dependability"
kind = "spell"
title = "Litany of Dependability"
aon = "SpellDisplay.aspx?ItemName=Litany%20of%20Dependability"
source_ids = ["disciples-doctrine"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "litany_of_dependability", path = "json/spells6.json" },
]
access = [
  { name = "Order of the Godclaw", strength = "common" },
]
[[sources]]
publication = "disciples-doctrine"
page = "13"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["lawful"]
levels = [
  { class = "Inquisitor", level = 4 },
  { class = "Paladin", level = 3 },
]
casting_time = "1 immediate action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Foe's next attack, save or check gets the average. Blocks other litany spells on it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 3: Paladin\
4: Inquisitor
Casting time: 1 immediate action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: lawful
:::

By uttering this litany, you cause one creature to take the average result of its next attack roll,
saving throw, skill check, or ability check. While subject to this spell, the target cannot be the
target of another spell that has the word "litany" in the title.
