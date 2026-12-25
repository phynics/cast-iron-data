+++
id = "ref/racial-trait/drow/alternate-racial-traits/psychic-sensitivity"
kind = "racial_trait"
title = "Psychic Sensitivity"
source_ids = ["blood-of-shadows"]
section = ["Races", "Drow or Half-Elf", "Alternate Racial Traits"]
tags = ["alternate", "drow", "half elf"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "15"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["drow-immunities", "keen-senses"] },
  { race = "ref/race/half-elf", replaces = ["elven-immunities", "keen-senses"] },
]
+++

The Darklands is full of strange energies, and the drow or half-drow who live there practice bloody
rituals in exchange for favor and power. Drow or half-elves with this trait gain the
[Psychic Sensitivity](ref/feat/psychic-sensitivity) feat, gaining access to occult skill unlocks
normally only available to psychic spellcasters. This racial trait replaces keen senses for drow and
half-elves and drow immunities for drow or elven immunities for half-elves.
