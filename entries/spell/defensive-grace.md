+++
id = "ref/spell/defensive-grace"
kind = "spell"
title = "Defensive Grace"
aon = "SpellDisplay.aspx?ItemName=Defensive%20Grace"
source_ids = ["advanced-class-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "defensive_grace", path = "json/spells3.json" },
]
[[sources]]
publication = "advanced-class-origins"
page = "31"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Investigator", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M (a living fly)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level (d; see below)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Free die to AC each round; immune to sneak attack. End the spell to negate a critical hit.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Investigator
Casting time: 1 standard action
Components: V, S, M (a living fly)
Range: personal
Duration: 1 round/level (d; see below)
Saving throw: none
Spell resistance: no
Target: you
:::

Each round you can roll an inspiration die without expending a use of inspiration and gain the
result as a dodge bonus to AC for that round. You are immune to precision damage (including the
extra damage from the precise strike deed, sneak attack, studied combat, and studied strike).

If a critical hit is confirmed against you, you can dismiss this spell as an immediate action to
negate the critical and make the attack instead deal normal damage.
