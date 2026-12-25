+++
id = "ref/spell/aram-zeys-trap-ward"
kind = "spell"
title = "Aram Zey's Trap Ward"
aon = "SpellDisplay.aspx?ItemName=Aram%20Zey%27s%20Trap%20Ward"
source_ids = ["pathfinder-society-field-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "aram_zeys_trap_ward", path = "json/spells.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-field-guide"
page = "56"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (masterwork thieves' tools worth 100 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Try to dispel a magic trap before it affects you. Caster level check vs. Disable DC.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 4: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (masterwork thieves' tools worth 100 gp)
Range: personal
Duration: 10 minutes/level or until discharged
Saving throw: none
Spell resistance: no
Target: you
:::

While he was researching the underlying causes of the resonance created by overlapping abjurations,
Aram Zey discovered a way to manipulate that resonance to the caster's advantage when encountering
magical traps. The protection provided by Aram Zey's trap ward comes into play whenever the caster
is subjected to the effects of a magical trap. The spell immediately discharges and interferes with
the trap's function in an attempt to counter the trap's magic. When this occurs, make a caster level
check as an immediate action. The DC of this check is equal to the trap's Disable Device DC. If
you're successful, the trap ward dispels the magical effect of the trap before the effect actually
manifests, effectively preventing the trap from triggering for the next 1d4 rounds and ending Aram
Zey's trap ward immediately.
