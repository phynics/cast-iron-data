+++
id = "ref/discovery/rocket-bomb"
kind = "class_option"
title = "Rocket Bomb"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rocket_bomb", path = "json/class_ability_discoveries.json" },
]
access = [
  { who = "ref/race/goblin", strength = "required" },
]
[[sources]]
publication = "advanced-race-guide"
page = "116"

[fields]
kind = "class_option"
group = "alchemist-discovery"
ability_type = "Su"
+++

The following alchemist discoveries can be taken only by [goblins](ref/race/goblin). Discoveries
that modify bombs are marked with a single asterisk (\*) and do not stack.

Alchemists with this discovery can prepare rockets to deliver their bombs. Rocket bombs dont’ target
a creature, instead exploding in a 20-foot radius, and all creatures in that area take the
alchemist's normal splash damage. The range increment on a rocket bomb is 50 feet. Rocket bombs
cannot be used with the [fast bombs](ref/discovery/fast-bombs),
[precise bomb](ref/discovery/precise-bombs), or strafe bomb discoveries. An alchemist must be at
least 6th level before selecting this discovery.
