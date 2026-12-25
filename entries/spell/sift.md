+++
id = "ref/spell/sift"
kind = "spell"
title = "Sift"
aon = "SpellDisplay.aspx?ItemName=Sift"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sift", path = "json/spells9.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "244"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Bard", level = 0 },
  { class = "Inquisitor", level = 0 },
  { class = "Medium", level = 0 },
  { class = "Occultist", level = 0 },
  { class = "Psychic", level = 0 },
  { class = "Skald", level = 0 },
]
casting_time = "1 standard action"
components = "V, S"
range = "30 ft."
effects = [
  { label = "Area", value = "one 10-ft. cube" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "See area as though examining it.", publication = "advanced-players-guide", page = "191" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 0: Bard, Inquisitor, Medium, Occultist, Psychic, Skald
Casting time: 1 standard action
Components: V, S
Range: 30 ft.
Duration: instantaneous
Saving throw: none
Spell resistance: no
Area: one 10-ft. cube
:::

You examine an area at range as if you were searching for fine details with the Perception skill.
Make a Perception check with a -5 penalty, modified as normal for conditions. No penalty is applied
for distance. Apply the result against the DC for any hidden features, such as secret doors, traps,
or hidden treasure. You must be able to see the area you are attempting to search, and you only find
details that can be perceived with sight or touch. Sift detects only objects and features, not
actual creatures.
