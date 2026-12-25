+++
id = "ref/carried/advanced-race-guide/races/sulis/alternate-racial-traits/energy-strike-su"
kind = "racial_trait"
title = "Energy Strike (Su)"
source_ids = ["advanced-race-guide"]
section = ["Races", "Sulis", "Alternate Racial Traits"]
tags = ["alternate", "suli"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Sulis/Alternate Racial Traits/Energy Strike (Su)", path = "advanced_race_guide/racial_trait/suli/energy_strike_su.json" },
]
relations = [
  { kind = "part", target = "ref/race/suli", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "202"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/suli", replaces = ["elemental-assault"] },
]
+++

A suli with this racial trait has a stronger connection to one energy type than to the other three
used by sulis. Choose one energy type: acid, cold, electricity, or fire. The suli's elemental
assault ability can only deal energy damage of this type. The suli has resistance 5 to this energy
type and no racial resistance to the other three types. While her elemental assault is active, the
suli gains an additional ability based on the chosen energy type.

> _Earthfoot (acid):_ Whenever the suli moves through difficult terrain related to earth and stone
> (rubble, mud, sand, and so on), she may move through 5 feet of that difficult terrain each round
> as if it were normal terrain. This allows the suli to take a 5-foot step into that difficult
> terrain. Other kinds of difficult terrain (ice, caltrops, foliage, and so on) affect the suli
> normally.
>
> _Firehand (fire)_: Instead of adding damage to a melee attack, the suli may hurl a piece of her
> arm-flames as if it were a thrown weapon. The suli makes a ranged touch attack; if the attack
> hits, the target takes 1d6 points of fire damage. The flames have a range increment of 10 feet.
>
> _Icewalk (cold)_: The suli can walk on water-based liquids as if using
> _[water walk](ref/spell/water-walk)_, except instead of hovering above the surface, she creates a
> temporary layer of ice that supports her and immediately melts once she moves away from it. This
> ice is not slippery to the suli and does not affect her balance or speed, though other ice affects
> her normally. Other creatures cannot travel on this ice, but the suli may carry a creature while
> moving.
>
> _Shockshield (electricity)_: Once per round as an immediate action, the suli can shock a creature
> that touches or attacks her with a natural attack, unarmed strike, or metal melee weapon, dealing
> 1d6 points of electricity damage to the creature.

This racial trait otherwise works like and replaces elemental assault.
