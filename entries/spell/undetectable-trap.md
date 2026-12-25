+++
id = "ref/spell/undetectable-trap"
kind = "spell"
title = "Undetectable Trap"
aon = "SpellDisplay.aspx?ItemName=Undetectable%20Trap"
source_ids = ["ultimate-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "undetectable_trap", path = "json/spells11.json" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "228"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Occultist", level = 3 },
  { class = "Ranger", level = 2 },
]
casting_time = "10 minutes (see text)"
components = "V, S, M (a square of black silk worth 50 gp)"
range = "touch"
effects = [
  { label = "Target", value = "trap touched" },
]
duration = "1 day/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Make a trap extremely difficult to find.", publication = "ultimate-intrigue", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Antipaladin, Hunter, Ranger\
3: Occultist
Casting time: 10 minutes (see text)
Components: V, S, M (a square of black silk worth 50 gp)
Range: touch
Duration: 1 day/level (D)
Saving throw: none
Spell resistance: no
Target: trap touched
Subschool: glamer
:::

You shroud a single trap with a powerful illusion to make it more difficult to locate. Spells like
detect magic can't locate any magic aura from either the target trap or from undetectable trap.
Furthermore, a character under the effect of the [find traps](ref/spell/find-traps) spell doesn't
receive an automatic chance to locate the target trap when she comes within 10 feet of it, and the
bonus on Perception checks from find traps doesn't apply to attempts to notice the target trap. Add
1/2 your caster level to the DC for any creature without the trapfinding class ability to notice the
target trap with Perception checks.

A ranger with the ranger traps class feature can cast this spell on a ranger trap he creates as part
of the same action he uses to prepare a ranger trap. This doesn't reduce the spell's casting time if
such a ranger casts this spell on an ordinary trap, even one that he created himself using Craft
(traps).
