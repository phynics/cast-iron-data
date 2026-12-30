+++
id = "ref/spell/horrid-wilting"
kind = "spell"
title = "Horrid Wilting"
aon = "SpellDisplay.aspx?ItemName=Horrid%20Wilting"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "horrid_wilting", path = "json/spells5.json" },
]
[[sources]]
publication = "core-rulebook"
page = "298"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Shaman", level = 8 },
  { class = "Sorcerer", level = 8 },
  { class = "Witch", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a bit of sponge)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Targets", value = "living creatures, no two of which can be more than 60 ft. apart" },
]
duration = "instantaneous"
saving_throw = "Fortitude half"
spell_resistance = "yes"
summary = { text = "Dries out living targets up to 60 ft. apart. Plants and water elementals take extra damage.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 8: Arcanist, Shaman, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a bit of sponge)
Range: long (400 ft. + 40 ft./level)
Duration: instantaneous
Saving throw: Fortitude half
Spell resistance: yes
Targets: living creatures, no two of which can be more than 60 ft. apart
:::

This spell evaporates moisture from the body of each subject living creature, causing flesh to
wither and crack and crumble to dust. This deals 1d6 points of damage per caster level (maximum
20d6). This spell is especially devastating to water elementals and plant creatures, which instead
take 1d8 points of damage per caster level (maximum 20d8).
