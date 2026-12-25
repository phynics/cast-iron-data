+++
id = "ref/spell/mad-hallucination"
kind = "spell"
title = "Mad Hallucination"
aon = "SpellDisplay.aspx?ItemName=Mad%20Hallucination"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mad_hallucination", path = "json/spells6.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "227"

[fields]
kind = "spell"
school = "illusion"
subschools = ["phantasm"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one humanoid creature" },
]
duration = "5 minute/level (maximum 1 hour)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target takes penalties to mental actions.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Arcanist, Bard, Mesmerist, Psychic, Red Mantis Assassin, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 5 minute/level (maximum 1 hour)
Saving throw: Will negates
Spell resistance: yes
Target: one humanoid creature
Subschool: phantasm
:::

This spell induces a hallucinogenic reality in the mind of your target. Surfaces seem to swim, and
movement constantly distracts the eye. The target takes a -2 penalty on Will saving throws, caster
level checks, Intelligence-based skill checks, and Wisdom-based skill checks.
