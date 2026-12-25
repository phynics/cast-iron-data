+++
id = "ref/spell/rigor-mortis"
kind = "spell"
title = "Rigor Mortis"
aon = "SpellDisplay.aspx?ItemName=Rigor%20Mortis"
source_ids = ["horror-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rigor_mortis", path = "json/spells8.json" },
]
[[sources]]
publication = "horror-adventures"
page = "126"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["pain"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Magus", level = 4 },
  { class = "Occultist", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Psychic", level = 4 },
  { class = "Shaman", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Spiritualist", level = 3 },
  { class = "Warpriest", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a knucklebone)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "instantaneous; see text"
saving_throw = "Fortitude partial (see text)"
spell_resistance = "yes"
summary = { text = "Painfully swell a target's joints.", publication = "horror-adventures", page = "100" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Spiritualist\
4: Arcanist, Cleric, Magus, Occultist, Oracle, Psychic, Shaman, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a knucklebone)
Range: medium (100 ft. + 10 ft./level)
Duration: instantaneous; see text
Saving throw: Fortitude partial (see text)
Spell resistance: yes
Target: one living creature
Descriptors: pain
:::

The joints of a creature affected by this spell stiffen and swell, making movement painful and slow.
The target takes 1d6 points of nonlethal damage per caster level. Additionally, the target takes a
-4 penalty to Dexterity and its movement speed decreases by 10 feet; these additional effects last
for 1 minute per caster level, though another creature can spend 1 minute and attempt a DC 25 Heal
check to end them early. A successful save halves the nonlethal damage and negates the penalty to
Dexterity and movement.
