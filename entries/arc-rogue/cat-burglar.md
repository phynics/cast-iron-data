+++
id = "ref/arc-rogue/cat-burglar"
kind = "archetype"
title = "Cat Burglar"
aon = "ArchetypeDisplay.aspx?FixedName=Rogue%20Cat%20Burglar"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "cat_burglar", path = "json/archetypes_rogue.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/rogue" },
]
access = [
  { who = "ref/race/catfolk", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "92"

[fields]
kind = "archetype"
features = [
  { anchor = "phantom-presence", level = 4 },
  { anchor = "trap-saboteur", level = 8 },
]
trades = [
  { replaces = "Uncanny dodge", feature = "uncanny-dodge", by = ["phantom-presence"] },
  { replaces = "Improved uncanny dodge", feature = "improved-uncanny-dodge", by = ["trap-saboteur"] },
]
+++

Gifted with finesse and stealth, catfolk make excellent burglars. Cat burglars are masters of
breaking and entering, using their feline grace to make it seem as though no crime was ever
committed in the first place. Few locks can withstand skilled cat burglars, and such nimble rogues
are capable of bypassing traps without activating them and enabling associates to do the same. A cat
burglar has the following class features.

## Phantom Presence (Ex) {#phantom-presence}

At 4th level, a cat burglar masters stealthy movement and leaves no trace of her passing in dungeons
and cities. While in dungeon and urban environments, she leaves no trail and cannot be tracked,
though she can choose to leave behind a trail if she so desires. Furthermore, she can always choose
to take 10 when making a Stealth check. This ability replaces uncanny dodge.

## Trap Saboteur (Su) {#trap-saboteur}

At 8th level, a cat burglar becomes a master of avoiding and manipulating traps and locks. She can
attempt to open a lock as a standard action and takes 1/2 the normal amount of time to disable traps
(minimum 1 round) . When she has bypassed a trap without disarming it, she can also choose to
suppress its trigger for up to 1 minute. If she does, she can also choose to end this suppression
prematurely as a free action. This ability replaces improved uncanny dodge.

## Rogue Talents {#rogue-talents}

The following rogue talents complement the cat burglar archetype:
[fast stealth](ref/talent/fast-stealth), [quick disable](ref/talent/quick-disable) (_Core
Rulebook_); nimble climber, single-minded appraiser (_Advanced Race Guide_);
[fast picks](ref/talent/fast-picks) (_Advanced Player's Guide_);
[terrain mastery](ref/talent/terrain-mastery) (_Ultimate Combat_).

## Advanced Talents {#advanced-talents}

The following advanced rogue talents complement the cat burglar archetype: another day, fast tumble
(_Advanced Player's Guide_); hide in plain sight (_Ultimate Combat_).
