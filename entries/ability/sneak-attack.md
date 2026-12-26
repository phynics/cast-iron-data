+++
id = "ref/ability/sneak-attack"
kind = "rule"
title = "Sneak Attack"
source_ids = ["core-rulebook", "ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sneak_attack", path = "json/class_abilities6.json" },
]
[[sources]]
publication = "core-rulebook"
page = "68"
[[sources]]
publication = "ultimate-combat"

[fields]
kind = "list_row"
list = "stat_term"
summary = { text = "Extra damage when flanking or when the target is denied its Dex bonus to AC.", written = true }
+++

Sneak Attack is a signature ability of the [rogue](ref/class/rogue) (and
[unchained rogue](ref/class/unchained-rogue)).

If a rogue can catch an opponent when he is unable to defend himself effectively from her attack,
she can strike a vital spot for extra damage.

The rogue's attack deals extra damage anytime her target would be denied a Dexterity bonus to AC
(whether the target actually has a Dexterity bonus or not), or when the rogue flanks her target.
This extra damage is 1d6 at 1st level, and increases by 1d6 every two rogue levels thereafter.
Should the rogue score a critical hit with a sneak attack, this extra damage is not multiplied.
Ranged attacks can count as sneak attacks only if the target is within 30 feet.

With a weapon that deals nonlethal damage (like a [sap](ref/eq-weapon/sap),
[whip](ref/eq-weapon/whip), or an unarmed strike), a rogue can make a sneak attack that deals
nonlethal damage instead of lethal damage. She cannot use a weapon that deals lethal damage to deal
nonlethal damage in a sneak attack, not even with the usual -4 penalty.

The rogue must be able to see the target well enough to pick out a vital spot and must be able to
reach such a spot. A rogue cannot sneak attack while striking a creature with
[concealment](ref/rule/concealment).

Rogues and [ninjas](ref/class/ninja) gain this ability at 1st level. [Slayers](ref/class/slayer)
gain it at 3rd level, starting at 1d6 damage and increasing by 1d6 every three slayer levels.
