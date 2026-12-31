+++
id = "ref/carried/bestiary/monsters/dragon/chromatic/white/dragon/chromatic/white"
kind = "creature"
title = "Dragon, Chromatic, White"
source_ids = ["bestiary"]
section = ["Monsters", "Dragon", "Chromatic", "White", "Dragon", "Chromatic"]
tags = ["tiny"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Bestiary/Monsters/Dragon/Chromatic/White/Dragon/Chromatic/White", path = "bestiary/creature/dragon_chromatic_white.json" },
]

[fields]
kind = "creature"
creature_type = "dragon"
subtypes = ["cold"]
size = "tiny"
alignment = "chaotic evil"
abilities = ["11", "16", "13", "6", "9", "6"]
family_page = true
+++

_This dragon's scales are a frosty white. Its head is crowned with slender horns, with a thin
membrane stretched between them._

::: statblock
Base CR: 2
Size: tiny
Alignment: chaotic evil
Type: dragon (cold)
Hit Dice: 3d12
Speed: 60 ft., burrow 30 ft., swim 60 ft.
Ability Scores: Str 11, Dex 16, Con 13, Int 6, Wis 9, Cha 6
Environment: cold mountains
Organization: solitary
Treasure: triple
Natural Armor: +2
Breath Weapon: cone, 2d4 cold
:::

## Special Abilities {#special-abilities}

### Blizzard {#blizzard}

::: statblock
Ability Type: Supernatural
:::

An ancient white dragon can use its breath weapon to create a blizzard in the area around it as a
standard action. This creates heavy snow conditions in a 50-foot radius for 1 minute, centered on
the dragon. This snow slows movement (4 squares of movement per square entered) and limits vision as
fog does.

### Cold Aura {#cold-aura}

::: statblock
Ability Type: Supernatural
:::

An adult white dragon radiates an aura of cold. All creatures within 5 feet of the dragon take 1d6
points of cold damage at the beginning of the dragon's turn. An old dragon's aura extends to 10
feet. An ancient dragon's damage increases to 2d6.

### Freezing Fog {#freezing-fog}

::: statblock
Ability Type: Spell-Like
:::

An old white dragon can use this ability three times per day. It is similar to an acid fog spell but
deals cold damage instead of acid damage. It also causes a rime of slippery ice to form on any
surface the fog touches, creating the effect of a grease spell. The dragon is immune to the grease
effect because of its icewalking ability. This ability is the equivalent of a 6th-level spell.

### Ice Shape {#ice-shape}

::: statblock
Ability Type: Supernatural
:::

A young white dragon can shape ice and snow at will. This ability functions as stone shape, but only
targeting ice and snow, not stone. A white dragon's caster level for this effect is equal to its Hit
Dice.

### Ice Tomb {#ice-tomb}

::: statblock
Ability Type: Spell-Like
:::

A great wyrm can, as a standard action, cause a creature to sink into ice. This works as
imprisonment, but only while the target is touching an icy surface. A white dragon can use this
ability once per day (CL equals dragon's HD). Targets entombed by this ability can be freed by
casting freedom or by physically freeing the creature from the ice
([Hardness](ref/rule/breaking-things#sec-smashing-an-object) 0, 360 hit points). The save DC is
Charisma-based.

### Icewalking {#icewalking}

::: statblock
Ability Type: Extraordinary
:::

This ability works like the spider climb spell, but the surfaces the dragon climbs must be icy. The
dragon can move across icy surfaces without penalty and does not need to make Acrobatics checks to
run or charge on ice.

### Snow Vision {#snow-vision}

::: statblock
Ability Type: Extraordinary
:::

A very young white dragon learns to see perfectly well in snowy conditions. A white dragon does not
suffer any penalties to Perception checks while in snow.

### Spell-Like Abilities {#spell-like-abilities}

::: statblock
Ability Type: Spell-Like
:::

A white dragon gains the following [spell-like abilities](ref/umr/spell-like-abilities) usable at
will upon reaching the listed age category. Juvenile—fog cloud; Young adult—gust of wind;
Ancient—wall of ice; Great wyrm—control weather.

## Age Category {#age-category}

|Age Category|Special Abilities|Caster Level|
| --- | --- | --- |
|Wyrmling|Icewalking, cold subtype|—|
|Very young|Snow vision|—|
|Young|Ice shape|—|
|Juvenile|_[Fog cloud](ref/spell/fog-cloud)_|—|
|Young adult|DR 5/magic, [spell resistance](ref/rule/spell-resistance), _[gust of wind](ref/spell/gust-of-wind)_|—|
|Adult|Cold aura, frightful presence|1st|
|Mature adult|DR 10/magic|3rd|
|Old|Freezing fog|5th|
|Very old|DR 15/magic|7th|
|Ancient|Blizzard, _[wall of ice](ref/spell/wall-of-ice)_|9th|
|Wyrm|DR 20/magic|11th|
|Great wyrm|Ice tomb, _[control weather](ref/spell/control-weather)_|13th|
