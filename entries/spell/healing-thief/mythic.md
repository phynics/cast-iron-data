+++
id = "ref/spell/healing-thief/mythic"
kind = "rule"
title = "Healing Thief, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/healing-thief", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "97"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Steal all healing, up to 10/level (max 100). Augmented, it works at close range.", written = true }
+++

Instead of stealing half the target's healing, you steal all of it. The amount of damage you steal
before the spell is discharged increases to 10 points per caster level (maximum 100 points).

_Augmented:_ If you expend two uses of mythic power, the range of the spell changes to close (25
feet + 5 feet per 2 caster levels). If the target has [fast healing](ref/umr/fast-healing) or
regeneration, you steal half of its fast healing or regeneration. Healing from these abilities count
toward the maximum healing stolen before the spell is discharged.
