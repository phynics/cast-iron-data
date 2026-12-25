+++
id = "ref/spell/detect-secret-doors"
kind = "spell"
title = "Detect Secret Doors"
aon = "SpellDisplay.aspx?ItemName=Detect%20Secret%20Doors"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "detect_secret_doors", path = "json/spells3.json" },
]
[[sources]]
publication = "core-rulebook"
page = "268"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Alchemist", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Investigator", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "60 ft."
effects = [
  { label = "Area", value = "cone-shaped emanation" },
]
duration = "concentration, up to 1 min./level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Reveals hidden doors within 60 ft.", publication = "core-rulebook", page = "224" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Alchemist, Arcanist, Bard, Investigator, Mesmerist, Occultist, Psychic, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: 60 ft.
Duration: concentration, up to 1 min./level (D)
Saving throw: none
Spell resistance: no
Area: cone-shaped emanation
:::

You can detect secret doors, compartments, caches, and so forth. Only passages, doors, or openings
that have been specifically constructed to escape detection are detected by this spell. The amount
of information revealed depends on how long you study a particular area or subject.

_1st Round:_ Presence or absence of secret doors.

_2nd Round:_ Number of secret doors and the location of each. If an aura is outside your line of
sight, then you discern its direction but not its exact location.

_Each Additional Round:_ The mechanism or trigger for one particular secret portal closely examined
by you. Each round, you can turn to detect secret doors in a new area. The spell can penetrate
barriers, but 1 foot of stone, 1 inch of common metal, a thin sheet of lead, or 3 feet of wood or
dirt blocks it.
