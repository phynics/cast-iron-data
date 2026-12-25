+++
id = "ref/arc-barbarian/drunken-rager"
kind = "archetype"
title = "Drunken Rager"
aon = "ArchetypeDisplay.aspx?FixedName=Barbarian%20Drunken%20Rager"
source_ids = ["alchemy-manual"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "drunken_rager", path = "json/archetypes_barbarian.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/barbarian" },
]
access = [
  { who = "ref/race/dwarf", strength = "common" },
]
[[sources]]
publication = "alchemy-manual"
page = "12"

[fields]
kind = "archetype"
features = [
  { anchor = "drunken-rage", level = 1 },
  { anchor = "staggering-evasion", level = 2 },
  { anchor = "tolerance", level = 3 },
  { anchor = "improved-staggering-evasion", level = 5 },
  { anchor = "drunken-swing", level = 12 },
]
trades = [
  { replaces = "Fast movement", feature = "fast-movement", by = ["drunken-rage"] },
  { replaces = "Uncanny dodge", feature = "uncanny-dodge", by = ["staggering-evasion"] },
  { replaces = "Trap sense", feature = "trap-sense", by = ["tolerance"] },
  { replaces = "Improved uncanny dodge", feature = "improved-uncanny-dodge", by = ["improved-staggering-evasion"] },
  { replaces = "The rage power gained at 12th level", feature = "rage-powers", levels = [12], by = ["drunken-swing"] },
]
+++

These hotheaded, hard-drinking ruffians and brawlers are as dangerous in the midst of combat as they
are in a tavern, and they wouldn't be caught dead without a libation for either occasion.

## Drunken Rage (Ex) {#drunken-rage}

At 1st level, a drunken rager can drink a unit of ale or other strong alcohol while raging to gain 1
drunken rage point. The act of drinking is a standard action that does not provoke attacks of
opportunity. At 1st level, the barbarian can have a maximum of 1 drunken rage point; this maximum
increases by 1 every 2 levels thereafter. These drunken rage points last for 1 hour or until spent,
whichever comes first. The barbarian can use drunken rage points only while raging. Unless otherwise
noted, spending a drunken rage point is a free action.

A drunken rager can spend 1 drunken rage point to increase her movement speed by 20 feet for 1
round, provided she is wearing no armor, light armor, or medium armor and is not carrying a heavy
load. She can also spend 1 drunken rage point to gain 1 additional round of her rage class feature,
which lasts for 1 hour or until used.

This ability replaces fast movement.

## Staggering Evasion (Ex) {#staggering-evasion}

At 2nd level, as long as she has at least 1 drunken rage point, a drunken rager gains
[evasion](ref/ability/evasion), as the [rogue](ref/class/rogue) class feature of the same name. This
ability replaces uncanny dodge.

## Tolerance (Ex) {#tolerance}

At 3rd level, as long as she has at least 1 drunken rage point, a drunken rager gains a +1 bonus on
saves against effects that would nauseate, poison, or sicken her, as well as saves to avoid
[addiction](ref/rule/addiction) or other ill effects associated with consuming alcohol. This bonus
increases by 1 at 6th level and every 3 levels thereafter. This ability replaces trap sense.

## Improved Staggering Evasion (Ex) {#improved-staggering-evasion}

At 5th level, as long as she has at least 2 drunken rage points, a drunken rager gains
[improved evasion](ref/talent/improved-evasion), as the rogue advanced talent of the same name. This
ability replaces improved uncanny dodge.

## Drunken Swing (Ex) {#drunken-swing}

At 12th level, a drunken rager can spend 1 drunken rage point as a swift action before making a
melee attack to drastically increase the deadliness of her attack. The critical threat range of her
next attack that round increases by 1 (for example, a critical threat range of 20 would increase to
19-20). This ability does not stack with any other effect that expands the critical threat range of
a weapon. At 16th level and again at 20th level, the barbarian can spend 1 additional drunken rage
point to further increase the critical threat range of her next attack (to a maximum critical threat
range increase of 3 at 20th level). This ability replaces the rage power gained at 12th level.
