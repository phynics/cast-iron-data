+++
id = "ref/inquisition/banishment"
kind = "class_option"
title = "Banishment"
source_ids = ["blood-of-angels"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "banishment", path = "json/class_ability_inquisitions.json" },
]
access = [
  { who = "ref/race/aasimar", strength = "typical" },
]
[[sources]]
publication = "blood-of-angels"
page = "26"

[fields]
kind = "class_option"
group = "inquisition"
features = [
  { anchor = "righteous-awe" },
  { anchor = "dismissive-touch", level = 8 },
]
+++

**Deities:** [Iomedae](ref/faith/iomedae), [Sarenrae](ref/faith/sarenrae), [Torag](ref/faith/torag).

### Granted Powers

Your devotion to your deity is matched only by your hatred for fiends. You know the rites to cast
evil outsiders back to the realms from which they hail.

## Righteous Awe (Su) {#righteous-awe}

Whenever you make an unarmed touch attack against an evil creature, it must succeed at a Will save
(DC 10 + 1/2 your inquisitor level + your Wisdom modifier) or become [shaken](ref/misc/shaken) for
1d4 rounds. If the creature touched is an evil outsider, it becomes
[frightened](ref/misc/frightened) instead of shaken. You can use this ability a number of times per
day equal to 3 + your Wisdom modifier.

## Dismissive Touch (Sp) {#dismissive-touch}

At 8th level, you can cast _[dismissal](ref/spell/dismissal)_ once per day as a
[spell-like ability](ref/umr/spell-like-abilities) (caster level equal to your inquisitor level)
upon making a successful unarmed touch attack against an evil outsider. The DC to save against this
ability increases by 2.
