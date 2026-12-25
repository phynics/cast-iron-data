+++
id = "ref/spell/call-weapon"
kind = "spell"
title = "Call Weapon"
aon = "SpellDisplay.aspx?ItemName=Call%20Weapon"
source_ids = ["inner-sea-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "call_weapon", path = "json/spells2.json" },
]
access = [
  { name = "Kyonin", strength = "common" },
]
[[sources]]
publication = "inner-sea-magic"
page = "53"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bard", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Skald", level = 1 },
]
casting_time = "1 swift action"
components = "V, S"
range = "30 ft."
effects = [
  { label = "Target", value = "one melee weapon wielded by an ally" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Call an ally's melee weapon to you. +2 with it this round; fails if the ally is unwilling.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Bard, Hunter, Magus, Ranger, Skald
Casting time: 1 swift action
Components: V, S
Range: 30 ft.
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: one melee weapon wielded by an ally
:::

This spell first rose to prominence among the elves of Kyonin in the war to retake their ancestral
land from the demon lord Treerazer and his minions. Elite units of elven magi entered battle with
this spell prepared to shield fallen comrades or stand firm against fell foes. As the elven presence
returned to the world, this spell spread throughout the Inner Sea and beyond.

When you cast this spell, you cause a weapon wielded by an ally within 30 feet to telekinetically
fly across the space between you and into your open hand. This extra energy persists in the weapon
for the rest of the round, granting you a +2 circumstance bonus on attack rolls and weapon damage
rolls made during the same round you cast this spell.

If the ally targeted for this spell is unwilling to give up her weapon, the spell fails. An
unconscious or dying ally is considered a "willing" target so long as the weapon to be called is
still in contact with the ally's body.
