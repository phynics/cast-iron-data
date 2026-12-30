+++
id = "ref/spell/shapechangers-gift"
kind = "spell"
title = "Shapechanger's Gift"
aon = "SpellDisplay.aspx?ItemName=Shapechanger%27s%20Gift"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shapechangers_gift", path = "json/spells9.json" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "235"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Alchemist", level = 5 },
  { class = "Arcanist", level = 5 },
  { class = "Investigator", level = 5 },
  { class = "Magus", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M (a piece of the creature whose form you plan to assume)"
range = "touch"
effects = [
  { label = "Target", value = "willing living creature touched" },
]
duration = "10 minutes/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Temporarily change a target into an animal, humanoid, or monstrous humanoid.", publication = "ultimate-wilderness", page = "222" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Alchemist, Arcanist, Investigator, Magus, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a piece of the creature whose form you plan to assume)
Range: touch
Duration: 10 minutes/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: willing living creature touched
Subschool: polymorph
:::

You change the target into an animal (as per [beast shape I](ref/spell/beast-shape-1)), humanoid (as
per [alter self](ref/spell/alter-self)), or monstrous humanoid (as per
[monstrous physique I](ref/spell/monstrous-physique-1)). The chosen form can't have a fly speed. The
subject's statistics change as per the appropriate spell except the creature's ability scores and
natural armor do not change. The creature can change between its natural form and the chosen form at
will as a standard action.
