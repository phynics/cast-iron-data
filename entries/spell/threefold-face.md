+++
id = "ref/spell/threefold-face"
kind = "spell"
title = "Threefold Face"
aon = "SpellDisplay.aspx?ItemName=Threefold%20Face"
source_ids = ["legacy-of-the-first-world"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "threefold_face", path = "json/spells10.json" },
]
access = [
  { who = "ref/faith/magdh", strength = "common" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "25"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Medium", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a three-pointed knot)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "9 minutes"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Grow two faces: see all around, can't be flanked. One blinded face ends that vision.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Arcanist, Medium, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a three-pointed knot)
Range: personal
Duration: 9 minutes
Saving throw: none
Spell resistance: no
Target: you
:::

You grow two additional faces set equidistantly around your head, each embodying a different aspect
of your personality that you choose (such as kindliness, joy, or wrath). You gain all-around vision
and can't be flanked. Effects that would blind you, deafen you, block your mouth, or otherwise
affect your face, including beneficial effects that grant you exceptional vision, only affect a
single face (for example, it would take three castings of blindness/deafness to blind you). You lose
all-around vision if even a single face becomes blind. This spell doesn't grant you additional magic
item slots or additional heads. When threefold face ends, you gain all the conditions from all three
faces, for good or ill.
