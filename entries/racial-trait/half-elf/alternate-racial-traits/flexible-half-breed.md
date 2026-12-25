+++
id = "ref/racial-trait/half-elf/alternate-racial-traits/flexible-half-breed"
kind = "racial_trait"
title = "Flexible Half-Breed"
source_ids = ["blood-of-shadows"]
section = ["Races", "Drow or Half-Elf", "Alternate Racial Traits"]
tags = ["alternate", "half elf"]
relations = [
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "14"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-elf", replaces = ["multitalented"] },
]
+++

Once per day, half-elves with this trait can use _[alter self](ref/spell/alter-self)_ as a
spell-like ability to appear as humans, drow, or elves. The half-elf can change the race of this
form each time she uses this ability, but the specific form for each race is static. She gains a +10
bonus to Disguise checks to appear as a member of the chosen race. The caster level for this ability
is equal to the character's Hit Dice. This racial trait replaces multitalented.
