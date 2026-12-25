+++
id = "ref/spell/tactical-adaptation"
kind = "spell"
title = "Tactical Adaptation"
aon = "SpellDisplay.aspx?ItemName=Tactical%20Adaptation"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tactical_adaptation", path = "json/spells10.json" },
]
access = [
  { who = "ref/rule/aff-swordmasters", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "27"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Magus", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, F (a gold and sapphire ring worth 500 gp, which the caster must wear for the spell's duration)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Gain one combat feat whose prerequisites you meet. Your choice is locked for the day.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Magus
Casting time: 1 standard action
Components: V, S, F (a gold and sapphire ring worth 500 gp, which the caster must wear for the spell's duration)
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

This spell was developed by an Aldori Academy student after several weeks of observing (and
occasionally joining) Restov barroom brawls. You draw on your mind's hidden reserves,
instantaneously mastering advanced combat techniques. When you cast this spell, choose a combat
feat. You must meet all prerequisites for this feat, treating your magus level as your base attack
bonus for this purpose. For the duration of this spell, you are treated as if you had the chosen
feat. Once you cast this spell, you cannot change the chosen feat (or any decisions related to that
feat) for additional castings of this spell on the same day.

A creature can benefit from only one tactical adaptation spell at a time.
