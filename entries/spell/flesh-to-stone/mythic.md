+++
id = "ref/spell/flesh-to-stone/mythic"
kind = "rule"
title = "Flesh to Stone, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/flesh-to-stone", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "94"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Even on a save, target is slowed for tier rounds. It can end this by hurting itself.", written = true }
+++

A creature that succeeds at its saving throw is partially petrified, becoming slowed (as the
[slow](ref/spell/slow) spell) for a number of rounds equal to your tier. The creature can end this
effect early by spending a full-round action breaking away its own petrified flesh, dealing 5d10
points of damage to itself. Any effect that removes or reverses petrification negates this partial
petrification and the slow effect. The spell can affect objects and undead, as long as the target is
primarily made of flesh or bone, such as a corpse or zombie. The spell doesn't affect the target's
gear. If cast on a creature with equipment, the creature transforms into stone but its gear doesn't.

_Augmented (9th):_ If you expend two uses of mythic power, any Large or smaller creature fully
petrified by the spell immediately animates and follows your commands, as if you had cast animate
objects.
