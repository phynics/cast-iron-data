+++
id = "ref/magic-enh/burning"
kind = "item"
title = "Burning"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "burning", path = "json/magic_enhancements2.json" },
]
access = [
  { who = "ref/monster/giant-fire-fire-giant", strength = "common" },
]
[[sources]]
publication = "monster-codex"
page = "57"

[fields]
kind = "item"
category = "Magic Special Abilities"
price = "+2 bonus"
weight = "-"
slot = "none"
aura = "strong evocation"
caster_level = "12th"
+++

::: statblock
Aura: strong evocation
CL: 12th
Slot: none
Price: +2 bonus
Weight: -
:::

A burning weapon causes an unattended flammable object to ignite when struck (Fortitude DC 13
negates for magic items), dealing 1d6+1 points of fire damage to the object each round after it's
ignited. An item made mostly or entirely out of wood is even more susceptible to this effect, taking
2d6+2 points of fire damage. This effect lasts for 1d4 rounds. A creature that ends its turn in the
same space as a burning object takes 1d6+1 points of fire damage.

Up to three times per day, the bearer of a burning weapon can, on command, cause a single object
that has been ignited by the weapon to burn even brighter, increasing the duration of its burning
effect by 1d4+1 rounds and causing the fire to expand in a [burst](ref/misc/burst) that extends 5
feet from the object. This burst of fire deals 1d6+1 points of fire damage to each creature in that
area, and it can ignite unattended flammable objects within that area as if they had been hit with
the weapon.

[Fire giants](ref/monster/giant-fire-fire-giant) often make use of burning weapons in their fervid
crusades against other races.

### Construction

::: statblock
Requirements: [Craft Magic Arms and Armor](ref/feat/craft-magic-arms-and-armor), [elemental touch](ref/spell/elemental-touch)
Cost: +2 bonus
:::
