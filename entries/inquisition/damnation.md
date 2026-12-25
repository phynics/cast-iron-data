+++
id = "ref/inquisition/damnation"
kind = "class_option"
title = "Damnation"
source_ids = ["blood-of-fiends"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "damnation", path = "json/class_ability_inquisitions.json" },
]
access = [
  { who = "ref/race/tiefling", strength = "typical" },
]
[[sources]]
publication = "blood-of-fiends"
page = "27"

[fields]
kind = "class_option"
group = "inquisition"
features = [
  { anchor = "fear-the-flames" },
  { anchor = "collector-of-souls", level = 8 },
]
+++

**Deities:** [Asmodeus](ref/faith/asmodeus), [Pharasma](ref/faith/pharasma),
[Zon-Kuthon](ref/faith/zon-kuthon).

### Granted Powers

The prospect of an afterlife filled with torment can cause even the most stalwart to blanch—at least
for a moment.

## Fear the Flames (Su) {#fear-the-flames}

You can give a creature you can see within 60 feet one chance to avoid an eternity of suffering by
ordering it to carry out any one simple action that would take no more than 1 round to complete.
Good and neutral creatures that refuse become [shaken](ref/misc/shaken) for 1 round (Will negates),
while evil creatures that obey gain a +2 morale bonus on all rolls and checks made for 1 round. You
can use this ability a number of times per day equal to 3 + your Wisdom modifier. This is a
language-dependent, mind-affecting effect.

## Collector of Souls (Sp) {#collector-of-souls}

At 8th level, once per day as a standard action, you call forth an illusory fiend and order it to
temporarily drag a living and sentient creature into an afterlife of pain and misery. This otherwise
acts identically to _[phantasmal killer](ref/spell/phantasmal-killer)_, except targets that fail
their Fortitude saving throws become [paralyzed](ref/rule/paralyzed) for a number of rounds equal to
1d4 + your inquisitor level instead of dying.
