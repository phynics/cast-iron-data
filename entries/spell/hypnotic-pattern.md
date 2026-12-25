+++
id = "ref/spell/hypnotic-pattern"
kind = "spell"
title = "Hypnotic Pattern"
aon = "SpellDisplay.aspx?ItemName=Hypnotic%20Pattern"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hypnotic_pattern", path = "json/spells5.json" },
]
[[sources]]
publication = "core-rulebook"
page = "298"

[fields]
kind = "spell"
school = "illusion"
subschools = ["pattern"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V (bard only), S, M (a stick of incense or a crystal rod); see text"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "colorful lights in a 10-ft.-radius spread" },
]
duration = "concentration + 2 rounds"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Fascinates (2d4 + level) HD of creatures.", publication = "core-rulebook", page = "224" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Arcanist, Bard, Mesmerist, Psychic, Red Mantis Assassin, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V (bard only), S, M (a stick of incense or a crystal rod); see text
Range: medium (100 ft. + 10 ft./level)
Duration: concentration + 2 rounds
Saving throw: Will negates
Spell resistance: yes
Effect: colorful lights in a 10-ft.-radius spread
Subschool: pattern
Descriptors: mind-affecting
:::

A twisting pattern of subtle, shifting colors weaves through the air, fascinating creatures within
it. Roll 2d4 and add your caster level (maximum 10) to determine the total number of HD of creatures
affected. Creatures with the fewest HD are affected first; and, among creatures with equal HD, those
who are closest to the spell's point of origin are affected first. HD that are not sufficient to
affect a creature are wasted. Affected creatures become fascinated by the pattern of colors.
Sightless creatures are not affected.

A wizard or sorcerer need not utter a sound to cast this spell, but a bard must perform as a verbal
component.
