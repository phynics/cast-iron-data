+++
id = "ref/spell/breath-of-life/mythic"
kind = "rule"
title = "Breath of Life, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/breath-of-life", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "87"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Heal 5d12+1/level; revive the dead within 2 rounds. Augment: more targets or rounds.", written = true }
+++

The spell heals 5d12 points of damage + 1 point per caster level (maximum +25). It can revive a
creature that died of hp damage within the past 2 rounds. If the target was slain by a death effect
that allows a saving throw, this spell allows the creature to attempt another save against that
effect. If this save is successful, the creature is revived with -10 hp plus the amount healed by
this spell.

_Augmented (9th):_ If you expend two uses of mythic power, you can target up to one creature per
caster level within 30 feet of you. Alternatively, you can target one creature that has been dead
for a number of rounds up to your caster level.
