+++
id = "ref/spell/holy-word/mythic"
kind = "rule"
title = "Holy Word, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/holy-word", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "98"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Nongood who fail: -4 attacks and saves, -5 SR. Add your tier to CL vs. non-mythic.", written = true }
+++

When determining the spell's effect on non-mythic creatures, add your tier to your caster level.
Nongood creatures that fail their saves also take a -4 penalty on attack rolls and saving throws,
and their [spell resistance](ref/rule/spell-resistance) decreases by 5 for as long as the spell's
other effects last.
