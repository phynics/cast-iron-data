+++
id = "ref/spell/carry-companion"
kind = "spell"
title = "Carry Companion"
aon = "SpellDisplay.aspx?ItemName=Carry%20Companion"
source_ids = ["knights-of-the-inner-sea"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "carry_companion", path = "json/spells2.json" },
]
[[sources]]
publication = "knights-of-the-inner-sea"
page = "28"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a pinch of sand or limestone dust)"
range = "touch"
effects = [
  { label = "Target", value = "one willing creature touched" },
]
duration = "permanent; see text"
saving_throw = "none"
spell_resistance = "yes (harmless)"
summary = { text = "Turn a helpful animal or beast into a figurine. Set it down and speak to restore it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Arcanist, Druid, Hunter, Paladin, Ranger, Red Mantis Assassin, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a pinch of sand or limestone dust)
Range: touch
Duration: permanent; see text
Saving throw: none
Spell resistance: yes (harmless)
Target: one willing creature touched
:::

You touch an animal or magical beast that has a helpful attitude toward you, instantly transforming
the creature into a miniature figurine of stone, small enough to fit into the palm of your hand.
Creatures with an attitude of less than helpful will not tolerate this spell, and it automatically
fails to work on them. An intelligent animal or magical beast must be a willing subject in order for
this spell to take effect. Any items that the creature wears (such as a harness or saddle) or
carries (such as those stowed in saddlebags) are transformed along with the creature.

While miniaturized, the creature is under an effect similar to that of a
[flesh to stone](ref/spell/flesh-to-stone) spell: It is mindless and inert, and does not seem alive
when viewed with spells like [deathwatch](ref/spell/deathwatch). However, you may return the
creature to its normal form at any time simply by placing the figurine on the ground, touching it,
and uttering a word of command. Otherwise, the creature remains in miniature form unless the spell
is broken, such as by [dispel magic](ref/spell/dispel-magic) or stronger magic. Unlike a
_[flesh to stone](ref/spell/flesh-to-stone)_ spell, a creature affected by _carry companion_ is
unaffected by [stone to flesh](ref/spell/stone-to-flesh). If the miniature figurine is broken or
damaged, the creature (if returned to its original state) has similar damage or deformities.
