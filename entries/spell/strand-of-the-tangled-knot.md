+++
id = "ref/spell/strand-of-the-tangled-knot"
kind = "spell"
title = "Strand of the Tangled Knot"
aon = "SpellDisplay.aspx?ItemName=Strand%20of%20the%20Tangled%20Knot"
source_ids = ["legacy-of-the-first-world"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "strand_of_the_tangled_knot", path = "json/spells15.json" },
]
access = [
  { who = "ref/faith/the-green-mother", strength = "common" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "17"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Cleric", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a small knot of twine)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "The next attack on you takes -10 and can't crit.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 1: Cleric, Inquisitor, Oracle, Shaman, Warpriest, Witch
Casting time: 1 standard action
Components: V, S, M/DF (a small knot of twine)
Range: personal
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: no
Target: you
:::

You mimic tugging at the Green Mother's legendary Tangled Knot to subtly alter your fate. The next
single attack made against you takes a -10 penalty. If that attack is a critical hit, it is instead
treated as a normal hit.
