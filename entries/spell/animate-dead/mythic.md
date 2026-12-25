+++
id = "ref/spell/animate-dead/mythic"
kind = "rule"
title = "Animate Dead, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/animate-dead", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "84"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Add your tier to caster level for HD you animate. A second use skips material cost.", written = true }
+++

Add your tier to your caster level when determining how many Hit Dice of undead you can animate with
a single casting of this spell. This doesn't increase the total number of Hit Dice worth of undead
you can control. By expending a second use of mythic power, you can ignore the spell's material
component cost.

_Augmented (6th):_ If you expend two uses of mythic power, any skeletons or zombies you create gain
either the [agile or savage mythic template](ref/rule/mythic-simple-templates). This template lasts
for a number of days equal to your tier.

Alternatively, if you're 8th tier and expend 10 uses of mythic power, any skeletons you create
permanently gain the [mythic skeleton](ref/template/mythic-skeleton) template.
