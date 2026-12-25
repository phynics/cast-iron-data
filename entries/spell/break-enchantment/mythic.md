+++
id = "ref/spell/break-enchantment/mythic"
kind = "rule"
title = "Break Enchantment, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/break-enchantment", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "87"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Non-mythic effects end with no caster level check. Removes up to level 5 + half tier.", written = true }
+++

Against non-mythic effects, the spell automatically succeeds without requiring a caster level check.
Against mythic effects, add your tier to your caster level check. The maximum level of spell this
spell can remove is 5 + half your tier.

_Augmented (7th):_ If you expend two uses of mythic power, you can apply a removed enchantment,
transmutation, or curse to the creature that originally cast it. The creature must be a valid target
of the spell and on the same plane as you, and it gets a saving throw at the effect's original DC.
