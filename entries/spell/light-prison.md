+++
id = "ref/spell/light-prison"
kind = "spell"
title = "Light Prison"
aon = "SpellDisplay.aspx?ItemName=Light%20Prison"
source_ids = ["inner-sea-gods"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "light_prison", path = "json/spells6.json" },
]
access = [
  { who = "ref/faith/iomedae", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "236"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["light"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature/2 levels" },
]
duration = "1 round/level (D)"
saving_throw = "Reflex negates"
spell_resistance = "yes"
summary = { text = "Cages of light harm and blind those who leave. 1d6 damage and blinded for 1 round.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 2: Arcanist, Bard, Cleric, Inquisitor, Magus, Oracle, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level (D)
Saving throw: Reflex negates
Spell resistance: yes
Target: one creature/2 levels
Descriptors: light
:::

Rays of light burst forth from your outstretched hand, encircling each target's space with a cage of
light. If a target fails its Reflex save, it becomes enclosed in the light prison. A creature
enclosed in a light prison can attack, cast spells, and otherwise act normally as long as it stays
within the light prison. However, if a creature passes through the walls of a light prison enclosing
it, it takes 1d6 points of damage and is blinded for 1 round. Creatures do not receive saves to
negate these effects. Once a creature passes through the walls of a light prison surrounding it, the
effect ends for that creature.

> _This spell is associated with [Iomedae](ref/faith/iomedae)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
