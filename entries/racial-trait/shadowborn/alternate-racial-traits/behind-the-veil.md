+++
id = "ref/racial-trait/shadowborn/alternate-racial-traits/behind-the-veil"
kind = "racial_trait"
title = "Behind the Veil"
source_ids = ["blood-of-shadows"]
section = ["Races", "Shadowborn", "Alternate Racial Traits"]
tags = ["alternate", "dwarf", "elf", "gnome", "half elf", "half orc", "halfling"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
  { kind = "part", target = "ref/race/elf", label = "alternate" },
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "4"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["stonecunning"] },
  { race = "ref/race/elf", replaces = ["low-light-vision"] },
  { race = "ref/race/gnome", replaces = ["low-light-vision"] },
  { race = "ref/race/half-elf", replaces = ["low-light-vision"] },
  { race = "ref/race/half-orc", replaces = ["intimidating"], note = "The half-orc also gains the shadow blending racial trait of fetchlings." },
  { race = "ref/race/halfling", replaces = ["weapon-familiarity"] },
]
+++

**Race Point (RP) cost:** 1 RP

Characters with this trait slyly cover their body language and movements by acting in a shadowed or
partitioned areas. These characters gain a +2 bonus on Bluff and Sleight of Hand checks while
benefiting from concealment or cover.

Dwarves can take this trait in place of stonecunning. Elves, gnomes, and half-elves can take this
trait in place of low-light vision. Half-orcs can take this trait in place of intimidating, also
gaining the shadow blending [fetchling](ref/race/fetchling) racial trait. Halflings can take this
trait in place of weapon familiarity.
