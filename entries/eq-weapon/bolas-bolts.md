+++
id = "ref/eq-weapon/bolas-bolts"
kind = "item"
title = "Bolas bolts"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bolas_bolts", path = "json/equipment_weapons.json" },
]
access = [
  { who = "ref/race/duergar", strength = "common" },
]
[[sources]]
publication = "monster-codex"
page = "44"

[fields]
kind = "item"
category = "Weapons"
weight = "4 lbs."
+++

Bolas bolts are bolas-like projectiles used as ammunition for slaver's crossbows. If you hit a
target with a bolas bolt fired from a slaver's crossbow, attempt a [trip](ref/rule/trip) combat
maneuver against your target (don't add your Strength bonus when attempting the combat maneuver
check). You can't be tripped during your own trip attempt when using a bolas bolt.

On a critical hit, instead of dealing extra damage, the bolas bolt ensnares its target. Your target
is [entangled](ref/rule/entangled) until it or an ally succeeds at a DC 15 Strength check to break
the bolas cords. A [light slaver's crossbow](ref/eq-weapon/light-slavers-crossbow) can entangle a
target up to the same size as its intended wielder, and a
[heavy slaver's crossbow](ref/eq-weapon/heavy-slavers-crossbow) can entangle a creature up to one
size larger. A masterwork bolas bolt or one with an enhancement bonus of at least +1 increases the
DC of the Strength check to break the bolas to 20.

If the attack trips and entangles a target, the creature cannot move from its square until it breaks
free of the bolas cords.

::: statblock
Cost: 20 gp
Weight: 4 lbs.
Category: Ammunition
Proficiency: Ammunition
:::
