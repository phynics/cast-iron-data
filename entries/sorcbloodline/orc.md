+++
id = "ref/sorcbloodline/orc"
kind = "class_option"
title = "Orc"
source_ids = ["orcs-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "orc", path = "json/class_ability_sorcerer_bloodlines.json" },
]
access = [
  { who = "ref/race/orc", strength = "common" },
  { who = "ref/race/half-orc", strength = "common" },
]
[[sources]]
publication = "orcs-of-golarion"
page = "14"

[fields]
kind = "class_option"
group = "sorcerer-bloodline"
features = [
  { anchor = "bloodline-arcana" },
  { anchor = "touch-of-rage", level = 1 },
  { anchor = "fearless", level = 3 },
  { anchor = "strength-of-the-beast", level = 9 },
  { anchor = "power-of-giants", level = 15 },
  { anchor = "warlord-reborn", level = 20 },
]
+++

The rage of your ancestors burns within you, and the taint of savage [orc](ref/monster/orc) blood
flows through your veins. Your anger is never far from the surface, giving you strength and driving
you to seek greater power.

**Class Skill:** [Survival](ref/skill/survival).

**Bonus Spells:** _burning hands_ (3rd), _bull's strength_ (5th), _rage_ (7th), _wall of fire_
(9th), _cloudkill_ (11th), _transformation_ (13th), _delayed blast fireball_ (15th), _iron body_
(17th), _meteor swarm_ (19th).

**Bonus Feats:** [Diehard](ref/feat/diehard), [Endurance](ref/feat/endurance),
[Great Fortitude](ref/feat/great-fortitude), [Intimidating Prowess](ref/feat/intimidating-prowess),
[Improved Overrun](ref/feat/improved-overrun), [Power Attack](ref/feat/power-attack),
[Toughness](ref/feat/toughness), [Widen Spell](ref/feat/widen-spell).

## Bloodline Arcana {#bloodline-arcana}

You gain the [orc](ref/subtype/orc) subtype, including [darkvision](ref/rule/darkvision) 60 feet and
[light sensitivity](ref/umr/light-sensitivity). If you already have darkvision, its range increases
to 90 feet. Whenever you cast a spell that deals damage, that spell deals +1 point of damage per die
rolled.

### Bloodline Powers

You are heir to the bestial power of the great orc warlords of the past. You feel their rage in your
blood, and must take care lest the urge to despoil and destroy consumes you.

## Touch of Rage (Sp) {#touch-of-rage}

At 1st level, you can touch a creature as a standard action, giving it a morale bonus on attack
rolls, damage rolls, and Will saving throws equal to [1/2](ref/misc/fractions-and-rounding) your
sorcerer level (minimum 1) for 1 round. You can use this ability a number of times per day equal to
3 + your Charisma modifier.

## Fearless (Ex) {#fearless}

At 3rd level, you gain a +4 bonus on saving throws made against fear and a +1 natural armor bonus.
At 9th level, you lose your light sensitivity, gain immunity to fear, and your natural armor bonus
increases to +2.

## Strength of the Beast (Ex) {#strength-of-the-beast}

At 9th level, you gain a +2 inherent bonus to your Strength. This bonus increases to +4 at 13th
level, and to +6 at 17th level.

## Power of Giants (Sp) {#power-of-giants}

At 15th level, you may grow to Large size as a standard action. At this size you gain a +6 size
bonus to Strength, a –2 penalty to Dexterity, a +4 size bonus to Constitution, and a +4 natural
armor bonus. You may return to your normal size as a standard action. You may remain in this size
for up to 1 minute per character level per day; this duration does not need to be consecutive, but
it must be used in 1 minute increments.

## Warlord Reborn (Su) {#warlord-reborn}

At 20th level, you become a true orc warlord of legend. You gain immunity to fire and DR 5/—.

Once per day, you can cast _[transformation](ref/spell/transformation)_ as a
[spell-like ability](ref/umr/spell-like-abilities) using your sorcerer level as your caster level.
