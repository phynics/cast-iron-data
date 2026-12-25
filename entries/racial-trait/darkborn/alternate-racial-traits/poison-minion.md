+++
id = "ref/racial-trait/darkborn/alternate-racial-traits/poison-minion"
kind = "racial_trait"
title = "Poison Minion"
source_ids = ["blood-of-shadows"]
section = ["Races", "Darkborn", "Alternate Racial Traits"]
tags = ["alternate", "drow", "dwarf", "elf", "gnome", "half elf", "half orc", "human", "wayang"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
  { kind = "part", target = "ref/race/elf", label = "alternate" },
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
  { kind = "part", target = "ref/race/human", label = "alternate" },
  { kind = "part", target = "ref/race/wayang", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["drow-immunities", "spell-resistance", "light-blindness", "weapon-familiarity"] },
  { race = "ref/race/dwarf", replaces = ["defensive-training", "hardy"] },
  { race = "ref/race/elf", replaces = ["elven-magic", "weapon-familiarity"] },
  { race = "ref/race/gnome", replaces = ["defensive-training", "gnome-magic", "illusion-resistance"] },
  { race = "ref/race/half-elf", replaces = ["elven-immunities", "keen-senses"] },
  { race = "ref/race/half-orc", replaces = ["orc-ferocity", "weapon-familiarity"] },
  { race = "ref/race/human", replaces = ["skilled"] },
  { race = "ref/race/wayang", replaces = ["light-and-dark", "lurker", "shadow-resistance"] },
]
+++

**Race Point (RP) cost:** 4 RP

Drow sometimes augment their slaves and frontline warriors by making them toxic, causing their
bodies to internally produce mawbane poison (see below). The resulting poisonous creature makes a
potent weapon in the effort to discourage neighboring monsters. Any creature that hits such a
character with a bite attack is immediately exposed to its poison. The save DC for this poison is
equal to 10 + 1/2 the character's Hit Dice + the character's Constitution modifier.

**Mawbane Poison**—ingested; _save_ Fortitude as above; _frequency_ 1/round for 4 rounds; _effect_
1d2 Constitution damage; _cure_ 1 save.

Dwarves can take this trait in place of defensive training and hardy. Elves can take this trait in
place of elven magic and weapon familiarity. Gnomes can take this trait in place of defensive
training, gnome magic, and illusion resistance. Half-elves can take this trait in place of elven
immunities and keen senses. Half-orcs can take this trait in place of orc ferocity and weapon
familiarity. Humans can take this trait in place of skilled. Halfling physiology prevents them from
taking this trait. Drow can take this trait in place of drow immunities, light blindness, spell
resistance, and weapon familiarity. Wayangs can take this trait in place of light and dark, lurker,
and shadow resistance.
