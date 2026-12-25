+++
id = "ref/spell/detect-the-faithful"
kind = "spell"
title = "Detect the Faithful"
aon = "SpellDisplay.aspx?ItemName=Detect%20the%20Faithful"
source_ids = ["ultimate-intrigue", "taldor-echoes-of-glory"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "detect_the_faithful", path = "json/spells3.json" },
]
access = [
  { who = "ref/faith/sarenrae", strength = "common" },
  { name = "Taldor", strength = "common" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "212"
[[sources]]
publication = "taldor-echoes-of-glory"
page = "25"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Antipaladin", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "60 ft."
effects = [
  { label = "Area", value = "cone-shaped emanation" },
]
duration = "concentration, up to 1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Find others of the same faith.", publication = "ultimate-intrigue", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Antipaladin, Cleric, Druid, Hunter, Inquisitor, Oracle, Paladin, Ranger, Shaman, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: 60 ft.
Duration: concentration, up to 1 minute/level (D)
Saving throw: none
Spell resistance: no
Area: cone-shaped emanation
:::

You can detect other worshipers of your deity (mortal worshipers, outsider servants, and so on). The
amount of information revealed depends on how long you focus on a particular area or subject.

_1st Round:_ Presence or absence of the faithful.

_2nd Round:_ Number of individual faithful in the area.

_3rd Round:_ The exact location of each worshiper. If a fellow worshiper is outside your line of
sight, then you discern his direction but not his exact location.

Each round, you can rotate to detect worshipers in a new area. The spell can penetrate barriers, but
a sheet of lead, 1 foot of stone, 1 inch of common metal, or 3 feet of wood or dirt blocks it. A
creature's personal interpretation of its beliefs determines whether or not it is of the same faith
as you-hence heretics and splinter cultists of your deity still count as worshipers of that deity.
Furthermore, since the spell picks up a creature's current beliefs and feelings, a creature actively
pretending to be a member of the same faith also appears to the spell to be a member. Thus, the
spell is still useful in locating potential hidden members of the same faith among the general
populace, but on its own, it doesn't weed out spies.
