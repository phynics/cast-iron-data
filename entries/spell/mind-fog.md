+++
id = "ref/spell/mind-fog"
kind = "spell"
title = "Mind Fog"
aon = "SpellDisplay.aspx?ItemName=Mind%20Fog"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mind_fog", path = "json/spells14.json" },
]
[[sources]]
publication = "core-rulebook"
page = "313"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 5 },
  { class = "Mesmerist", level = 5 },
  { class = "Occultist", level = 5 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Spiritualist", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "fog spreads in 20-ft. radius, 20 ft. high" },
]
duration = "30 minutes and 2d6 rounds; see text"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Subjects in fog get -10 to Wis and Will checks.", publication = "core-rulebook", page = "225" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 5: Arcanist, Bard, Mesmerist, Occultist, Psychic, Skald, Sorcerer, Spiritualist, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 30 minutes and 2d6 rounds; see text
Saving throw: Will negates
Spell resistance: yes
Effect: fog spreads in 20-ft. radius, 20 ft. high
Subschool: compulsion
Descriptors: mind-affecting
:::

Mind fog produces a bank of thin mist that weakens the mental resistance of those caught in it.
Creatures in the mind fog take a -10 penalty on Wisdom checks and Will saves. (A creature that
successfully saves against the fog is not affected and need not make further saves even if it
remains in the fog.) Affected creatures take the penalty as long as they remain in the fog and for
2d6 rounds thereafter. The fog is stationary and lasts for 30 minutes (or until dispersed by wind).

A moderate wind (11+ mph) disperses the fog in 4 rounds; a strong wind (21+ mph) disperses the fog
in 1 round.

The fog is thin and does not significantly hamper vision.
