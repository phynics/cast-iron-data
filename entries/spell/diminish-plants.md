+++
id = "ref/spell/diminish-plants"
kind = "spell"
title = "Diminish Plants"
aon = "SpellDisplay.aspx?ItemName=Diminish%20Plants"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "diminish_plants", path = "json/spells3.json" },
]
[[sources]]
publication = "core-rulebook"
page = "270"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Ranger", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "see text"
effects = [
  { label = "Target or Area", value = "see text" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Reduces size or blights growth of normal plants.", publication = "core-rulebook", page = "232" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Druid, Hunter, Ranger
Casting time: 1 standard action
Components: V, S, DF
Range: see text
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target or Area: see text
:::

This spell has two versions.

_Prune Growth:_ This version of the spell causes normal vegetation within long range (400 feet + 40
feet per level) to shrink to about one-third normal size, becoming untangled and less bushy. The
affected vegetation appears to have been carefully pruned and trimmed. This version of diminish
plants automatically dispels any spells or effects that enhance plants, such as
[entangle](ref/spell/entangle), [plant growth](ref/spell/plant-growth), and
[wall of thorns](ref/spell/wall-of-thorns).

At your option, the area can be a 100-foot-radius circle, a 150-foot-radius semi-circle, or a
200-foot-radius quarter-circle. You may also designate portions of the area that are not affected.

_Stunt Growth:_ This version of the spell targets all normal plants within a range of 1/2 mile,
reducing their potential productivity over the course of the following year to half normal.

This spell has no effect on plant creatures.
