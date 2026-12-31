+++
id = "ref/carried/bestiary/monsters/dragon/chromatic/black/dragon/chromatic/black"
kind = "creature"
title = "Dragon, Chromatic, Black"
source_ids = ["bestiary"]
section = ["Monsters", "Dragon", "Chromatic", "Black", "Dragon", "Chromatic"]
tags = ["tiny"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Bestiary/Monsters/Dragon/Chromatic/Black/Dragon/Chromatic/Black", path = "bestiary/creature/dragon_chromatic_black.json" },
]

[fields]
kind = "creature"
creature_type = "dragon"
subtypes = ["water"]
size = "tiny"
alignment = "chaotic evil"
abilities = ["11", "16", "13", "8", "11", "8"]
family_page = true
+++

_Hissing green acid drips from the fanged maw of this black-scaled, horned dragon._

::: statblock
Base CR: 3
Size: tiny
Alignment: chaotic evil
Type: dragon (water)
Hit Dice: 4d12
Speed: 60 ft., swim 60 ft.
Ability Scores: Str 11, Dex 16, Con 13, Int 8, Wis 11, Cha 8
Environment: warm marshes
Organization: solitary
Treasure: triple
Natural Armor: +3
Breath Weapon: line, 2d6 acid
:::

## Special Abilities {#special-abilities}

### Acid Pool {#acid-pool}

::: statblock
Ability Type: Supernatural
:::

An ancient or older black dragon can use its breath weapon to create an acid pool as a standard
action. This acid pool has a radius of 5 feet per age category of the dragon. When an acid pool is
created, anyone inside its area takes an amount of damage equal to the dragon's breath weapon
(Reflex half). Any creature that starts its turn touching this pool takes damage, but can make a
Reflex save for half. Each round, the total damage dice of the pool is halved until the result would
be less than 1d6. The acid pool floats on water, and deals damage to anything on the surface.

### Acidic Bite {#acidic-bite}

::: statblock
Ability Type: Supernatural
:::

At old age, a black dragon's bite deals an additional 2d6 points of acid damage. An ancient dragon's
damage increases to 4d6, and a great wyrm's to 6d6.

### Charm Reptiles {#charm-reptiles}

::: statblock
Ability Type: Spell-Like
:::

A great wyrm black dragon can use this ability three times per day. It works as a mass charm monster
spell that affects only reptilian animals. This ability is the equivalent of an 8th-level spell.

### Corrupt Water {#corrupt-water}

::: statblock
Ability Type: Spell-Like
:::

Once per day an adult or older black dragon can stagnate 10 cubic feet of still water, making it
foul and unable to support water-breathing life. The ability spoils liquids containing water.
Liquid-based magic items (such as potions) and items in a creature's possession must succeed on a
Will save (DC equal to the dragon's frightful presence) or become ruined. This ability is the
equivalent of a 1st-level spell. Its range is equal to that of the dragon's frightful presence.

### Speak with Reptiles {#speak-with-reptiles}

::: statblock
Ability Type: Spell-Like
:::

A young or older black dragon gains the constant [spell-like ability](ref/umr/spell-like-abilities)
to speak with reptiles. This functions as speak with animals, but only with reptilian animals.

### Spell-Like Abilities {#spell-like-abilities}

::: statblock
Ability Type: Spell-Like
:::

A black dragon gains the following [spell-like abilities](ref/umr/spell-like-abilities), usable at
will upon reaching the listed age category. Juvenile—darkness (radius 10 feet per age category);
Old—plant growth; Ancient—insect plague.

### Swamp Stride {#swamp-stride}

::: statblock
Ability Type: Extraordinary
:::

A very young or older black dragon can move through bogs and quicksand without penalty at its normal
speed.

### Water Breathing {#water-breathing}

::: statblock
Ability Type: Extraordinary
:::

A black dragon can breathe underwater indefinitely and can freely use its breath weapon, spells, and
other abilities while submerged.

## Age Category {#age-category}

|Age Category|Special Abilities|Caster Level|
| --- | --- | --- |
|Wyrmling|Immunity to acid, water breathing|—|
|Very young|Swamp stride|—|
|Young|Speak with reptiles|—|
|Juvenile|_[Darkness](ref/spell/darkness)_|—|
|Young adult|DR 5/magic, [spell resistance](ref/rule/spell-resistance)|1st|
|Adult|Corrupt water, frightful presence|3rd|
|Mature adult|DR 10/magic|5th|
|Old|Acidic bite, _[plant growth](ref/spell/plant-growth)_|7th|
|Very old|DR 15/magic|9th|
|Ancient|Acid pool, _[insect plague](ref/spell/insect-plague)_|11th|
|Wyrm|DR 20/magic|13th|
|Great wyrm|Charm reptiles|15th|
