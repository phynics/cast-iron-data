+++
id = "ref/spell/limited-wish"
kind = "spell"
title = "Limited Wish"
aon = "SpellDisplay.aspx?ItemName=Limited%20Wish"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "limited_wish", path = "json/spells6.json" },
]
[[sources]]
publication = "core-rulebook"
page = "305"

[fields]
kind = "spell"
school = "universal"
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Psychic", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 standard action"
components = "V, S, M (diamond worth 1,500 gp)"
range = "see text"
effects = [
  { label = "Target, Effect, or Area", value = "see text" },
]
duration = "see text"
saving_throw = "none, see text"
spell_resistance = "yes"
summary = { text = "Alters reality (within limits).", publication = "core-rulebook", page = "238" }
+++

::: statblock
title = "Spell statistics"
School: universal
Level: 7: Arcanist, Psychic, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (diamond worth 1,500 gp)
Range: see text
Duration: see text
Saving throw: none, see text
Spell resistance: yes
Target, Effect, or Area: see text
:::

A limited wish lets you create nearly any type of effect. For example, a limited wish can do any of
the following things.

- Duplicate any sorcerer/wizard spell of 6th level or lower, provided the spell does not belong to
  one of your opposition schools.
- Duplicate any non-sorcerer/wizard spell of 5th level or lower, provided the spell does not belong
  to one of your opposition schools.
- Duplicate any sorcerer/wizard spell of 5th level or lower, even if it belongs to one of your
  opposition schools.
- Duplicate any non-sorcerer/wizard spell of 4th level or lower, even if it belongs to one of your
  opposition schools.
- Undo the harmful effects of many spells, such as [geas/quest](ref/spell/geas-quest) or
  [insanity](ref/spell/insanity).
- Produce any other effect whose power level is in line with the above effects, such as a single
  creature automatically hitting on its next attack or taking a -7 penalty on its next saving throw.

A duplicated spell allows saving throws and [spell resistance](ref/rule/spell-resistance) as normal,
but the save DC is for a 7th-level spell. When a limited wish spell duplicates a spell with a
material component that costs more than 1,000 gp, you must provide that component (in addition to
the 1,500 gp diamond component for this spell).
