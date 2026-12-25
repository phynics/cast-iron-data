+++
id = "ref/spell/regenerate/mythic"
kind = "rule"
title = "Regenerate, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/regenerate", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "105"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Faster to cast; adds regeneration equal to tier. Can revive the newly decapitated.", written = true }
+++

The casting time changes to 1 standard action and the target changes to 1 living creature or corpse
touched. The spell removes the blinded, dazzled, and deafened conditions. The target gains
regeneration equal to your tier (overcome by acid and fire) for 1 round per caster level. If the
target was killed by amputation or decapitation (such as from a vorpal weapon) within the past 1
round, the spell regenerates lost body parts and brings the creature back to life (as breath of
life), treating it as if it had negative hp equal to its Constitution score.
