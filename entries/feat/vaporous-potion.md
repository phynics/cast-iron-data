+++
id = "ref/feat/vaporous-potion"
kind = "feat"
title = "Vaporous Potion"
aon = "FeatDisplay.aspx?ItemName=Vaporous%20Potion"
source_ids = ["potions-and-poisons"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vaporous_potion", path = "json/feat17.json" },
]
[[sources]]
publication = "potions-and-poisons"
page = "17"

[fields]
kind = "feat"
prerequisites = "Brew Potion."
prerequisite_feats = ["ref/feat/brew-potion"]
benefit = "When you brew a potion, you can brew it in such a way that when exposed suddenly to air and force, it diffuses into a cloud of vapor that can be inhaled. The potion can still be consumed normally, but it can also be delivered by throwing it at another creature as a splash weapon. The potion vial has a range increment of 10 feet and is considered an improvised weapon. On impact, the vial breaks and a cloud of barely visible potion vapor fills the square it lands in (this vapor does not obscure normal sight in any way). If a creature is in that square, it gains the benefits of the potion immediately as though it had imbibed the potion."
+++

You know how to brew potions that can be delivered as a gaseous cloud.\
**Prerequisites:** [Brew Potion](ref/feat/brew-potion).\
**Benefit:** When you brew a potion, you can brew it in such a way that when exposed suddenly to air
and force, it diffuses into a cloud of vapor that can be inhaled. The potion can still be consumed
normally, but it can also be delivered by throwing it at another creature as a
[splash weapon](ref/rule/throw-splash-weapon). The potion vial has a range increment of 10 feet and
is considered an [improvised weapon](ref/misc/improvised-weapons). On impact, the vial breaks and a
cloud of barely visible potion vapor fills the square it lands in (this vapor does not obscure
normal sight in any way). If a creature is in that square, it gains the benefits of the potion
immediately as though it had imbibed the potion.

Otherwise, the vapor persists for 1d3+1 rounds in only that square before dissipating, and the first
creature to enter the square before the vapor dissipates gains the potion's benefits. A creature
entering the vapor's space can hold its breath to refrain from inhaling the potion. No more than one
creature can benefit from a potion's vapor, and if more than one creature is in the potion's space
after it is thrown, the potion is wasted and has no effect. The thrown potion deals no damage to
creatures or objects it hits. A spell brewed into a potion this way does not use up a higher-level
spell slot than the spell's actual level.

### Versatile Brewing

The above feat allows potion brewers to concoct unusual variations in their potions, altering the
potions' effects in strange and useful ways. This feat functions similarly to metamagic feats,
though it affects the creation of potions instead of the normal casting of spells. Level limits for
potions apply to their level after the application of any relevant metamagic feats (if the feat
affects the component spell's level).

Other versatile brewing feats: [Delayed Potion](ref/feat/delayed-potion),
[Healing Potion](ref/feat/healing-potion), [Lengthy Potion](ref/feat/lengthy-potion).
