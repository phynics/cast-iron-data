+++
id = "ref/spell/banishment"
kind = "spell"
title = "Banishment"
aon = "SpellDisplay.aspx?ItemName=Banishment"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "banishment", path = "json/spells12.json" },
]
[[sources]]
publication = "core-rulebook"
page = "246"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Cleric", level = 6 },
  { class = "Inquisitor", level = 5 },
  { class = "Oracle", level = 6 },
  { class = "Psychic", level = 7 },
  { class = "Shaman", level = 6 },
  { class = "Sorcerer", level = 7 },
  { class = "Spiritualist", level = 6 },
  { class = "Summoner", level = 5 },
  { class = "Unchained Summoner", level = 6 },
  { class = "Warpriest", level = 6 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 standard action"
components = "V, S, F (see text)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one or more extraplanar creatures, no two of which can be more than 30 ft. apart" },
]
duration = "instantaneous"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Banishes 2 HD/level of extraplanar creatures.", publication = "core-rulebook", page = "228" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 5: Inquisitor, Summoner\
6: Cleric, Oracle, Shaman, Spiritualist, Unchained Summoner, Warpriest\
7: Arcanist, Psychic, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, F (see text)
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Will negates
Spell resistance: yes
Targets: one or more extraplanar creatures, no two of which can be more than 30 ft. apart
:::

A banishment spell is a more powerful version of the [dismissal](ref/spell/dismissal) spell. It
enables you to force extraplanar creatures out of your home plane. As many as 2 Hit Dice of
creatures per caster level can be banished.

You can improve the spell's chance of success by presenting at least one object or substance that
the target hates, fears, or otherwise opposes. For each such object or substance, you gain a +1
bonus on your caster level check to overcome the target's
[spell resistance](ref/rule/spell-resistance) (if any), and the saving throw DC increases by 2.

Certain rare items might work twice as well as a normal item for the purpose of the bonuses (each
providing a +2 bonus on the caster level check against [spell resistance](ref/rule/spell-resistance)
and increasing the save DC by 4).
