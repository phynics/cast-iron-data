+++
id = "ref/racial-trait/vine-leshy/alternate-racial-traits/poisonous"
kind = "racial_trait"
title = "Poisonous"
source_ids = ["ultimate-wilderness"]
section = ["Races", "Vine Leshys", "Alternate Racial Traits"]
tags = ["alternate", "vine leshy"]
relations = [
  { kind = "part", target = "ref/race/vine-leshy", label = "alternate" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "21"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/vine-leshy", replaces = ["change-shape", "plantspeech"] },
]
+++

Vine leshys made from poison ivy vines carry natural poison in their bodies. As a swift action, the
leshy can imbue its vines with this irritating substance. The next time the leshy hits a creature
with an unarmed strike, the creature is affected by the following poison.

**Vine Leshy Toxin:** Unarmed strike—injury; _save_ Fort DC 10 + half the vine leshy's Hit Dice +
the leshy's Constitution modifier; _frequency_ 1/round for 6 rounds; _effect_ sickened for 1 round;
_cure_ 1 save.

The leshy can use this ability a number of times per day equal to its Constitution modifier (minimum
1). A vine leshy is immune to its own poison, but not to those of other vine leshys.

This replaces plantspeech and change shape.
