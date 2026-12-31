+++
id = "ref/arc-ranger/freebooter"
kind = "archetype"
title = "Freebooter"
aon = "ArchetypeDisplay.aspx?FixedName=Ranger%20Freebooter"
source_ids = ["pirates-of-the-inner-sea"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "freebooter", path = "json/archetypes_ranger.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/ranger" },
]
[[sources]]
publication = "pirates-of-the-inner-sea"
page = "23"

[fields]
kind = "archetype"
features = [
  { anchor = "freebooter-s-bane", level = 1 },
  { anchor = "freebooter-s-bond", level = 4 },
  { anchor = "fast-swimmer", level = 7 },
]
trades = [
  { replaces = "favored enemy", feature = "favored-enemy", by = ["freebooter-s-bane"] },
  { replaces = "hunter's bond", feature = "hunter-s-bond", by = ["freebooter-s-bond"] },
  { replaces = "woodland stride", feature = "woodland-stride", by = ["fast-swimmer"] },
]
+++

A freebooter is a natural leader, a pirate who works well with a variety of people and in a variety
of roles. Her specialized combat tactics help organize and direct a crew, and freebooters' talents
are in high demand. Most freebooters work as independent agents. A freebooter signs on with a crew
when she feels the urge to travel, and often moves to a new ship when her contract ends.

## Freebooter's Bane (Ex) {#freebooter-s-bane}

At 1st level, the freebooter can, as a move action, indicate an enemy in combat and rally her allies
to focus on that target. The freebooter and her allies gain a +1 bonus on weapon attack and damage
rolls against the target. This ability applies only to allies who can see or hear the freebooter and
who are within 30 feet of the freebooter at the time she activates this ability. At 5th level and
every 5 levels thereafter (10th, 15th, and 20th level), the bonus increases by 1.

The freebooter's bane lasts until the target dies or the freebooter selects a new target. This
ability replaces favored enemy. A freebooter's quarry must be the target of her freebooter's bane,
rather than a favored enemy.

## Freebooter's Bond (Ex) {#freebooter-s-bond}

At 4th level, a freebooter forms a bond with her crewmates. This bond allows her to spend a move
action to grant her allies extra combat prowess when they work as a team. All allies within 30 feet
who can see or hear the freebooter gain an additional +2 bonus on attack rolls when
[flanking](ref/rule/flanking) with the freebooter or with another ally affected by this ability.
This ability replaces hunter's bond.

## Fast Swimmer (Ex) {#fast-swimmer}

Starting at 7th level, a freebooter may swim half her speed as a move action or her normal speed as
a full-round action with a successful Swim check. The freebooter gains a +2 bonus on Swim checks.
This ability replaces woodland stride.
