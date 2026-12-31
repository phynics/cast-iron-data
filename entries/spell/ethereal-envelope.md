+++
id = "ref/spell/ethereal-envelope"
kind = "spell"
title = "Ethereal Envelope"
aon = "SpellDisplay.aspx?ItemName=Ethereal%20Envelope"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ethereal_envelope", path = "json/spells4.json" },
]
[[sources]]
publication = "occult-adventures"
page = "170"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["teleportation"]
levels = [
  { class = "Psychic", level = 5 },
  { class = "Spiritualist", level = 4 },
]
casting_time = "1 standard action"
components = "S, M (empty crystal box)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 hour/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Shroud your unconscious self in a cocoon on the Ethereal Plane.", publication = "occult-adventures", page = "151" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Spiritualist\
5: Psychic
Casting time: 1 standard action
Components: S, M (empty crystal box)
Range: personal
Duration: 1 hour/level (D)
Saving throw: none
Spell resistance: no
Target: you
Subschool: teleportation
:::

You place yourself into a cataleptic meditative state and shunt yourself to the Ethereal Plane,
where your body is cocooned within a folded ripple of misty space, with total cover from creatures
on the Ethereal Plane. While inside your ethereal envelope, you are treated as being asleep for most
purposes. You can choose an amount of time within the duration when casting this spell, and you
automatically dismiss the spell when that time elapses. Your ethereal envelope counts as an object
of your size with AC 10, [hardness](ref/rule/breaking-things#sec-smashing-an-object) 5, and hit
points equal to twice your level, and it is immune to bludgeoning damage. An attacker must be on the
Ethereal Plane or have a way to see ethereal objects in order to detect your ethereal envelope. The
envelope can also be broken open with a successful Strength check with a DC equal to 15 + your
caster level (to a maximum DC of 30). If the ethereal envelope is destroyed, the spell ends
immediately.

When the spell ends, you remain asleep without the protection of the envelope for 1 round. At the
end of that round, you are shunted back to the Material Plane at the location where you cast the
spell, and you are staggered for 1 round as you reorient yourself to the Material Plane. You can't
use this spell to travel from your location on the Ethereal Plane. If the space you formerly
occupied is now occupied by another creature or object, you are shunted to the nearest open space
and take 1d10 points of damage.
