+++
id = "ref/discovery/void-bomb"
kind = "class_option"
title = "Void Bomb"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "void_bomb", path = "json/class_ability_discoveries.json" },
]
access = [
  { who = "ref/race/drow", strength = "typical" },
]
[[sources]]
publication = "monster-codex"
page = "32"

[fields]
kind = "class_option"
group = "alchemist-discovery"
ability_type = "Su"
+++

The following discoveries are available to [drow](ref/race/drow) alchemists. These discoveries
modify bombs and are marked with a dagger (†) to indicate they do not stack. Only one such discovery
can be applied to an individual bomb.

By combining the spores from strange fungi with slivers from extradimensional voids, some
[drow](ref/race/drow) alchemists create bombs that cause bursts of gravity capable of crushing those
inside. Void bombs deals 1d4 points of bludgeoning damage, plus 1d4 points of bludgeoning damage for
every 2 alchemist levels beyond 1st, instead of 1d6. A creature hit by the bomb must succeed at a
Reflex save against the bomb's DC. If it fails, it is knocked [prone](ref/rule/prone) and can't get
up for 1 round. If it succeeds, all of its movement speeds are reduced to 5 feet for 1 round. Other
creatures within 5 feet of the bomb's target take no damage, but must succeed at a Reflex save
against the bomb's DC or have all their movement speeds reduced to 5 feet for 1 round. An alchemist
must be 6th level before selecting this discovery.
