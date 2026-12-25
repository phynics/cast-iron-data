+++
id = "ref/spell/dictum/mythic"
kind = "rule"
title = "Dictum, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/dictum", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "91"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Nonlawful who fail: -4 attacks and saves, -5 SR. Add your tier to CL vs. non-mythic.", written = true }
+++

When determining the spell's effect on non-mythic creatures, add your tier to your caster level.
Nonlawful creatures that fail their saves against the spell also take a -4 penalty on attack rolls
and saving throws, and their [spell resistance](ref/rule/spell-resistance) decreases by 5 for as
long as the spell's other effects last.
