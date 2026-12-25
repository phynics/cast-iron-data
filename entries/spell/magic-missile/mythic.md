+++
id = "ref/spell/magic-missile/mythic"
kind = "rule"
title = "Magic Missile, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/magic-missile", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "100"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Missiles deal 2d4+1 each and get past shield spells. Two mythic uses double missiles.", written = true }
+++

The damage dealt by each missile increases to 2d4+1. The missiles bypass the shield spell and
similar effects that block the non-mythic version of this spell.

_Augmented (4th):_ If you expend two uses of mythic power, the spell creates double the normal
number of missiles (affecting up to 10 creatures), its range increases to line of sight, and it
bypasses the targets' [spell resistance](ref/rule/spell-resistance) and spell immunity.
