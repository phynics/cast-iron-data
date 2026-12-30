+++
id = "ref/sorcbloodline/kobold-sorcerer"
kind = "class_option"
title = "Kobold Sorcerer"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "kobold_sorcerer", path = "json/class_ability_sorcerer_bloodlines.json" },
]
access = [
  { who = "ref/race/kobold", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "134"

[fields]
kind = "class_option"
group = "sorcerer-bloodline"
features = [
  { anchor = "bloodline-arcana" },
  { anchor = "trap-rune", level = 1 },
  { anchor = "trap-sense", level = 3 },
  { anchor = "arcane-ambush", level = 9 },
  { anchor = "earth-glide", level = 15 },
  { anchor = "nimble-walker", level = 20 },
]
+++

While many kobold sorcerers tout their purely draconic bloodline, over generations of eldritch
training, some such spellcasters have created a bloodline that, while tinged with some draconic
magic, is the embodiment of the race's virtue distilled into arcane form. Many practitioners of this
bloodline go on to lead powerful kobold tribes.

**Prerequisites:** Kobold.

**Class Skill:** [Disable Device](ref/skill/disable-device).

**Bonus Spells:** _alarm_ (3rd), _create pit_ (5th), _explosive runes_ (7th), _dragon's breath_
(9th), _transmute rock to mud_ (11th), _guards and wards_ (13th), _delayed blast fireball_ (15th),
_form of the dragon III_ (17th), _imprisonment_ (19th).

**Bonus Feats:** [Alertness](ref/feat/alertness), [Combat Casting](ref/feat/combat-casting),
[Defensive Combat Training](ref/feat/defensive-combat-training), [Dodge](ref/feat/dodge),
[Improved Initiative](ref/feat/improved-initiative),
[Lightning Reflexes](ref/feat/lightning-reflexes), [Silent Spell](ref/feat/silent-spell).

## Bloodline Arcana {#bloodline-arcana}

Whenever you cast a spell against a creature that is denied its Dexterity bonus to AC, increase that
spell's DC by +2.

### Bloodline Powers

Like all kobolds, you have a natural talent for ambushing, creating traps, and mining. As your power
increases, you discover ever more useful ways to blend your magic with these instinctive talents.

## Trap Rune (Sp) {#trap-rune}

At 1st level, as a standard action, you can sketch a single, nearly invisible magical rune on any
5-foot-square solid surface. When you create a rune, pick one of the following energy types: acid,
cold, electricity, or fire. While the rune is active, the next creature other than you who steps on
or touches the rune's area causes the rune to explode. The rune's explosion deals a number of points
of energy damage equal to 1d8 + 1 per sorcerer level you possess to anything in its square. A Reflex
saving throw halves the damage (DC 10 + 1/2 your sorcerer level + your Charisma modifier). The rune
is considered a magical trap for the purpose of perceiving it or disabling it. The DC for both
[Perception](ref/skill/perception) and Disable Device checks is the same as the Reflex saving throw
to halve the damage. You can use this ability a number of times per day equal to 3 + your Charisma
modifier. Each rune lasts for 24 hours or until discharged.

## Trap Sense (Ex) {#trap-sense}

At 3rd level, you develop a sixth sense that helps you avoid traps. You gain a +2 bonus on
Perception checks made to notice traps. You also gain a +1 bonus on Reflex saves to avoid traps and
a +1 dodge bonus to AC against attacks made by traps. These bonuses increase by +1 at 7th level and
for every four sorcerer levels you gain thereafter (to a maximum of +5 at 19th level). This bonus
stacks with that provided by a [rogue's](ref/class/rogue) trap sense and similar abilities.

## Arcane Ambush (Su) {#arcane-ambush}

At 9th level, as a swift action, you can expend a spell slot in order to grant you and your allies a
bonus on attack and damage rolls. This bonus lasts 1 round, is equal to the level of the spell
expended, and only applies to opponents your allies are [flanking](ref/rule/flanking) or opponents
denied their Dexterity bonus against your allies. You grant this bonus to yourself plus up to one
ally for [every four sorcerer levels](ref/misc/fractions-and-rounding) you possess (to a maximum of
five allies at 20th level). The allies must be within 30 feet of you and you must have line of
effect to each affected ally.

## Earth Glide (Su) {#earth-glide}

At 15th level, you gain the [earth glide](ref/umr/earth-glide) universal monster ability with a
speed equal to your base speed. This does not give you the ability to breathe while passing through
earth, so you must [hold your breath](ref/misc/hold-your-breath) or use some alternate method to
breathe while using this ability.

## Nimble Walker (Su) {#nimble-walker}

At 20th level, you gain a +5 racial bonus on Reflex saving throws and on
[Acrobatics](ref/skill/acrobatics) checks made to move through a creature's threatened area or
through its space. You also gain the ability to breathe while passing through earth using your
[earth glide](ref/sorcbloodline/kobold-sorcerer#earth-glide) ability.
