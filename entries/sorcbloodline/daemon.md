+++
id = "ref/sorcbloodline/daemon"
kind = "class_option"
title = "Daemon"
source_ids = ["blood-of-fiends"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "daemon", path = "json/class_ability_sorcerer_bloodlines.json" },
]
access = [
  { who = "ref/race/tiefling", strength = "common" },
]
[[sources]]
publication = "blood-of-fiends"
page = "29"

[fields]
kind = "class_option"
group = "sorcerer-bloodline"
features = [
  { anchor = "bloodline-arcana" },
  { anchor = "wasting-ray", level = 1 },
  { anchor = "daemonic-resistances", level = 3 },
  { anchor = "age-out", level = 9 },
  { anchor = "wound-warp", level = 15 },
  { anchor = "one-with-abaddon", level = 20 },
]
+++

A [daemon](ref/family/daemon) lurks somewhere along your family tree. Your powers derive from these
soul-devouring fiends, who take pleasure and gain power from manipulating mortal frailties like
aging, pestilence, famine, and the horrors of war. Your lineage gives you great insight into how to
exploit the weaknesses of living beings and how to use leeched soul energy to enhance your wicked
abilities. Bonus feats marked with an asterisk (\*) are detailed in the _Advanced Player's Guide_.

**Class Skill:** [Heal](ref/skill/heal).

**Bonus Spells:** _ray of enfeeblement_ (3rd), _touch of idiocy_ (5th), _vampiric touch_ (7th),
_contagion_ (9th), _blight_ (11th), _circle of death_ (13th), _waves of exhaustion_ (15th), _horrid
wilting_ (17th), _soul bind_ (19th).

**Bonus Feats:** [Diehard](ref/feat/diehard), [Endurance](ref/feat/endurance),
[Fast Healer](ref/feat/fast-healer)\*, [Great Fortitude](ref/feat/great-fortitude),
[Heroic Defiance](ref/feat/heroic-defiance)\*, [Heroic Recovery](ref/feat/heroic-recovery)\*,
[Sickening Spell](ref/feat/sickening-spell)\*, [Toughness](ref/feat/toughness).

## Bloodline Arcana {#bloodline-arcana}

Whenever you cast a spell that kills one or more living creatures with an Intelligence score of 3 or
higher, the caster level of any spell you cast in the next round increases by +1 for each creature
your first spell killed. This ability does not stack with other effects that increase your effective
caster level, and you cannot gain a bonus greater than [1/2](ref/misc/fractions-and-rounding) your
Charisma modifier (minimum 1). The second spell you cast must be of an equal or lower level than the
first one.

### Bloodline Powers

Like that of a daemon, your magic derives from painful and lingering death.

## Wasting Ray (Sp) {#wasting-ray}

At 1st level, as a standard action, you can impose either starvation or thirst upon a living
creature you can see within 30 feet. This requires the creature to make a Constitution check each
round (DC 10 + 1 for each previous check) to avoid taking 1d6 points of nonlethal damage. The
creature must continue to make these checks until, as a full-round action, it quenches its thirst or
sates its hunger (see pages 444–445 of the _Pathfinder RPG Core Rulebook_ for more information on
starvation and thirst). You can use this ability a number of times per day equal to 3 + your
Charisma modifier, but can only apply it once every 24 hours to any given creature. Creatures that
do not need to eat are immune to this effect.

## Daemonic Resistances (Ex) {#daemonic-resistances}

At 3rd level, you gain [resist](ref/umr/resistance) acid 5 and a +2 bonus on saving throws made
against poison and death effects. At 9th level, your resistance to acid increases to 10 and your
bonus on saving throws against poison and death effects increases to +4.

## Age Out (Su) {#age-out}

At 9th level, you gain the ability to instantly recover from most harmful effects by temporarily
aging yourself decades in a matter of moments. As a standard action, you can shift your effective
age to the next highest aging step (for example, from adulthood to middle age). Each time you do
this, any debilitating condition or effect currently affecting you that initially allowed a Will or
Fortitude saving throw immediately ends.

When you age yourself in this way, you take the
[normal penalties associated with growing older](ref/rule/age) (see page 169 of the _Core Rulebook_)
but gain none of the benefits. You cannot use this power to age beyond venerable, recover hit point
damage, or remove effects that did not or do not allow a Will or Fortitude saving throw to negate.
You return to your actual age 24 hours after the last time you used this ability, and all penalties
to ability scores as a result of advanced age are then removed.

## Wound Warp (Sp) {#wound-warp}

At 15th level, you gain the ability to travel across the battlefield by literally erupting from the
fatal wounds of deceased creatures. As a standard action once per day, you can teleport to an
unoccupied square adjacent to any dead creature within 10 feet per caster level. Any creatures
adjacent to the square you teleport to take 4d6 points of acid damage as you burst into being and
shower them with acidic bile. Creatures that make successful Reflex saves (DC 10 + 1/2 your sorcerer
level + your Charisma modifier) take half damage.

This ability otherwise functions like _[dimension door](ref/spell/dimension-door)_. At 20th level,
you can use this ability twice per day.

## One with Abaddon (Su) {#one-with-abaddon}

At 20th level, your body embraces the unspeakable power of your daemon lineage. You gain immunity to
acid, death effects, and poison. You also gain DR 5/good or silver and resistance to cold 10,
electricity 10, and fire 10.
