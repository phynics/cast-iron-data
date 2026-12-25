+++
id = "ref/racial-trait/darkborn/alternate-racial-traits/darklands-guide"
kind = "racial_trait"
title = "Darklands Guide"
source_ids = ["blood-of-shadows"]
section = ["Races", "Darkborn", "Alternate Racial Traits"]
tags = ["alternate", "drow", "half elf", "tiefling"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
  { kind = "part", target = "ref/race/tiefling", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["keen-senses"] },
  { race = "ref/race/half-elf", replaces = ["keen-senses"] },
  { race = "ref/race/tiefling", replaces = ["spell-like-ability"] },
]
+++

**Race Point (RP) cost:** 2 RP

Those who brave the lightless tunnels below Golarion's surface learn to identify the dangerous
phenomena that characterize the Darklands. Characters with this trait gain a +2 bonus on initiative
checks, and on saves against traps and hazards when underground (from a lifetime of dodging accursed
pools, cave-ins, and green slime).

Drow and half-elves can take this trait in place of keen senses. Tieflings can take this trait in
place of the _[darkness](ref/spell/darkness)_ spell-like ability.
