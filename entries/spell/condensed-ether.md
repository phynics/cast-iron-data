+++
id = "ref/spell/condensed-ether"
kind = "spell"
title = "Condensed Ether"
aon = "SpellDisplay.aspx?ItemName=Condensed%20Ether"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "condensed_ether", path = "json/spells12.json" },
]
[[sources]]
publication = "occult-adventures"
page = "162"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Psychic", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Spiritualist", level = 3 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M (crushed amber)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "20-ft.-radius spread" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Creates a planar conjunction that slows movement, penalizes AC and Reflex saves, and imposes a miss chance on ranged attacks.", publication = "occult-adventures", page = "151" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Spiritualist\
4: Psychic\
5: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (crushed amber)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: 20-ft.-radius spread
:::

You condense the substance of the Ethereal Plane as it interpenetrates the Material Plane. This
thickened planar conjunction slows movement through the area to a crawl. Creatures moving through
condensed ether (even incorporeal creatures), move at only half their normal speed and can't take
5-foot steps. This slowing of movement doesn't stack with solid fog or similar effects. Creatures
within condensed ether take a -2 penalty to Armor Class and on Reflex saves, and condensed ether
prevents effective ranged weapon attacks. Even magic rays and similar ranged attacks suffer a 20%
miss chance on attacks into or passing through condensed ether. This miss chance is not based on
[concealment](ref/rule/concealment), and [Blind-Fight](ref/feat/blind-fight), true seeing, and
similar effects do not reduce it.
