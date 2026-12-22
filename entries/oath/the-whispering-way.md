+++
id = "ref/oath/the-whispering-way"
kind = "class_option"
title = "Oath against the Whispering Way"
source_ids = ["divine-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "the_whispering_way", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "divine-anthology"
page = "20"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "aura-against-necromancy", level = 8 },
]
trades = [
  { replaces = "Detect evil", feature = "detect-evil" },
  { replaces = "3rd-level and 9th-level mercies", feature = "mercy", levels = [3, 9] },
  { replaces = "Aura of resolve", feature = "aura-of-resolve", by = ["aura-against-necromancy"] },
  { replaces = "Aura of justice", feature = "aura-of-justice" },
]
+++

The [Whispering Way](ref/rule/f-gravepath) is an enemy to all life in the world, and as a result
many paladins feel called to contain its evil. This oath is identical to the
[oath against undeath](ref/oath/undeath) except as noted here.

**Deities:** [Angradd](ref/faith/angradd), [Arqueros](ref/faith/arqueros),
[Iomedae](ref/faith/iomedae), [Sarenrae](ref/faith/sarenrae), [Torag](ref/faith/torag),
[Vildeis](ref/faith/vildeis).

## Aura against Necromancy (Su) {#aura-against-necromancy}

At 8th level, the paladin gains a +4 morale bonus on saves against necromancy spells and
[spell-like abilities](ref/umr/spell-like-abilities). Each ally within 10 feet of her gains a +2
morale bonus on these saves. This ability functions only while the paladin is conscious, not if she
is unconscious or dead.

This ability replaces aura of resolve instead of aura of life.

**Code of Conduct:** Destroy agents of the Whispering Way and stop the spread of their philosophy.
