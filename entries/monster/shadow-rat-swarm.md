+++
id = "ref/monster/shadow-rat-swarm"
kind = "creature"
title = "Shadow Rat Swarm"
source_ids = ["pathfinder-91-battle-of-bloodmarch-hills", "tome-of-horrors-complete-pf"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shadow_rat_swarm", path = "json/monsters09.json" },
]
[[sources]]
publication = "pathfinder-91-battle-of-bloodmarch-hills"
page = "52"
[[sources]]
publication = "tome-of-horrors-complete-pf"
page = "586"

[fields]
kind = "creature"
cr = "4"
creature_type = "undead"
subtypes = ["swarm"]
size = "tiny"
alignment = "neutral evil"
ac = "14/14/12"
hp = "39~6d8+12"
fortitude = "+4"
reflex = "+6"
will = "+6"
melee = "swarm (2d6 plus 1d4 Strength damage and disease)"
special_attacks = "distraction (DC 15)"
abilities = ["6", "15", "-", "2", "12", "15"]
+++

_A squirming and squeaky mass of rats with rotting flesh, torn and matted fur, and reddish blazing
eyes moves toward you. Their semi-translucent skin shows discolored bones and muscle._

::: statblock
Challenge rating: 4
Initiative: +6
Alignment: Neutral evil
Perception: +10
Senses: Darkvision 60 ft., Scent
Subtype: Swarm
Size: tiny
Type: undead
Experience points: 1,200
:::

### Defense

::: statblock
Armor class: 14
Touch: 14
Flat-footed: 12
AC modifiers: +2 Dex, +2 size
Hit points: 39 (6d8+12)
Fort: +4
Ref: +6
Will: +6
Defensive abilities: half damage from piercing and slashing, incorporeal form, shadow blend, swarm traits
Immune: [undead traits](ref/umr/undead-traits)
:::

### Offense

::: statblock
Speed: 40 ft., climb 15 ft.
Spec Att: distraction (DC 15)
Melee: swarm (2d6 plus 1d4 [Strength damage](ref/rule/ability-damage-drain) and disease)
Reach: 0
Space: 10
:::

### Statistics

::: statblock
Ability scores: Str 6, Dex 15, Con -, Int 2, Wis 12, Cha 15
Base attack bonus: +4
Combat maneuver bonus: -
Combat maneuver defense: -
Feats: Improved Initiative, Lightning Reflexes, Skill Focus (Perception)
Skills: Climb +10, Perception +10, Stealth +20
Racial Modifiers: +4 Stealth; uses Dex to modify Climb
:::

### Ecology

::: statblock
Environment: underground
Organization: solitary, pack (2-4 swarms), or nest (5-8 swarms)
Treasure: None
:::

### Special Abilities

**Disease (Su)** [Filth fever](ref/disease/filth-fever): Swarm-injury; save Fort DC 15; onset 1d3
days; frequency 1/day; effect 1d3 Dex damage and 1d3 Con damage; cure 2 consecutive saves.

**Incorporeal Form (Su)** As the [shadow rat](ref/monster/shadow-rat), except AC 16, touch 16,
flat-footed 14 (+2 deflection, +2 Dex, +2 size)

**Shadow Blend (Su)** See shadow rat.

**Strength Damage (Su)** See shadow rat.

### Description

Shadow rats are essentially undead rats that can assume an incorporeal form. Other than their
semi-translucent form, they resemble their earthly counterparts in all respects. A shadow rat swarm
is simply a massive number of shadow rats that have cluttered or banded together for survival or
food.

Shadow rat swarms can be found just about anywhere, but are most commonly encountered near
graveyards, ruined temples, and haunted sewers.
