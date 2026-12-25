+++
id = "ref/spell/passwall"
kind = "spell"
title = "Passwall"
aon = "SpellDisplay.aspx?ItemName=Passwall"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "passwall", path = "json/spells7.json" },
]
[[sources]]
publication = "core-rulebook"
page = "318"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Mesmerist", level = 5 },
  { class = "Psychic", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M (sesame seeds)"
range = "touch"
effects = [
  { label = "Effect", value = "5-ft.-by-8-ft. opening, 10 ft. deep plus 5 ft. deep per three additional levels" },
]
duration = "1 hour/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Creates passage through wood or stone wall.", publication = "advanced-players-guide", page = "195" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Arcanist, Mesmerist, Psychic, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (sesame seeds)
Range: touch
Duration: 1 hour/level (D)
Saving throw: none
Spell resistance: no
Effect: 5-ft.-by-8-ft. opening, 10 ft. deep plus 5 ft. deep per three additional levels
:::

You create a passage through wooden, plaster, or stone walls, but not through metal or other harder
materials. The passage is 10 feet deep plus an additional 5 feet deep per three caster levels above
9th (15 feet at 12th, 20 feet at 15th, and a maximum of 25 feet deep at 18th level). If the wall's
thickness is more than the depth of the passage created, then a single passwall simply makes a niche
or short tunnel. Several passwall spells can then form a continuing passage to breach very thick
walls. When passwall ends, creatures within the passage are ejected out the nearest exit. If someone
dispels the passwall or you dismiss it, creatures in the passage are ejected out the far exit, if
there is one, or out the sole exit if there is only one.
