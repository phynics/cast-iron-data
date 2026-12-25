+++
id = "ref/spell/mantle-of-doubt"
kind = "spell"
title = "Mantle of Doubt"
aon = "SpellDisplay.aspx?ItemName=Mantle%20of%20Doubt"
source_ids = ["occult-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mantle_of_doubt", path = "json/spells6.json" },
]
access = [
  { name = "Nex", strength = "typical" },
  { name = "Niswan", strength = "typical" },
]
[[sources]]
publication = "occult-origins"
page = "30"

[fields]
kind = "spell"
school = "illusion"
subschools = ["phantasm"]
descriptors = ["emotion", "fear", "mind-affecting"]
levels = [
  { class = "Mesmerist", level = 6 },
  { class = "Psychic", level = 8 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Foes who harm you may be shaken and can't flank. The effect lasts 1d4+1 rounds.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 6: Mesmerist\
8: Psychic
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: no
Target: you
Subschool: phantasm
Descriptors: emotion, fear, mind-affecting
:::

You wrap your mind in phantasms of crippling doubt that assail any who dare harm you. When a
creature within the mantle's radius attacks you or attempts to affect you with a harmful effect, it
must succeed at a Will save as these spectres of uncertainty force themselves into its mind. Ongoing
effects trigger the mantle only if the creature consciously directs them against you. A given
creature need only roll a saving throw against your mantle of doubt at most once per round. If the
creature's attack or effect against you was a psychic spell or
[spell-like ability](ref/umr/spell-like-abilities), that creature's save takes a -4 penalty. A
creatures that fails its save against your mantle of doubt is affected for 1d4+1 rounds, during
which time it is shaken, cannot flank, and no longer threatens creatures within its reach. In
addition, it takes a -2 penalty on saves against mind-affecting effects, which stacks with the
penalties for being shaken. If your mantle of doubt affects a creature that is already shaken, that
creature's fear level doesn't increase. Instead, mounting doubts stagger the creature for 1 round
and deal 1d4 points of Wisdom and Charisma damage to it.

[Spell resistance](ref/rule/spell-resistance) applies against assaults from a mantle of doubt, and
immunity to fear or mind-affecting effects negates the spell's effects. If you are immune to fear or
mind-affecting effects, you can still cast mantle of doubt on yourself.
