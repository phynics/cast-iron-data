+++
id = "ref/spell/unflappable-mien"
kind = "spell"
title = "Unflappable Mien"
aon = "SpellDisplay.aspx?ItemName=Unflappable%20Mien"
source_ids = ["disciples-doctrine"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unflappable_mien", path = "json/spells11.json" },
]
access = [
  { name = "Kalistocrats", strength = "common" },
]
[[sources]]
publication = "disciples-doctrine"
page = "19"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["force"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Occultist", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, F (a diamond clasp, brooch, or pin worth at least 100 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level or until discharged; see text"
saving_throw = "see text"
spell_resistance = "no"
summary = { text = "Ward can blast a creature that pushes through it. One blast: 1d4 force/level (max 10d4).", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Arcanist, Bard, Mesmerist, Occultist, Psychic, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, F (a diamond clasp, brooch, or pin worth at least 100 gp)
Range: personal
Duration: 10 minutes/level or until discharged; see text
Saving throw: see text
Spell resistance: no
Target: you
Descriptors: force
:::

When a creature attempts to touch you with an attack (such as a touch attack, an unarmed strike, an
attack with a natural weapon, or a grapple), it feels a field of force blocking its way. It can
choose to abandon the attempt, losing its action, or to push through the ward. If it pushes through,
you can trigger a wave of force against that creature. This discharges the spell, deals 1d4 points
of force damage per caster level (maximum 10d4), and pushes the creature back 5 feet. If the
creature cannot be pushed back 5 feet (if a solid surface is directly behind it, for example), it
takes 2d4 additional points of force damage. A successful Fortitude saving throw halves the total
amount of force damage the creature takes.

Members of the Prophet of Kalistrade prestige class can cast this spell, even though it is not a
divination or enchantment.
