+++
id = "ref/spell/shield-other/mythic"
kind = "rule"
title = "Shield Other, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/shield-other", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "108"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Long range; your shared damage drops by your tier. Your surge boosts ally's save too.", written = true }
+++

Increase the range to long (400 feet + 40 feet per caster level). Subtract your tier from any damage
transmitted to you through the mystical connection before applying the damage (minimum 1 hp of
damage). When you use your surge ability to modify a saving throw against an effect that also
affects your linked ally, the ally also applies your surge bonus die result to the ally's saving
throw. If the ally also uses its own surge ability, it takes either your result or its result,
whichever is higher.
