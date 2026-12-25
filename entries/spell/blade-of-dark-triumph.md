+++
id = "ref/spell/blade-of-dark-triumph"
kind = "spell"
title = "Blade of Dark Triumph"
aon = "SpellDisplay.aspx?ItemName=Blade%20of%20Dark%20Triumph"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blade_of_dark_triumph", path = "json/spells12.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "208"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["evil"]
levels = [
  { class = "Antipaladin", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "your fiendish boon weapon" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "no"
summary = { text = "Bonded weapon gains ghost touch.", publication = "ultimate-magic", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Antipaladin
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: no
Target: your fiendish boon weapon
Descriptors: evil
:::

You strengthen the bond between your fiendish boon weapon and its unholy spirit. The weapon gains
the [ghost touch](ref/magic-enh/ghost-touch-weapon) property. You may change your weapon's damage
type (bludgeoning, piercing, slashing) as a swift action. You gain a profane bonus to your CMD
against disarm and sunder attacks directed at your boon weapon; this bonus is equal to half your
caster level.
