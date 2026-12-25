+++
id = "ref/spell/shining-cord"
kind = "spell"
title = "Shining Cord"
aon = "SpellDisplay.aspx?ItemName=Shining%20Cord"
source_ids = ["inner-sea-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shining_cord", path = "json/spells9.json" },
]
[[sources]]
publication = "inner-sea-magic"
page = "60"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["force"]
levels = [
  { class = "Magus", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a small length fine of silver chain worth 100 gp)"
range = "30 ft."
effects = [
  { label = "Target", value = "1 creature" },
]
duration = "1 round/level or instantaneous (see below)"
saving_throw = "Fortitude partial (see below)"
spell_resistance = "yes"
summary = { text = "Cord to a foe: +2 AC vs. it, +5 Sense Motive on it. Over 30 ft. apart: 1d6/2 levels.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Magus
Casting time: 1 standard action
Components: V, S, M (a small length fine of silver chain worth 100 gp)
Range: 30 ft.
Duration: 1 round/level or instantaneous (see below)
Saving throw: Fortitude partial (see below)
Spell resistance: yes
Target: 1 creature
Descriptors: force
:::

When you cast this spell, you make a ranged touch attack against a single opponent within 30 feet.
If you hit, a thin silver strand extends from your body to its, forming a connection that allows you
to anticipate its actions. For the duration of the spell, you receive a +5 insight bonus on all
Perception and Sense Motive checks opposed by the target. You gain a +5 insight bonus on all
Spellcraft checks made to identify your opponent's spell as part of a counterspelling attempt.
Finally, you gain a +2 dodge bonus to your AC against attacks made against you by the target.

Lastly, if either you or the target moves more than 30 feet away from the other, the cord crackles
with a surge of light and sends a blast of force along its length to the other end. This blast deals
1d6 points of damage per two caster levels (maximum 10d6) and stuns the one who moved out of range
for 1 round - a successful Fortitude save halves the damage and negates the stun effect. This blast
ends the spell and severs the connection between you and your target.

Although the shining cord makes a visible connection between you and your target, creatures can move
through it without ill effect. The cord even passes through solid objects as necessary to maintain
the connection between you and the target.
