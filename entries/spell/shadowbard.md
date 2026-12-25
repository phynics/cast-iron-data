+++
id = "ref/spell/shadowbard"
kind = "spell"
title = "Shadowbard"
aon = "SpellDisplay.aspx?ItemName=Shadowbard"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shadowbard", path = "json/spells15.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "236"

[fields]
kind = "spell"
school = "illusion"
subschools = ["shadow"]
descriptors = ["shadow"]
levels = [
  { class = "Bard", level = 5 },
  { class = "Skald", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "phantom singer" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Shadowy duplicate starts a bardic performance.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 5: Bard, Skald
Casting time: 1 standard action
Components: V, S, M
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: no
Effect: phantom singer
Subschool: shadow
Descriptors: shadow
:::

You conjure up a quasi-real phantom singer that is visible as a shifting, shadowy duplicate of
yourself. The singer follows you automatically, moving as you move even if you teleport. The singer
cannot be damaged, but can be dispelled. When a shadowbard comes into being, it immediately begins a
bardic performance of your choice - it has access to all of the bardic performances that you do. It
continues that bardic performance until you direct it as a move action to switch to a different
performance. Rounds spent by a shadowbard creating a bardic performance do not decrease the number
of rounds you can use your own bardic performance, nor can a shadowbard's bardic performance be used
to trigger spells that require you to begin or cease a bardic performance.
