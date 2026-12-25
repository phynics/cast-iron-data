+++
id = "ref/racial-trait/half-elf/alternate-racial-traits/spell-resistance"
kind = "racial_trait"
title = "Spell Resistance"
source_ids = ["blood-of-shadows"]
section = ["Races", "Drow or Half-Elf", "Alternate Racial Traits"]
tags = ["alternate", "half elf"]
relations = [
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "15"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-elf", replaces = ["adaptability", "keen-senses"] },
]
+++

Some drow-blooded half-elves share the drow resistance to magic. A half-elf with this racial trait
gains spell resistance equal to 6 + her character level. This racial trait replaces adaptability and
keen senses.
