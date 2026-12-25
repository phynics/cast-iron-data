+++
id = "ref/spell/vinetrap"
kind = "spell"
title = "Vinetrap"
aon = "SpellDisplay.aspx?ItemName=Vinetrap"
source_ids = ["chronicle-of-the-righteous"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vinetrap", path = "json/spells11.json" },
]
access = [
  { name = "Worshipers of empyreal lords", strength = "common" },
]
[[sources]]
publication = "chronicle-of-the-righteous"
page = "51"

[fields]
kind = "spell"
school = "conjuration"
levels = [
  { class = "Cleric", level = 8 },
  { class = "Druid", level = 8 },
  { class = "Oracle", level = 8 },
]
casting_time = "10 minutes"
components = "V, S, DF"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Area", value = "radius spread of up to 10 ft./level, 90 ft. high" },
]
duration = "1 hour/level (D)"
saving_throw = "Reflex negates (see text)"
spell_resistance = "yes"
summary = { text = "Vines slow a target 5 ft. a round, to half speed. Fire or tearing them off helps.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 8: Cleric, Druid, Oracle
Casting time: 10 minutes
Components: V, S, DF
Range: long (400 ft. + 40 ft./level)
Duration: 1 hour/level (D)
Saving throw: Reflex negates (see text)
Spell resistance: yes
Area: radius spread of up to 10 ft./level, 90 ft. high
:::

Vines choked with thorns, blossoms, leaflets, and other floral debris burst to life on and around
the subject of this spell, winding around limbs and armor and making it progressively more difficult
for the subject to maneuver. When this spell is cast, the subject may attempt a Reflex save. Success
indicates that the vines fail to take root and the spell has no effect. On a failed save, the
subject's base speed is immediately reduced by 5 feet. Each round thereafter, the subject must make
another successful Reflex save or his speed is reduced by another 5 feet. This occurs each round
until he is reduced to a speed equal to half of what it was before the spell was cast. As a
full-round action, the subject or an adjacent creature can tear the vines off the subject's body,
resetting the speed penalty to just 5 feet, though the vines continue to grow each round thereafter
for the spell's duration, requiring additional checks, unless it is actually dispelled. The spell's
effects can also be prematurely ended by dealing at least 20 points of fire damage to the subject.
When the spell's duration ends or the effect is terminated, the vines immediately wilt and the
subject's speed returns to normal. Regardless of the subject's base speed, the vines cannot reduce a
creature's speed below 5 feet.

This spell has additional effects depending on which version you cast, chosen when you cast the
spell.

_Blessed Thorns:_ The vines sprout vicious thorns made of celestial steel. Each round at the
beginning of your turn, the subject takes 2d4 points of damage, plus 1 point of damage for each
round since the creature last took a full-round action to tear the vines off. When you cast this
version of the spell, you can also choose to make the thorns either cold iron or silver for the
purposes of overcoming [damage reduction](ref/rule/damage-reduction).

_Noxious Vines:_ The vines emit noxious fumes that act as a lung and eye irritant. The subject and
any creatures adjacent to the subject must attempt a DC 15 Fortitude check each round at the
beginning of their turn. On a failed save, the creatures becomes blinded for that round and can't
cast spells with verbal components.

_Swift Vines:_ The vines act twice as quickly as normal, and slow the creature by 10 feet per round
instead of 5 feet (though they still can't decrease the creature's speed to less than half). In
addition, once the creature is slowed to half-speed, it becomes staggered until the vines are torn
off or the spell ends.
