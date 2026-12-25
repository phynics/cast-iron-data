+++
id = "ref/racial-trait/vine-leshy/alternate-racial-traits/seasoned-spirit"
kind = "racial_trait"
title = "Seasoned Spirit"
source_ids = ["wilderness-origins"]
section = ["Races", "Vine Leshys", "Alternate Racial Traits"]
tags = ["alternate", "vine leshy"]
relations = [
  { kind = "part", target = "ref/race/vine-leshy", label = "alternate" },
]
[[sources]]
publication = "wilderness-origins"
page = "14"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/vine-leshy", replaces = ["unassuming-foliage", "climber"], changes = ["plantspeech"] },
]
+++

Long-lived vine leshys are less flexible, but they have established stronger bonds with the natural
world. These leshys can spend an hour in concentration to cast
_[speak with plants](ref/spell/speak-with-plants)_ as a spell-like ability with a caster level equal
to their character level.

This alters plantspeech and replaces climber and unassuming foliage.
