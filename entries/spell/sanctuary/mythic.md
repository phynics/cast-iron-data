+++
id = "ref/spell/sanctuary/mythic"
kind = "rule"
title = "Sanctuary, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/sanctuary", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "107"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Add your tier to AC against attackers who get by. Augmented: protects more creatures.", written = true }
+++

If an attacker succeeds at its Will save to attack the protected target, add your tier to the
target's AC against the attack. If the target uses a healing spell or ability on another creature,
that creature gains the benefit of non-mythic sanctuary for 1 round. If the creature breaks the
non-mythic sanctuary by attacking, subsequent healing by the target doesn't create another
non-mythic sanctuary effect on the creature.

_Augmented (2nd):_ If you expend two uses of mythic power, select a number of additional creatures
equal to half your tier that are within reach. These creatures gain the benefit of non-mythic
sanctuary.
