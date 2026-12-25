+++
id = "ref/spell/feather-fall/mythic"
kind = "rule"
title = "Feather Fall, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/feather-fall", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "93"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "One more target per level, at any spacing. Augmented: landing bursts of force.", written = true }
+++

The spell affects one additional target per level. The targets don't have to be within 20 feet of
each other.

_Augmented (4th):_ If you expend two uses of mythic power, the spell absorbs the targets' velocity
and transforms it into a concussive blast. Targets fall at the normal rate (not slowed) but land
safely. When a target lands, it creates a 10-foot-radius burst of force that deals 1d6 points of
damage per caster level (maximum 5d6, Reflex half, DC equal to the DC of feather fall). The targets
of this spell are unaffected by these concussive blasts.
