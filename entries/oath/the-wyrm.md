+++
id = "ref/oath/the-wyrm"
kind = "class_option"
title = "Oath against the Wyrm"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "the_wyrm", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "62"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "breath-evasion", level = 4 },
  { anchor = "divine-bond" },
  { anchor = "dragon-slaying-strike", level = 20 },
]
trades = [
  { replaces = "Channel positive energy", feature = "channel-positive-energy", by = ["breath-evasion"] },
  { replaces = "Divine bond", feature = "divine-bond", by = ["divine-bond"] },
  { replaces = "Holy champion", feature = "holy-champion", by = ["dragon-slaying-strike"] },
]
+++

Few dragons see the smaller races of the world as their equals—to most, humanoids are either food or
an annoyance. Some paladins swear to protect others against the predation of dragonkind. Some
include dragon-blooded creatures (such as half-dragons or even sorcerers with the draconic
bloodline) in their oath and team up with [inquisitors](ref/class/inquisitor) to root out those
whose ancestry carries the taint of dragon magic. Many paladins with this oath are thrill-seekers
for the cause of good, channeling their divine power in ways that allow them to take on their
powerful foes head on.

**Deities:** Abadar, Iomedae, Torag.

## Breath Evasion (Su) {#breath-evasion}

At 4th level, a paladin with this oath gains [evasion](ref/ability/evasion), but only against the
breath weapons of creatures with the dragon type. This ability replaces channel positive energy.

## Divine Bond (Sp) {#divine-bond}

This works like the paladin's normal divine bond ability, except as follows. If the paladin's bond
is with a weapon, she cannot use that ability to add the _brilliant energy_, _disruption_, or
_merciful weapon_ properties, but she can add the _[bane](ref/magic-enh/bane)_ weapon property (but
only against dragons). If the paladin's bond is with her steed, the steed gains the paladin's
aura-based immunities and her aura does not affect allies. This replaces the standard divine bond
ability.

## Dragon-Slaying Strike (Su) {#dragon-slaying-strike}

At 20th level, an oathbound paladin becomes a conduit of holy power. Her DR increases to 10/evil.
Whenever she uses smite evil and successfully strikes a dragon, the dragon is also subject to a
single-target _[holy word](ref/spell/holy-word)_, using her paladin level + 10 as the caster level.
After the banishment effect and the damage from the attack are resolved, the smite immediately ends.
In addition, whenever she uses lay on hands to heal a creature, she heals the maximum possible
amount. This ability replaces holy champion.

**Code of Conduct:** Slay evil dragons, as well as other dangerous dragons whether or not they are
evil. Prevent the bloodlines of other creatures from being corrupted with draconic power. Protect
the innocent against the predation of dragons.

**Oath Spells:** 1st—_[enlarge person](ref/spell/enlarge-person)_;
2nd—_[bear's endurance](ref/spell/bears-endurance)_; 3rd—_[fly](ref/spell/fly)_;
4th—_[stoneskin](ref/spell/stoneskin)_.
