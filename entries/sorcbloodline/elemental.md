+++
id = "ref/sorcbloodline/elemental"
kind = "class_option"
title = "Elemental"
source_ids = ["core-rulebook", "ultimate-magic", "blood-of-the-elements"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "elemental", path = "json/class_ability_sorcerer_bloodlines.json" },
]
[[sources]]
publication = "core-rulebook"
page = "75"
[[sources]]
publication = "ultimate-magic"
page = "72"
[[sources]]
publication = "blood-of-the-elements"
page = "15"

[fields]
kind = "class_option"
group = "sorcerer-bloodline"
features = [
  { anchor = "bloodline-arcana" },
  { anchor = "elemental-ray", level = 1 },
  { anchor = "elemental-resistance", level = 3 },
  { anchor = "elemental-blast", level = 9 },
  { anchor = "elemental-movement", level = 15 },
  { anchor = "elemental-body", level = 20 },
]
+++

The power of the elements resides in you, and at times you can hardly control its fury. This
influence comes from an elemental outsider in your family history or a time when you or your
relatives were exposed to a powerful elemental force.

**Class Skill:** [Knowledge (planes)](ref/skill/knowledge-planes).

**Bonus Spells:** _[burning hands](ref/spell/burning-hands)_\* (3rd),
_[scorching ray](ref/spell/scorching-ray)_\* (5th),
_[protection from energy](ref/spell/protection-from-energy)_ (7th),
_[elemental body I](ref/spell/elemental-body-1)_ (9th),
_[elemental body II](ref/spell/elemental-body-2)_ (11th),
_[elemental body III](ref/spell/elemental-body-3)_ (13th),
_[elemental body IV](ref/spell/elemental-body-4)_ (15th),
_[summon monster VIII](ref/spell/summon-monster-8)_ (elementals only) (17th),
_[elemental swarm](ref/spell/elemental-swarm)_ (19th).

\*These spells always deal a type of damage determined by your element. In addition, the subtype of
these spells changes to match the energy type of your element.

**Bonus Feats:** [Dodge](ref/feat/dodge), [Empower Spell](ref/feat/empower-spell),
[Great Fortitude](ref/feat/great-fortitude), [Improved Initiative](ref/feat/improved-initiative),
[Lightning Reflexes](ref/feat/lightning-reflexes), [Power Attack](ref/feat/power-attack),
[Skill Focus](ref/feat/skill-focus) (Knowledge \[planes\]),
[Weapon Finesse](ref/feat/weapon-finesse).

## Bloodline Arcana {#bloodline-arcana}

Whenever you cast a spell that deals energy damage, you can change the type of damage to match the
type of your bloodline. This also changes the spell's type to match the type of your bloodline.

### Bloodline Powers

One of the four elements infuses your being, and you can draw upon its power in times of need. At
first level, you must select one of the four elements: air, earth, fire, or water. This choice
cannot be changed. A number of your abilities grant resistances and deal damage based on your
element, as noted below.

|Element|Energy Type|Elemental Movement|
| --- | --- | --- |
|Air|Electricity|Fly 60 feet (average)|
|Earth|Acid|Burrow 30 feet|
|Fire|Fire|+30 feet base speed|
|Water|Cold|Swim 60 feet|

## Elemental Ray (Sp) {#elemental-ray}

Starting at 1st level, you can unleash an elemental ray as a standard action, targeting any foe
within 30 feet as a ranged touch attack. This ray deals 1d6 points of damage of your energy type + 1
[for every two](ref/misc/fractions-and-rounding) sorcerer levels you possess. You can use this
ability a number of times per day equal to 3 + your Charisma modifier.

## Elemental Resistance (Ex) {#elemental-resistance}

At 3rd level, you gain energy [resistance](ref/umr/resistance) 10 against your energy type. At 9th
level, your energy resistance increases to 20.

## Elemental Blast (Sp) {#elemental-blast}

At 9th level, you can unleash a blast of elemental power once per day. This 20-foot-radius
[burst](ref/misc/burst) does 1d6 points of damage of your energy type per sorcerer level. Those
caught in the area of your blast receive a Reflex save for half damage. Creatures that fail their
saves gain vulnerability to your energy type until the end of your next turn. The DC of this save is
equal to 10 + [1/2](ref/misc/fractions-and-rounding) your sorcerer level + your Charisma modifier.
At 9th level, you can use this ability once per day. At 17th level, you can use this ability twice
per day. At 20th level, you can use this ability three times per day. This power has a range of 60
feet.

## Elemental Movement (Su) {#elemental-movement}

At 15th level, you gain a special movement type or bonus. This ability is based on your chosen
element, as indicated on the above chart.

## Elemental Body (Su) {#elemental-body}

At 20th level, elemental power surges through your body. You gain immunity to sneak attacks,
critical hits, and damage from your energy type.

## Primal (Wildblooded Mutation) {#sec-primal-wildblooded-mutation}

Your powers are attuned to the concentrated core of the elemental plane.

**Associated Bloodline:** Elemental.

**Bloodline Arcana:** Whenever you cast a spell with an energy descriptor that matches your
elemental bloodline's energy type, that spell deals +1 point of damage per die rolled.

**Bloodline Powers:** You can infuse raw energy into your summoned minions.

**Elementalist Summoning (Su):** At 9th level, whenever you summon a creature, it gains energy
[resistance](ref/umr/resistance) 10 against the energy type that matches your elemental bloodline
(if it already has such resistance, its resistance increases by +5), and its natural attacks deal an
additional 1d6 points of damage of the same energy type. This bloodline power replaces elemental
blast.

## Lifewater (Wildblooded Mutation) {#sec-lifewater-wildblooded-mutation}

Your soul is infused with the restorative and life-giving powers of elemental water.

**Associated Bloodline:** Elemental (water).

**Bloodline Arcana:** Anytime you cast a spell with the cold or water descriptor, you gain a number
of [temporary hit points](ref/rule/temporary-hit-points) equal to the level of the spell cast. You
can grant up to half of these temporary hit points to an adjacent ally, in which case you gain the
remaining temporary hit points. These temporary hit points last 1 minute.

**Bloodline Powers:** Your powers are revitalizing rather than destructive.

**Lifewater Stream (Su):** At 9th level, once per day, you can unleash a surge of restorative
elemental water that aids your allies. This ability affects creatures in a 30-foot line extending
from your palm, and you can select one of the following conditions to remove from the affected
creatures: fatigued, shaken, or sickened. Creatures affected by a more extreme version of the chosen
condition (such as exhausted for fatigued, frightened for shaken, and nauseated for sickened) have
their condition reduced to the less extreme version. At 17th level, you can use this ability twice
per day, and you can choose from the following additional conditions: blinded, deafened, dazed, and
staggered. At 20th level, you can use this ability three times per day. This bloodline power
replaces elemental blast.
