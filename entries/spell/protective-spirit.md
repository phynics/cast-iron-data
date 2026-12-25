+++
id = "ref/spell/protective-spirit"
kind = "spell"
title = "Protective Spirit"
aon = "SpellDisplay.aspx?ItemName=Protective%20Spirit"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "protective_spirit", path = "json/spells15.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "237"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Hunter", level = 2 },
  { class = "Ranger", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Protects from attacks of opportunity.", publication = "advanced-players-guide", page = "198" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Hunter, Ranger
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
Subschool: creation
:::

A protective spirit is an invisible, mindless, shapeless force that hovers about you, defending you
against unexpected attacks. When a creature makes an attack of opportunity against you, the
protective spirit makes an immediate attack using your base attack bonus plus your Dexterity
modifier. On a successful hit, the spirit does no damage, but it causes the attack of opportunity to
automatically miss. A protective spirit can defend against a number of attacks of opportunity equal
to your Dexterity bonus (minimum 1) per round.

A protective spirit occupies your space, and moves with you. It cannot be attacked or harmed by
physical attacks, but [dispel magic](ref/spell/dispel-magic),
[disintegrate](ref/spell/disintegrate), a
[sphere of annihilation](ref/magic-artifact/sphere-of-annihilation), or a
[rod of cancellation](ref/magic-rod/rod-of-cancellation) affects it. A protective spirit's AC
against touch attacks is 10 + your Dexterity modifier.
