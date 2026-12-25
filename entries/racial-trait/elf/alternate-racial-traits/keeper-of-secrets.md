+++
id = "ref/racial-trait/elf/alternate-racial-traits/keeper-of-secrets"
kind = "racial_trait"
title = "Keeper of Secrets"
source_ids = ["horror-adventures"]
section = ["Races", "Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "38"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["elven-magic"] },
]
+++

Some elves seek to protect younger races from dangerous lore. The save DCs of enchantment spells
they cast against humanoids increase by 1 and they receive a +2 racial bonus on Bluff and
Linguistics checks to omit or cover up facts. This racial trait replaces elven magic.
