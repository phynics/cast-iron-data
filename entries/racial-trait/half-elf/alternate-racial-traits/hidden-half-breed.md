+++
id = "ref/racial-trait/half-elf/alternate-racial-traits/hidden-half-breed"
kind = "racial_trait"
title = "Hidden Half-Breed"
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
  { race = "ref/race/half-elf", changes = ["languages"], gives = { bonus_languages = ["Abyssal", "Aklo", "Aquan", "Common", "Draconic", "Gnome", "Goblin", "Sakvroth"] } },
]
+++

In benign communities, half-elves endure assumptions and bigotry based on ignorance and suspicion.
In drow society, public knowledge of one's mixed ancestry can mean a cruel death. Half-elves with
this trait gain a +2 bonus on Bluff and Disguise checks to pass as full-blooded drow, elves, or
humans. This racial trait replaces the ability to choose any language as a bonus language, instead
limiting the character to the bonus languages offered to drow.
