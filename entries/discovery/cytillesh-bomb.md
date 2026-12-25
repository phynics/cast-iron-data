+++
id = "ref/discovery/cytillesh-bomb"
kind = "class_option"
title = "Cytillesh Bomb"
source_ids = ["inner-sea-monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "cytillesh_bomb", path = "json/class_ability_discoveries.json" },
]
access = [
  { who = "ref/monster/derro", strength = "common" },
]
[[sources]]
publication = "inner-sea-monster-codex"
page = "23"

[fields]
kind = "class_option"
group = "alchemist-discovery"
+++

When the alchemist creates a bomb, he can infuse it with
[cytillesh extract](ref/eq-poison/cytillesh-extract). Cytillesh bombs deal 1d4 points of damage,
plus 1d4 points of damage for every odd-numbered level, instead of 1d6. Creatures that take a direct
hit from a cytillesh bomb are [sickened](ref/misc/sickened) for 1 round per alchemist level unless
they succeed at Fortitude saves. If a creature is rendered unconscious from this bomb or any other
attack before it is able to remove the sickened condition, the victim loses all memory from the last
hour and cannot form new memories for 8 hours. The lost and prevented memories might return later as
dreams, and can be restored with a _[restoration](ref/spell/restoration)_ spell. This discovery
doesn't stack with other discoveries that alter an alchemist's bomb.
