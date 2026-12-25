+++
id = "ref/spell/temporal-regression"
kind = "spell"
title = "Temporal Regression"
aon = "SpellDisplay.aspx?ItemName=Temporal%20Regression"
source_ids = ["legacy-of-the-first-world"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "temporal_regression", path = "json/spells10.json" },
]
access = [
  { who = "ref/faith/shyka", strength = "common" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "31"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["teleportation"]
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Druid", level = 9 },
  { class = "Psychic", level = 8 },
  { class = "Sorcerer", level = 8 },
  { class = "Witch", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 standard action"
components = "V, S, F (hourglass filled with powdered horacalcum worth 1,500 gp)"
range = "personal and close (25 ft. + 5 ft./2 levels; see below)"
effects = [
  { label = "Effect", value = "see text" },
]
duration = "1 round/level or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Return later to your marked place and condition. Return costs negative levels.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 8: Arcanist, Psychic, Sorcerer, Witch, Wizard\
9: Druid
Casting time: 1 standard action
Components: V, S, F (hourglass filled with powdered horacalcum worth 1,500 gp)
Range: personal and close (25 ft. + 5 ft./2 levels; see below)
Duration: 1 round/level or until discharged
Saving throw: none
Spell resistance: no
Effect: see text
Subschool: teleportation
:::

When you complete this spell, note your current location and condition, including your hit point
total and any ongoing conditions affecting you as well as their durations (e.g. poison, sickened,
ability damage, and spell effects). This spell creates a beacon in space-time that's imperceptible
to anyone but you. As a standard action while you are within range of the beacon before the spell's
duration expires, you can discharge the spell to transport yourself back to the marked location and
restore yourself to the condition you were in when you cast the spell; this does not restore any
expended items, charges, or spells you may have used during that time. This does not reverse effects
for anyone else, and to bystanders it appears as though you teleported to the beacon location and
regained conditions you had when the beacon was set. Temporal regression strains your body; when the
spell is discharged, you gain 1 temporary negative level for every 2 rounds that passed since you
cast the spell. These negative levels disappear after 24 hours.

You can discharge the spell to transport yourself back to your beacon as an immediate action instead
of a standard action, but doing so utterly and entirely consumes the spell's focus.
