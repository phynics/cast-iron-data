+++
id = "ref/spell/dancing-darkness"
kind = "spell"
title = "Dancing Darkness"
aon = "SpellDisplay.aspx?ItemName=Dancing%20Darkness"
source_ids = ["blood-of-shadows"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "dancing_darkness", path = "json/spells3.json" },
]
[[sources]]
publication = "blood-of-shadows"
page = "28"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["darkness", "shadow"]
levels = [
  { class = "Antipaladin", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Spiritualist", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "Up to four spheres, all within a 10-ft.-radius area" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Create up to 4 darkness globes or one dim shape. Each sphere lowers light one step.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 1: Antipaladin, Arcanist, Bard, Magus, Psychic, Shaman, Skald, Sorcerer, Spiritualist, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Effect: Up to four spheres, all within a 10-ft.-radius area
Descriptors: darkness, shadow
:::

You create either up to four spheres of darkness that each reduce the illumination level by one step
within a 20-foot-radius, or one dimly lit, vaguely humanoid shape. Each sphere of dancing darkness
must stay within a 10-foot-radius area of one another but can otherwise move as you desire (no
concentration required): forward or back, up or down, straight or turning corners, or the like. The
darkness can move up to 100 feet per round. The effect winks out if the distance between you and it
exceeds the spell's range.

Dancing shadows can be made permanent with a [permanency](ref/spell/permanency) spell.
