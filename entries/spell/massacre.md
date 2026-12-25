+++
id = "ref/spell/massacre"
kind = "spell"
title = "Massacre"
aon = "SpellDisplay.aspx?ItemName=Massacre"
source_ids = ["horror-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "massacre", path = "json/spells14.json" },
]
[[sources]]
publication = "horror-adventures"
page = "122"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["death"]
levels = [
  { class = "Arcanist", level = 9 },
  { class = "Cleric", level = 9 },
  { class = "Oracle", level = 9 },
  { class = "Psychic", level = 9 },
  { class = "Shaman", level = 9 },
  { class = "Sorcerer", level = 9 },
  { class = "Witch", level = 9 },
  { class = "Wizard", level = 9 },
]
casting_time = "1 standard action"
components = "V, S, M (a flask of ectoplasmic residue)"
range = "60 ft."
effects = [
  { label = "Area", value = "60-ft. line" },
]
duration = "instantaneous"
saving_throw = "Fortitude negates"
spell_resistance = "yes"
summary = { text = "Slaughter creatures in a line.", publication = "horror-adventures", page = "100" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 9: Arcanist, Cleric, Oracle, Psychic, Shaman, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a flask of ectoplasmic residue)
Range: 60 ft.
Duration: instantaneous
Saving throw: Fortitude negates
Spell resistance: yes
Area: 60-ft. line
Descriptors: death
:::

You unleash a wave of necromantic energy that snuffs out the life force of those in its path. This
wave pulses out from you in a line 5 feet wide and 30 feet long. The wave visibly rips the souls
from the bodies of those it passes through, which manifest as screaming, transparent versions of the
affected creatures. The wave kills every living creature of 17 or fewer HD in the line, starting
with the creature closest to you, to a maximum of 1d4 HD of creatures per caster level. No creature
of 18 or more HD can be affected. If a creature succeeds at its saving throw or has too many HD, it
doesn't count against the HD the spell can kill The wave continues to affect creatures as it rolls
away from you until you either run out of HD to affect or reach the limit of the spell's area. If
the spell does not kill any creatures, the unreleased necromantic energy violently explodes in the
final square of the 60-foot line, dealing 10d6 points of damage + 1 point per caster level to any
creature in that square with no saving throw. If several creatures occupy the same square, roll
randomly to determine which is affected.
