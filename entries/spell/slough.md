+++
id = "ref/spell/slough"
kind = "spell"
title = "Slough"
aon = "SpellDisplay.aspx?ItemName=Slough"
source_ids = ["horror-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "slough", path = "json/spells9.json" },
]
[[sources]]
publication = "horror-adventures"
page = "128"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["evil"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Cleric", level = 5 },
  { class = "Occultist", level = 4 },
  { class = "Oracle", level = 5 },
  { class = "Psychic", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Spiritualist", level = 4 },
  { class = "Warpriest", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a pinch of dried skin flakes)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "instantaneous"
saving_throw = "Fortitude negates"
spell_resistance = "yes"
summary = { text = "Slough off a target's skin.", publication = "horror-adventures", page = "100" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Occultist, Spiritualist\
5: Arcanist, Cleric, Oracle, Psychic, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a pinch of dried skin flakes)
Range: medium (100 ft. + 10 ft./level)
Duration: instantaneous
Saving throw: Fortitude negates
Spell resistance: yes
Target: one living creature
Descriptors: evil
:::

The target takes 1d4 points of Constitution damage each round as its skin loosens and splits. Once
it has taken 5 or more points of Constitution damage in this way, its skin falls off to reveal its
musculature. The creature ceases taking Constitution damage, but takes a -4 penalty on saving throws
against disease, pain effects, or poison, and on Charisma-based skill checks with the exception of
Intimidate and Use Magic Device. The creature's skin regrows rapidly-once its Constitution damage is
fully healed, its skin becomes intact once again and the penalties end.
