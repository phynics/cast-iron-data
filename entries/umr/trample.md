+++
id = "ref/umr/trample"
kind = "rule"
title = "Trample and Stampede"
source_ids = ["bestiary-5", "bestiary", "bestiary-6", "bestiary-2", "bestiary-3", "bestiary-4"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "trample", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "300"
[[sources]]
publication = "bestiary"
page = "174, 305"
[[sources]]
publication = "bestiary-6"
page = "299"
[[sources]]
publication = "bestiary-2"
page = "302"
[[sources]]
publication = "bestiary-3"
page = "300"
[[sources]]
publication = "bestiary-4"
page = "301"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Overruns smaller foes for slam + 1-1/2 Str damage. Full-round; Reflex half if no AoO.", written = true }
+++

## Trample (Ex)

As a full-round action, a creature with the trample ability can attempt to overrun any creature that
is at least one size category smaller than itself. This works just like the overrun combat maneuver,
but the trampling creature does not need to attempt a check; it merely has to move over opponents in
its path. Targets of a trample take an amount of damage equal to the trampling creature's slam
damage + 1-1/2 times its Strength modifier. Targets of a trample can make an attack of opportunity,
but at a -4 penalty. If a target forgoes an attack of opportunity, it can attempt a Reflex save to
avoid the trampling creature and take half damage. The save DC against a creature's trample attack
is 10 + 1/2 the creature's HD + the creature's Strength modifier (the exact DC is given in the
creature's descriptive text). A trampling creature can only deal its trampling damage to each target
once per round, no matter how many times its movement takes it over a target creature.

**Format:** trample (2d6+9, DC 20)

**Location:** Special Attacks

## Stampede

A stampede occurs if three or more creatures with stampede make a trample attack while remaining
adjacent to each other. While stampeding, the creatures can trample foes of their size or smaller,
and the trample's save DC increases by +2.
