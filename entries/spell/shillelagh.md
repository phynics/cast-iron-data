+++
id = "ref/spell/shillelagh"
kind = "spell"
title = "Shillelagh"
aon = "SpellDisplay.aspx?ItemName=Shillelagh"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shillelagh", path = "json/spells9.json" },
]
[[sources]]
publication = "core-rulebook"
page = "342"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "one touched nonmagical oak club or quarterstaff" },
]
duration = "1 minute/level"
saving_throw = "Will negates (object)"
spell_resistance = "yes (object)"
summary = { text = "Cudgel or quarterstaff becomes +1 weapon (2d6 damage) for 1 min./level.", publication = "core-rulebook", page = "229" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Druid, Hunter
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 minute/level
Saving throw: Will negates (object)
Spell resistance: yes (object)
Target: one touched nonmagical oak club or quarterstaff
:::

Your own nonmagical club or quarterstaff becomes a weapon with a +1 enhancement bonus on attack and
damage rolls. A quarterstaff gains this enhancement for both ends of the weapon. It deals damage as
if it were two size categories larger (a Small club or quarterstaff so transmuted deals 1d8 points
of damage, a Medium 2d6, and a Large 3d6), +1 for its enhancement bonus. These effects only occur
when the weapon is wielded by you. If you do not wield it, the weapon behaves as if unaffected by
this spell.
