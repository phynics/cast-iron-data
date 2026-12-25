+++
id = "ref/spell/unholy-sword"
kind = "spell"
title = "Unholy Sword"
aon = "SpellDisplay.aspx?ItemName=Unholy%20Sword"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unholy_sword", path = "json/spells11.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "245"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["evil"]
levels = [
  { class = "Antipaladin", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "melee weapon touched" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Weapon becomes +5, deals +2d6 damage vs. good.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 4: Antipaladin
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: melee weapon touched
Descriptors: evil
:::

This spell allows you to channel the powers of evil into your sword, or any other melee weapon you
choose. The weapon acts as a +5 [unholy](ref/magic-enh/unholy) weapon (+5 enhancement bonus on
attack and damage rolls, extra 2d6 damage against good opponents). It also emits a
[magic circle against good](ref/spell/magic-circle-against-good) effect (as the spell). If the magic
circle ends, the sword creates a new one on your turn as a free action. The spell is automatically
canceled 1 round after the weapon leaves your hand. You cannot have more than one unholy sword at a
time.

If this spell is cast on a magic weapon, the powers of the spell supersede any that the weapon
normally has, rendering the normal enhancement bonus and powers of the weapon inoperative for the
duration of the spell. This spell is not cumulative with any spells that modify the weapon in any
way. This spell does not work on artifacts. A masterwork weapon's bonus to attack does not stack
with this spell's enhancement bonus to attack.
