+++
id = "ref/oath/the-mendevian-crusade"
kind = "class_option"
title = "Oath of the Mendevian Crusade"
source_ids = ["divine-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "the_mendevian_crusade", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "divine-anthology"
page = "20"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "divine-bond", level = 5 },
  { anchor = "mercy", level = 12 },
]
trades = [
  { replaces = "Aura of resolve", feature = "aura-of-resolve" },
  { replaces = "9th-level mercy", feature = "mercy", levels = [9] },
  { alters = "Divine bond", feature = "divine-bond", by = ["divine-bond"] },
]
+++

The Worldwound threatens all of Golarion with the uttermost depths of depravity, and so paladins
across the world stand firm against it. This oath is identical to the
[oath against fiends](ref/oath/fiends) except as noted here.

**Deities:** [Angradd](ref/faith/angradd), [Arqueros](ref/faith/arqueros),
[Iomedae](ref/faith/iomedae), [Kols](ref/faith/kols), [Ragathiel](ref/faith/ragathiel),
[Sarenrae](ref/faith/sarenrae), [Torag](ref/faith/torag), [Vildeis](ref/faith/vildeis).

## Divine Bond (Su) {#divine-bond}

At 5th level, the paladin adds _evil outsider [bane](ref/magic-enh/bane)_ to the list of weapon
special abilities that can be added to her weapon and removes _flaming_ from the list.

This ability alters divine bond.

## Mercy (Su) {#mercy}

At 12th level, the paladin can choose the following mercy.

_Possessed:_ If the subject is affected by _[dominate person](ref/spell/dominate-person)_,
possessed, or otherwise magically controlled by an evil outsider, this mercy grants the victim a new
saving throw against the effect to end the effect at once.

**Code of Conduct:** Oppose demonic influence in all its forms and seek a way to close the
Worldwound.
