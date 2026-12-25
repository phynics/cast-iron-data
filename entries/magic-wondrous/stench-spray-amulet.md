+++
id = "ref/magic-wondrous/stench-spray-amulet"
kind = "item"
title = "Stench Spray Amulet"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "stench_spray_amulet", path = "json/magic_wondrous_neck.json" },
]
access = [
  { who = "ref/monster/troglodyte", strength = "common" },
]
[[sources]]
publication = "monster-codex"
page = "213"

[fields]
kind = "item"
category = "Wondrous Items"
price = "1,600 gp"
weight = "-"
slot = "neck"
aura = "faint conjuration"
caster_level = "3rd"
+++

::: statblock
Aura: faint conjuration
CL: 3rd
Slot: neck
Price: 1,600 gp
Weight: -
:::

This fetish of bone, shed reptilian skin, and small stones can be worn around the neck to convert a
creature's stench into a breath weapon. It has no benefits for a creature that doesn't have the
[stench](ref/umr/stench) special ability. While a creature wears this amulet, its stench aura is
suppressed. Once per hour as a standard action, the creature can spray a brown slime from its mouth
in a 30-foot cone. Any creature hit by the slime must succeed at a Fortitude saving throw or become
[sickened](ref/misc/sickened) for the same duration. The save DC and duration are the same as those
of the wearer's stench aura.

Furthermore, the floor in the cone becomes coated in the slick slime for 1 minute. This has the same
effects as coating a solid surface with a _[grease](ref/spell/grease)_ spell (DC 11), but doesn't
require creatures to attempt saving throws if they're in the area when the cone is created - only if
they move through the area.

### Construction

::: statblock
Requirements: [Craft Wondrous Item](ref/feat/craft-wondrous-item), [grease](ref/spell/grease)
Cost: 800 gp
:::
