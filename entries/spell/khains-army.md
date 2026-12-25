+++
id = "ref/spell/khains-army"
kind = "spell"
title = "Khain's Army"
aon = "SpellDisplay.aspx?ItemName=Khain%27s%20Army"
source_ids = ["inner-sea-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "khains_army", path = "json/spells6.json" },
]
access = [
  { name = "Osirion", strength = "common" },
]
[[sources]]
publication = "inner-sea-magic"
page = "57"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["evil"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Cleric", level = 5 },
  { class = "Oracle", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a handful of ghoul's teeth)"
range = "5 ft."
effects = [
  { label = "Effect", value = "1d4+1 ghouls and 1 ghast" },
]
duration = "1 round/level"
saving_throw = "Fortitude half (see text)"
spell_resistance = "no"
summary = { text = "Raise 1d4+1 ghouls and a ghast that obey you. Slain ones burst in negative energy.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 5: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a handful of ghoul's teeth)
Range: 5 ft.
Duration: 1 round/level
Saving throw: Fortitude half (see text)
Spell resistance: no
Effect: 1d4+1 ghouls and 1 ghast
Descriptors: evil
:::

Originally created by the priest-king of Nemret Noktoria, the ghoul Kortash Khain, for use by his
minions to bolster their forces in battles against their enemies, Khain's army has become a favorite
of many necromancers throughout Osirion and beyond. By scattering a handful of ghoul's teeth across
the ground, you cause 1d4+1 ghouls led by a single ghast to rise up from the ground around you. The
ghouls and their ghast leader must appear in squares adjacent to you, but after that they follow
your spoken commands unerringly.

If one of the ghouls is destroyed while the spell's duration is still in effect, it bursts into a
spray of rotten flesh and necromantic energy that deals 1d6 points of negative energy damage to all
adjacent targets-this energy heals undead targets as typical for negative energy damage. If the
ghast is destroyed in this manner, it deals twice as much negative energy damage as a ghoul. A
successful Fortitude save halves the negative energy damage dealt. When this spell's duration
expires, any remaining undead created by this spell crumble apart into dust and blow away without
dealing any additional negative energy damage.
