+++
id = "ref/discovery/blackstar-bomb"
kind = "class_option"
title = "Blackstar Bomb"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blackstar_bomb", path = "json/class_ability_discoveries.json" },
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

The following discoveries are available to drow alchemists. These discoveries modify bombs and are
marked with a dagger (†) to indicate they do not stack. Only one such discovery can be applied to an
individual bomb.

This bomb crushes the target like a [void bomb](ref/discovery/void-bomb), then repels nearby
creatures with a burst of gravity. The target takes damage as if hit by a
[void bomb](ref/discovery/void-bomb). All other creatures within 5 feet of the target are subject to
a [bull rush](ref/rule/bull-rush). The alchemist uses his alchemist class level in place of his
Combat Maneuver Bonus, and adds his Intelligence modifier in place of his Strength or Dexterity
modifier to resolve the bull rush attempts. Creatures moved by a blackstar bomb are pushed directly
away from the target's square. An alchemist must have the void bomb discovery to create blackstar
bombs.
