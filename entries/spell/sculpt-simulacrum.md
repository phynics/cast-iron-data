+++
id = "ref/spell/sculpt-simulacrum"
kind = "spell"
title = "Sculpt Simulacrum"
aon = "SpellDisplay.aspx?ItemName=Sculpt%20Simulacrum"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sculpt_simulacrum", path = "json/spells15.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "236"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "simulacrum touched" },
]
duration = "instantaneous"
saving_throw = "Fortitude negates"
spell_resistance = "yes"
summary = { text = "Alter a simulacrum's appearance.", publication = "ultimate-magic", page = "201" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Arcanist, Psychic, Red Mantis Assassin, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: instantaneous
Saving throw: Fortitude negates
Spell resistance: yes
Target: simulacrum touched
:::

You create cosmetic changes to a simulacrum, similar to disguise self, except the changes are
physical rather than illusory. This does not change any of the simulacrum's abilities.
