+++
id = "ref/racial-trait/elf/alternate-racial-traits/overwhelming-magic"
kind = "racial_trait"
title = "Overwhelming Magic"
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

Some elves obsess over the fundamentals of magic, training for decades to add layers of potent
spellwork before they ever begin practicing true spells. This builds a foundation that makes their
magic increasingly difficult to resist. These elves gain [Spell Focus](ref/feat/spell-focus) as a
bonus feat. This racial trait replaces elven magic and weapon familiarity.
