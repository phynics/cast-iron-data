+++
id = "ref/talent/silencing-strike"
kind = "class_option"
title = "Silencing Strike"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "silencing_strike", path = "json/class_ability_rogue_talents.json" },
]
access = [
  { who = "ref/rule/aff-thieves", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "53"

[fields]
kind = "class_option"
group = "rogue-talent"
ability_type = "Su"
+++

The talent marked with an asterisk (\*) adds an effect to a rogue's sneak attack. Only one such
talent can be applied to an individual attack, and the decision must be made before the attack roll.

Using magic stolen from the [Hellknights](ref/rule/aff-lawknights), Council agents can render foes
silent. When a creature is damaged by the rogue's sneak attack, the rogue magically renders the
creature mute for 1 round unless it succeeds at a Will save (DC = 10 + half the rogue's level + the
rogue's Charisma modifier). Silencing strike can be used a number of times per day equal to half the
rogue's level.
