+++
id = "ref/domain/healing"
kind = "class_option"
title = "Healing"
aon = "DomainDisplay.aspx?ItemName=Healing"
source_ids = ["core-rulebook", "divine-anthology", "advanced-players-guide", "haunted-heroes-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "healing", path = "json/class_ability_domains3.json" },
]
[[sources]]
publication = "core-rulebook"
page = "44"
[[sources]]
publication = "divine-anthology"
page = "24"
[[sources]]
publication = "advanced-players-guide"
page = "95-96"
[[sources]]
publication = "haunted-heroes-handbook"
page = "8"

[fields]
kind = "class_option"
group = "cleric-domain"
features = [
  { anchor = "rebuke-death" },
  { anchor = "healer-s-blessing", level = 6 },
]
+++

### Deities

Examples include Irori, Pharasma, and Sarenrae.

**Granted Powers:** Your touch staves off pain and death, and your healing magic is particularly
vital and potent.

## Rebuke Death (Sp) {#rebuke-death}

You can touch a living creature as a standard action, healing it for 1d4 points of damage plus 1
[for every two](ref/misc/fractions-and-rounding) cleric levels you possess. You can only use this
ability on a creature that is below 0 hit points. You can use this ability a number of times per day
equal to 3 + your Wisdom modifier.

## Healer’s Blessing (Su) {#healer-s-blessing}

At 6th level, all of your cure spells are treated as if they were empowered, increasing the amount
of damage healed by half (+50%). This does not apply to damage dealt to undead with a cure spell.
This does not stack with the [Empower Spell](ref/feat/empower-spell) metamagic feat.

**Domain Spells:** 1st—_[cure light wounds](ref/spell/cure-light-wounds)_,
2nd—_[cure moderate wounds](ref/spell/cure-moderate-wounds)_,
3rd—_[cure serious wounds](ref/spell/cure-serious-wounds)_,
4th—_[cure critical wounds](ref/spell/cure-critical-wounds)_,
5th—_[breath of life](ref/spell/breath-of-life)_, 6th—_[heal](ref/spell/heal)_,
7th—_[regenerate](ref/spell/regenerate)_,
8th—_[mass cure critical wounds](ref/spell/cure-critical-wounds-mass)_,
9th—_[mass heal](ref/spell/heal-mass)_.

## Medicine Subdomain {#sec-medicine-subdomain}

The general [Acolyte of Apocrypha](ref/trait/acolyte-of-apocrypha) access rule is on Divine
Anthology p. 22.

**Example Apocrypha (Immonhiel):** Following an internecine bout of sectarian violence thousands of
years ago, Rahadoum banned all religious expression in its borders, including divine spellcasting.
Most who defy this law do so in secret, including a small cult of Immonhiel's priests who recently
infiltrated Azir's poorest districts. Referring to themselves as the Silent Surgeons, these faithful
willingly eschew holy symbols, spellcasting, and proselytization, yet dedicate themselves to
nonmagically healing any who ask. These disciples believe that through selfless dedication to others
and personal hardship they can heal Rahadoum's emotional scars and convince the country to
acknowledge the gods once more.

**Associated Domain:** Healing.

**Associated Deities:** Dalenydra, Immonhiel, Irori, Korada, Qi Zhong, Sarenrae.

**Replacement Power:** The following granted power replaces the rebuke death power of the Healing
domain.

**Blessed Surgery (Su):** Your divine patron guides your healing hands, allowing you to perform
minor miracles with mundane cures. You can use this ability as a free action when using the Heal
skill in order to roll the check twice and take the higher result. When you're using this ability,
any use of the Heal skill requiring 1 hour instead takes at most 1 minute. You can use this ability
a number of times per day equal to 3 + your Wisdom modifier.

**Replacement Domain Spells:** 1st—_[diagnose disease](ref/spell/diagnose-disease)_ UM,
2nd—_[placebo effect](ref/spell/placebo-effect)_ OA.

## Restoration Subdomain {#sec-restoration-subdomain}

**Associated Domain:** Healing.

**Replacement Power:** The following granted power replaces the rebuke death power of the Healing
domain.

**Restorative Touch (Su):** You can touch a creature, letting the healing power of your deity flow
through you to relieve the creature of a minor condition. Your touch can remove the
[dazed](ref/misc/dazed), [fatigued](ref/misc/fatigued), [shaken](ref/misc/shaken),
[sickened](ref/misc/sickened), or [staggered](ref/misc/staggered) condition. You choose which
condition is removed. You can use this ability a number of times per day equal to 3 + your Wisdom
modifier.

**Replacement Domain Spells:** 2nd—_[remove disease](ref/spell/remove-disease)_,
4th—_[neutralize poison](ref/spell/neutralize-poison)_,
5th—_[break enchantment](ref/spell/break-enchantment)_.

## Resurrection Subdomain {#sec-resurrection-subdomain}

**Associated Domain:** Healing.

**Replacement Power:** The following granted power replaces the healer's blessing power of the
Healing domain.

**Gift of Life (Su):** At 8th level, you can touch a creature that has died within the past minute
to grant it a few moments of life. The dead creature returns to life for a number of rounds equal to
your cleric level. Creatures returned to life in this way have a number of hit points equal to half
your cleric level, and continue to be affected by any still-active spells, conditions, or
afflictions present at the time of their death. At the end of this time, the creature dies again.
The creature is free to act as it sees fit during this time. You are granted no control over it. You
can use this power once per day at 8th level, plus one additional time per day for every four levels
beyond 8th.

**Replacement Domain Spells:** 5th—_[raise dead](ref/spell/raise-dead)_,
7th—_[resurrection](ref/spell/resurrection)_,
9th—_[true resurrection](ref/spell/true-resurrection)_.

## Variant Domain Powers {#sec-variant-domain-powers}

Presented below are brief notes on six faiths of the Inner Sea region well known for their specific
stances for or against spiritual possession and supernatural hauntings. In addition, each featured
faith is given a variant domain power for one domain granted by the deity. A cleric (or any other
character capable of selecting a domain) who worships the deity in question can choose to gain the
variant domain power upon first gaining the domain in question, but the choice to replace the domain
power must be made immediately upon gaining access to that domain and cannot be changed thereafter.

#### Irori

Through [Irori's](ref/faith/irori) teachings, impurities in oneself and in the world are overcome.
Irori's followers are some of the most self-disciplined of Golarion's faithful, believing that
knowledge is the best weapon one can wield against the shackles of possession. They rarely directly
involve themselves in battling those intruding forces, instead hoping the afflicted can overcome
their situations through their own force of will. Haunts are the one exception to this mantra of
nonintervention. As spirits beyond the mortal cycle, haunts are often targeted by the servants of
Irori as being stains on the delicate fabric of the world.

**Exorcise Haunt (Sp):** You can emit a [burst](ref/misc/burst) of positive energy as a standard
action. Any haunt within 15 feet of you takes 1d8 points of damage plus 1 for every 2 cleric levels
you have. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

This replaces the rebuke death domain power of the Healing domain.
