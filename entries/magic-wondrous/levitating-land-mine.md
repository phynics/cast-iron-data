+++
id = "ref/magic-wondrous/levitating-land-mine"
kind = "item"
title = "Levitating Land Mine"
source_ids = ["kobolds-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "levitating_land_mine", path = "json/magic_wondrous_slotless04.json" },
]
access = [
  { who = "ref/race/kobold", strength = "common" },
]
[[sources]]
publication = "kobolds-of-golarion"
page = "31"

[fields]
kind = "item"
category = "Wondrous Items"
price = "750 gp"
weight = "3 lbs."
slot = "none"
aura = "faint transmutation"
caster_level = "5th"
+++

::: statblock
Aura: faint transmutation
CL: 5th
Slot: none
Price: 750 gp
Weight: 3 lbs.
:::

Once the command word is spoken, this steel disc burrows 3 inches into the ground. To find it, a
character with the [trapfinding](ref/ability/trapfinding) ability must succeed at a DC 25
[Perception](ref/skill/perception) check. Planting the mine is a full-round action that provokes
attacks of opportunity.

Once the mine is set, any creature that steps into its square must succeed at a DC 14 Will save or
the mine levitates the creature 5 inches above the ground. A levitated creature can attack but not
move, is denied its Dexterity bonus to AC, and takes a -4 penalty to CMD against
[bull rush](ref/rule/bull-rush), [drag](ref/rule/drag), and [reposition](ref/rule/reposition) combat
maneuvers. Flying creatures are immune. The creature can attempt a new save each round to end the
effect. The effect ends after 5 rounds, with a successful DC 25
[Disable Device](ref/skill/disable-device) check, or with a successful saving throw. The land mine
is destroyed when the effect ends.

### Construction

::: statblock
Requirements: [Craft Wondrous Item](ref/feat/craft-wondrous-item), [hostile levitation](ref/spell/hostile-levitation), [snare](ref/spell/snare)
Cost: 375 gp
:::
