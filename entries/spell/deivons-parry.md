+++
id = "ref/spell/deivons-parry"
kind = "spell"
title = "Deivon's Parry"
aon = "SpellDisplay.aspx?ItemName=Deivon%27s%20Parry"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "deivons_parry", path = "json/spells3.json" },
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
  { class = "Bard", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Skald", level = 1 },
]
casting_time = "1 immediate action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Parry a melee attack as an immediate action. You cannot riposte with it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Bard, Magus, Skald
Casting time: 1 immediate action
Components: V, S
Range: personal
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: you
:::

Originally designed by an Aldori magus who had long admired swashbucklers for their ability to
deflect blows, Deivon's parry has swiftly gained popularity among bards and magi alike. Your
reflexes snap into action, allowing you to deflect a blow. This spell can be cast only when an
opponent makes a melee attack against you, and only before the attack roll has been made. Make a
parry attempt with a light or one-handed weapon you're wielding, as if using the swashbuckler's
opportune parry and riposte deed (except that this does not require panache). You cannot riposte as
part of this spell's effect.
