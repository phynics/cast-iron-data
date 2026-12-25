+++
id = "ref/spell/irresistible-dance"
kind = "spell"
title = "Irresistible Dance"
aon = "SpellDisplay.aspx?ItemName=Irresistible%20Dance"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "irresistible_dance", path = "json/spells6.json" },
]
[[sources]]
publication = "core-rulebook"
page = "303"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Bard", level = 6 },
  { class = "Mesmerist", level = 6 },
  { class = "Psychic", level = 8 },
  { class = "Shaman", level = 8 },
  { class = "Skald", level = 6 },
  { class = "Sorcerer", level = 8 },
  { class = "Witch", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 standard action"
components = "V"
range = "touch"
effects = [
  { label = "Target", value = "living creature touched" },
]
duration = "1d4+1 rounds"
saving_throw = "Will partial"
spell_resistance = "yes"
summary = { text = "Forces subject to dance.", publication = "core-rulebook", page = "226" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 6: Bard, Mesmerist, Skald\
8: Arcanist, Psychic, Shaman, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V
Range: touch
Duration: 1d4+1 rounds
Saving throw: Will partial
Spell resistance: yes
Target: living creature touched
Subschool: compulsion
Descriptors: mind-affecting
:::

The subject feels an undeniable urge to dance and begins doing so, complete with foot shuffling and
tapping. The spell effect makes it impossible for the subject to do anything other than caper and
prance in place. The effect imposes a -4 penalty to Armor Class and a -10 penalty on Reflex saves,
and it negates any AC bonus granted by a shield the target holds. The dancing subject provokes
attacks of opportunity each round on its turn. A successful Will save reduces the duration of this
effect to 1 round.
