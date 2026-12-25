+++
id = "ref/racial-trait/drow/alternate-racial-traits/shade-magic"
kind = "racial_trait"
title = "Shade Magic"
source_ids = ["blood-of-shadows"]
section = ["Races", "Drow or Half-Elf", "Alternate Racial Traits"]
tags = ["alternate", "drow"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "15"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["spell-like-abilities"] },
]
+++

Drow with this trait can cast _[cloak of shade](ref/spell/cloak-of-shade)_,
_[dust of twilight](ref/spell/dust-of-twilight)_, and _[ghost sound](ref/spell/ghost-sound)_ as
spell-like abilities each once per day. This racial trait replaces a drow's normal spell-like
abilities.
