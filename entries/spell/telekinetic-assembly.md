+++
id = "ref/spell/telekinetic-assembly"
kind = "spell"
title = "Telekinetic Assembly"
aon = "SpellDisplay.aspx?ItemName=Telekinetic%20Assembly"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "telekinetic_assembly", path = "json/spells10.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "246"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 minute"
components = "V, S, F (a miniature of the target siege engine, costing 10 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one disassembled siege engine" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Assembles a siege engine using 1 fewer worker for every two caster levels.", publication = "ultimate-combat", page = "215" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Arcanist, Magus, Occultist, Psychic, Red Mantis Assassin, Sorcerer, Wizard
Casting time: 1 minute
Components: V, S, F (a miniature of the target siege engine, costing 10 gp)
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: one disassembled siege engine
:::

You assemble a siege engine, using up to one fewer worker per two caster levels you possess. You can
do without one additional worker if you have any ranks in Knowledge (engineering), plus one
additional worker per 5 ranks you have in that skill. If your caster level combined with Knowledge
(engineering) fails to eliminate the need for workers, this spell fails.
