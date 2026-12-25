+++
id = "ref/spell/hedging-weapons"
kind = "spell"
title = "Hedging Weapons"
aon = "SpellDisplay.aspx?ItemName=Hedging%20Weapons"
source_ids = ["horror-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hedging_weapons", path = "json/spells5.json" },
]
[[sources]]
publication = "horror-adventures"
page = "119"

[fields]
kind = "spell"
school = "abjuration"
descriptors = ["force"]
levels = [
  { class = "Antipaladin", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Floating weapons protect you and make ranged attacks.", publication = "horror-adventures", page = "99" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 1: Antipaladin, Cleric, Inquisitor, Oracle, Paladin, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
Descriptors: force
:::

A weapon made from divine force appears and floats near you. This weapon takes the shape of your
deity's favored weapon (if you have no deity, the weapon appears as a simple weapon with special
significance to you). You gain one additional weapon at 6th level and every 4 caster levels
thereafter-two at 6th, three at 10th, four at 14th, and a maximum of five weapons at 18th level. The
weapon averts and deflects attacks, granting you a +1 deflection bonus to AC for each weapon
summoned (maximum +5 at 18th level). As a standard action, you can grasp a weapon and throw it as a
ranged attack at any target you can see within 30 feet of you (even if it's a type of weapon that
can't normally be thrown). On a successful hit, the weapon deals 2d6 points of force damage to the
target. This force weapon has the same threat range and critical multiplier as a standard weapon of
its type, but no other special abilities. Because it deals force damage, DR doesn't apply. Each
weapon thrown lowers the total deflection bonus to your AC by 1 as it disappears immediately after
the attack action. The spell immediately ends once you throw all the weapons.
