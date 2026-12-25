+++
id = "ref/spell/deceitful-veneer"
kind = "spell"
title = "Deceitful Veneer"
aon = "SpellDisplay.aspx?ItemName=Deceitful%20Veneer"
source_ids = ["ultimate-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "deceitful_veneer", path = "json/spells3.json" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "210"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Antipaladin", level = 3 },
  { class = "Bard", level = 4 },
  { class = "Inquisitor", level = 4 },
  { class = "Medium", level = 3 },
  { class = "Mesmerist", level = 4 },
  { class = "Psychic", level = 4 },
  { class = "Skald", level = 4 },
  { class = "Witch", level = 5 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "10 minutes/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Make someone seem like an obvious liar.", publication = "ultimate-intrigue", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 3: Antipaladin, Medium\
4: Bard, Inquisitor, Mesmerist, Psychic, Skald\
5: Witch
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level (D)
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: glamer
:::

You subtly alter both the target's aura and subtle cues in its body language, tone of voice, and
word choice, which makes everything that the target says seem to be a lie. Every statement that the
target makes appears to be a lie under both magical scrutiny (such as discern lies) and mundane
scrutiny (such as using the Sense Motive skill). Someone who closely scrutinizes the target can
determine when it is actually telling the truth with a successful Sense Motive check (DC = 15 + your
caster level).

As long as you are within close range of the target, as a standard action you can suppress or resume
the effects of this spell, allowing you to let the target seem to be telling the truth at some times
and still seem to be lying at others.
