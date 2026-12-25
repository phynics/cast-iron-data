+++
id = "ref/spell/sleep"
kind = "spell"
title = "Sleep"
aon = "SpellDisplay.aspx?ItemName=Sleep"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sleep", path = "json/spells9.json" },
]
[[sources]]
publication = "core-rulebook"
page = "344"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Adept", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 round"
components = "V, S, M (fine sand, rose petals, or a live cricket)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "one or more living creatures within a 10-ft.-radius burst" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Puts 4 HD of creatures into magical slumber.", publication = "core-rulebook", page = "224" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Adept, Arcanist, Bard, Mesmerist, Occultist, Psychic, Shaman, Skald, Sorcerer, Witch, Wizard
Casting time: 1 round
Components: V, S, M (fine sand, rose petals, or a live cricket)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Area: one or more living creatures within a 10-ft.-radius burst
Subschool: compulsion
Descriptors: mind-affecting
:::

A sleep spell causes a magical slumber to come upon 4 HD of creatures. Creatures with the fewest HD
are affected first. Among creatures with equal HD, those who are closest to the spell's point of
origin are affected first. HD that are not sufficient to affect a creature are wasted. Sleeping
creatures are helpless. Slapping or wounding awakens an affected creature, but normal noise does
not. Awakening a creature is a standard action (an application of the aid another action). Sleep
does not target unconscious creatures, constructs, or undead creatures.
