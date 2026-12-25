+++
id = "ref/spell/vermicious-assumption"
kind = "spell"
title = "Vermicious Assumption"
aon = "SpellDisplay.aspx?ItemName=Vermicious%20Assumption"
source_ids = ["pathfinder-74-sword-of-valor"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vermicious_assumption", path = "json/spells11.json" },
]
[[sources]]
publication = "pathfinder-74-sword-of-valor"
page = "75"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["calling"]
descriptors = ["chaotic", "evil"]
levels = [
  { class = "Cleric", level = 6 },
  { class = "Oracle", level = 6 },
  { class = "Summoner", level = 6 },
  { class = "Unchained Summoner", level = 6 },
  { class = "Warpriest", level = 6 },
]
casting_time = "10 minutes"
components = "V, S, M (a handful of worms)"
range = "touch"
effects = [
  { label = "Target", value = "one Medium humanoid corpse" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Call a vermlek demon to inhabit a humanoid corpse. A Charisma check makes it obey.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 6: Cleric, Oracle, Summoner, Unchained Summoner, Warpriest
Casting time: 10 minutes
Components: V, S, M (a handful of worms)
Range: touch
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: one Medium humanoid corpse
Subschool: calling
Descriptors: chaotic, evil
:::

You call a single vermlek demon to invade and inhabit the body of the target corpse, taking on its
likeness. The vermlek can remain on the Material Plane indefinitely as long as it has a body to
inhabit; however, if it remains outside of a host for more than 1 minute, it's banished back to the
Abyss. The vermlek's initial attitude towards you is friendly, but you must succeed at an opposed
Charisma check to convince it to obey your commands, similar to a charmed creature. You gain a +2
circumstance bonus on this Charisma check if you offer it a fresh humanoid corpse to inhabit.
