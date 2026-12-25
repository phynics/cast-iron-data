+++
id = "ref/spell/sleep/mythic"
kind = "rule"
title = "Sleep, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/sleep", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "108"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Affects 8 HD of creatures in the order you choose. 3 mythic power: 1-mile radius.", written = true }
+++

The spell affects up to 8 Hit Dice of creatures, and you can choose the order in which creatures are
affected by the spell. Any effect that would automatically awaken a sleeping creature instead allows
it to attempt a new Will saving throw to awaken.

_Augmented (8th):_ If you expend three uses of mythic power, you can target all living creatures
other than you that have 8 Hit Dice or fewer in a 1-mile radius centered on you. Creatures that fail
their saving throws fall asleep for a number of days equal to your tier. You can select a number of
creatures up to your tier to not be affected by the spell.
