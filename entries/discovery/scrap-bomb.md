+++
id = "ref/discovery/scrap-bomb"
kind = "class_option"
title = "Scrap Bomb"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "scrap_bomb", path = "json/class_ability_discoveries.json" },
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

When the alchemist creates a bomb, he can choose to have it explode into shards of shrapnel that
deal piercing damage. A creature that takes a direct hit from a scrap bomb takes 1 point of
[bleed](ref/rule/bleed) damage per die of bomb damage unless it succeeds at a Reflex save.
