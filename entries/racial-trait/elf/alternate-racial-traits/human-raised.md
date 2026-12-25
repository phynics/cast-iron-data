+++
id = "ref/racial-trait/elf/alternate-racial-traits/human-raised"
kind = "racial_trait"
title = "Human-Raised"
source_ids = ["inner-sea-races"]
section = ["Races", "Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "211"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["elven-magic", "weapon-familiarity"] },
]
+++

Forlorn—elves raised outside of elven communities—are accustomed to other races' brevity of life.
Although they lose the opportunity to train in traditional elven arts, these elves pick up a bit of
their adoptive parents' skills. They gain [Skill Focus](ref/feat/skill-focus) as a bonus feat. This
racial trait replaces elven magic and weapon familiarity.
