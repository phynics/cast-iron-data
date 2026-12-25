+++
id = "ref/spell/shroud-of-innocuity"
kind = "spell"
title = "Shroud of Innocuity"
aon = "SpellDisplay.aspx?ItemName=Shroud%20of%20Innocuity"
source_ids = ["heroes-of-the-high-court"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shroud_of_innocuity", path = "json/spells9.json" },
]
access = [
  { name = "Taldor", strength = "common" },
]
[[sources]]
publication = "heroes-of-the-high-court"
page = "10"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Medium", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Shaman", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 minute"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one willing creature plus one/2 caster levels, no two of which can be more than 30 ft. apart" },
]
duration = "1 hour/level (D)"
saving_throw = "none (harmless); see text"
spell_resistance = "no"
summary = { text = "Allies look ordinary and get +2 on Diplomacy. Foes can try to disbelieve it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 3: Arcanist, Bard, Medium, Mesmerist, Psychic, Shaman, Skald, Sorcerer, Witch, Wizard
Casting time: 1 minute
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level (D)
Saving throw: none (harmless); see text
Spell resistance: no
Targets: one willing creature plus one/2 caster levels, no two of which can be more than 30 ft. apart
Subschool: glamer
:::

All affected creatures are veiled with a commonplace appearance. This appearance varies based on the
viewer, but is always an ordinary member of that viewer's race, ethnicity, or nationality. This
familiarity grants a +2 bonus on Diplomacy checks attempted by affected targets against those not
affected by the spell.

Creatures with an attitude of unfriendly or hostile toward an affected target can attempt a Will
save to disbelieve the effect the first time they encounter that target.
