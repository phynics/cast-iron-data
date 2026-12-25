+++
id = "ref/spell/see-beyond"
kind = "spell"
title = "See Beyond"
aon = "SpellDisplay.aspx?ItemName=See%20Beyond"
source_ids = ["divine-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "see_beyond", path = "json/spells15.json" },
]
[[sources]]
publication = "divine-anthology"
page = "13"

[fields]
kind = "spell"
school = "divination"
descriptors = ["meditative"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Shaman", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 hour"
components = "V, M (soothing incense worth 300 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "24 hours or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+5 Perception, +10 to see the invisible or ethereal. Can end it to see through solids.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 3: Arcanist, Cleric, Oracle, Shaman, Warpriest, Witch, Wizard
Casting time: 1 hour
Components: V, M (soothing incense worth 300 gp)
Range: personal
Duration: 24 hours or until discharged
Saving throw: none
Spell resistance: no
Target: you
Descriptors: meditative
:::

You attune your mind and your sight to the hidden world of spirits. You gain a +5 circumstance bonus
on Perception checks; this circumstance bonus increases to a +10 circumstance bonus on Perception
checks to find invisible creatures or objects, incorporeal creatures or objects, or things that
exist only on the Ethereal Plane. Additionally, at any time during the spell's duration, you can
push your ethereal vision even further as a swift action. When you do, you can see through solid
objects (as if using a ring of x-ray vision) for 5 rounds. After this time, the spell ends.
