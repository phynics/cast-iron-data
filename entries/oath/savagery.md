+++
id = "ref/oath/savagery"
kind = "class_option"
title = "Oath against Savagery"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "savagery", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "61"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "holy-reach", level = 2 },
  { anchor = "hordebreaker", level = 11 },
]
trades = [
  { replaces = "Divine grace", feature = "divine-grace", by = ["holy-reach"] },
  { replaces = "Aura of justice", feature = "aura-of-justice", by = ["hordebreaker"] },
]
+++

Some paladins are champions of order, pledging to battle the hordes of goblinoids, orcs, hostile
barbarians, and similar savages that nip at the heels of civilization, as well as those who gnaw on
society from within, such as thieves' and assassins' guilds. More so than other paladins, those who
take this oath expect to fight many creatures at once, and develop special abilities to deal with
these numbers.

**Deities:** Abadar, Erastil, Iomedae, Torag.

## Holy Reach (Su) {#holy-reach}

At 2nd level, an oathbound paladin can expend one use of her smite evil ability to extend her
natural reach by 5 feet for 1 minute. This does not stack with the [Lunge](ref/feat/lunge) feat.
This ability replaces divine grace.

## Hordebreaker (Su) {#hordebreaker}

At 11th level, when the paladin hits an evil humanoid with an attack of opportunity, she deals an
additional 1d6 points of damage. When using holy reach, the paladin may make a number of additional
attacks of opportunity per round equal to her Charisma bonus. This increase stacks with similar
increases from other sources such as [Combat Reflexes](ref/feat/combat-reflexes). This ability
replaces aura of justice.

**Code of Conduct:** Always heed the call of a community in danger from savages. Be the first in
line to defend a settlement and the last to retreat.

**Oath Spells:** 1st—_[deathwatch](ref/spell/deathwatch)_;
2nd—_[protection from arrows](ref/spell/protection-from-arrows)_; 3rd—_[haste](ref/spell/haste)_;
4th—_[divine power](ref/spell/divine-power)_.
