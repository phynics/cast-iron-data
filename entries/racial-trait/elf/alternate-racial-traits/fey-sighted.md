+++
id = "ref/racial-trait/elf/alternate-racial-traits/fey-sighted"
kind = "racial_trait"
title = "Fey-Sighted"
source_ids = ["legacy-of-the-first-world"]
section = ["Races", "Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "4"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["elven-magic"] },
]
+++

To some elves with fey heritage, magic is a visible presence they have known all their lives. These
elves have _[detect magic](ref/spell/detect-magic)_ as a constant spell-like ability, with a caster
level equal to their character level. This racial trait replaces elven magic.
