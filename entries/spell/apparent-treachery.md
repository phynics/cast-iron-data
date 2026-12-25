+++
id = "ref/spell/apparent-treachery"
kind = "spell"
title = "Apparent Treachery"
aon = "SpellDisplay.aspx?ItemName=Apparent%20Treachery"
source_ids = ["pathfinder-74-sword-of-valor"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "apparent_treachery", path = "json/spells.json" },
]
[[sources]]
publication = "pathfinder-74-sword-of-valor"
page = "74"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one creature/level, no two of which can be more than 30 ft. apart" },
]
duration = "1 round/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Targets grow paranoid and count no one as an ally. They can't flank or aid each other.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 3: Bard, Inquisitor, Skald\
4: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level (D)
Saving throw: Will negates
Spell resistance: yes
Targets: one creature/level, no two of which can be more than 30 ft. apart
Subschool: compulsion
Descriptors: mind-affecting
:::

You shroud a number of creatures in an aura of suspicion and fill them with extreme paranoia
regarding their allies. Affected targets believe their companions are behaving erratically,
nervously, and seemingly with an eye towards betrayal.

Creatures under the effect of apparent treachery do not have allies and are not considered to be an
ally to any other creature, including other creatures affected by this spell. They cannot move
freely through their allies' spaces, flank creatures with them, cooperate with them using teamwork
feats, or give or receive benefits from the aid another action or any spells or effect that affects
only allies. If creatures affected by this spell are able to take attacks of opportunity, they
always do so against provoking opponents, including those who were their allies before being
affected by this spell.

A creature not under the effects of the spell who is trying to cast a spell against an affected
target must succeed at an attack roll to touch the target, even if the spell is harmless, though the
affected creature is not forced to attempt saving throws against harmless effects.
