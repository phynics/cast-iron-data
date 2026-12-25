+++
id = "ref/spell/break/mythic"
kind = "rule"
title = "Break, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/break", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "87"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Affects one object per level; can destroy them. Destroying takes two mythic uses.", written = true }
+++

You can target up to 1 Medium or smaller object per caster level.

_Augmented (3rd):_ If you expend two uses of mythic power, target objects gain the broken condition
on a successful save and are destroyed on a failed save. This doesn't affect mythic objects or
objects held or carried by mythic creatures.
