+++
id = "ref/racial-trait/elf/alternate-racial-traits/creepy"
kind = "racial_trait"
title = "Creepy"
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

For some elves, their long, slender limbs and large pupils evoke not attraction, but unease in other
humanoids. Non-elf humanoids take a -1 penalty on saving throws against spells these elves cast that
cause confusion or fear. In addition, elves with this trait gain a +2 racial bonus on Intimidate
checks to demoralize. This racial trait replaces elven magic.
