+++
id = "ref/spell/chains-of-light"
kind = "spell"
title = "Chains of Light"
aon = "SpellDisplay.aspx?ItemName=Chains%20of%20Light"
source_ids = ["champions-of-purity"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "chains_of_light", path = "json/spells2.json" },
]
[[sources]]
publication = "champions-of-purity"
page = "29"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["good"]
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Cleric", level = 6 },
  { class = "Inquisitor", level = 5 },
  { class = "Oracle", level = 6 },
  { class = "Paladin", level = 4 },
  { class = "Sorcerer", level = 6 },
  { class = "Warpriest", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 standard action"
components = "V, S, F (a length of fine golden chain)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level (D)"
saving_throw = "Reflex negates"
spell_resistance = "no"
summary = { text = "Golden chains paralyze and prevent teleportation. A new save each round may end it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Paladin\
5: Inquisitor\
6: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, F (a length of fine golden chain)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level (D)
Saving throw: Reflex negates
Spell resistance: no
Target: one creature
Subschool: creation
Descriptors: good
:::

A creature targeted by this spell is held immobile by glowing golden chains composed of pure light.
The creature is paralyzed and held in place, but may attempt a new saving throw each round to end
the effect. While held by the golden chains, a creature cannot use any sort of extradimensional
travel, such as [astral projection](ref/spell/astral-projection), [blink](ref/spell/blink),
[dimension door](ref/spell/dimension-door), [ethereal jaunt](ref/spell/ethereal-jaunt),
[etherealness](ref/spell/etherealness), [gate](ref/spell/gate), [maze](ref/spell/maze),
[plane shift](ref/spell/plane-shift), [shadow walk](ref/spell/shadow-walk),
[teleport](ref/spell/teleport), and similar spells and
[spell-like abilities](ref/umr/spell-like-abilities). The spell does not affect creatures that are
already in ethereal or astral form when the spell is cast.
