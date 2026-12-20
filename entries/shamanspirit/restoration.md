+++
id = "ref/shamanspirit/restoration"
kind = "class_option"
title = "Restoration"
source_ids = ["advanced-class-guide", "healers-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "restoration", path = "json/class_ability_shaman_spirits.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "41"
[[sources]]
publication = "healers-handbook"
page = "27"

[fields]
kind = "class_option"
group = "shaman-spirit"
features = [
  { anchor = "enhanced-cures" },
  { anchor = "life-link" },
  { anchor = "life-sight" },
  { anchor = "shell-of-succor" },
  { anchor = "spirit-boost" },
  { anchor = "channel" },
  { anchor = "healer-s-touch" },
  { anchor = "spirit-of-life" },
]
+++

## Restoration (Life)

**Associated Spirit:** [Life](ref/shamanspirit/life).

A shaman who selects the life spirit appears more vibrant than most mortals. Her skin seems to glow,
and her teeth are a pearly white. When she calls upon one of this spirit's abilities, her eyes and
hair shimmer in the light.

**Spirit Magic Spells:** _[Remove sickness](ref/spell/remove-sickness)_ (UM) (1st),
_[lesser restoration](ref/spell/restoration-lesser)_ (2nd),
_[naturalize poison](ref/spell/neutralize-poison)_ (3rd), _[restoration](ref/spell/restoration)_
(4th), _[breath of life](ref/spell/breath-of-life)_ (5th), _[heal](ref/spell/heal)_ (6th),
_[greater restoration](ref/spell/restoration-greater)_ (7th), _[mass heal](ref/spell/heal-mass)_
(8th), _[true resurrection](ref/spell/true-resurrection)_ (9th).

**Spirit Magic Spell:** _[Remove sickness](ref/spell/remove-sickness)_ (UM) replaces the life
spirit's 1st-level spirit magic spell.

### Hexes

#### Enhanced Cures (Su) {#enhanced-cures}

When the shaman casts a cure spell, the maximum number of hit points healed is based on her shaman
level, not the limit imposed by the spell. For example an 11th-level shaman with this hex can cast
_[cure light wounds](ref/spell/cure-light-wounds)_ to heal 1d8+11 hit points instead of the normal
1d8+5 maximum.

#### Life Link (Su) {#life-link}

The shaman creates a bond between herself and another creature within 30 feet. Each round at the
start of the shaman's turn, if the bonded creature is wounded for 5 or more hit points below its
maximum hit points, it heals 5 hit points and the shaman takes 5 points of damage. The shaman can
have one bond active per shaman level. The bond continues until the bonded creature dies, the shaman
dies, the distance between her and the bonded creature exceeds 100 feet, or the shaman ends it as an
immediate action. If the shaman has multiple bonds active, she can end as many as she wants with the
same immediate action.

#### Life Sight (Ex) {#life-sight}

The shaman can see the states of life, death, and general health of those around her. When she uses
this ability, she can tell whether or not creatures within 30 feet of her that she can see are
living, wounded, dying, or dead. She can also tell if those creatures are confused, disabled,
diseased, nauseated, poisoned sickened or staggered. At 12th level, when using life sight she is
able to sense all nearby living creatures; this functions similar to
[blindsight](ref/umr/blindsight), but only for living creatures within 30 feet of her. The shaman
can use this ability a number of rounds per day equal to her shaman level, but these rounds do not
need to consecutive.

### Replacement Hexes

The following life spirit hexes replace the curse of suffering and deny succor hexes that a shaman
can select from the life spirit.

#### Shell of Succor (Su) {#shell-of-succor}

The shaman surrounds one touched creature with a ward of succoring energy, granting the target a
number of [temporary hit points](ref/rule/temporary-hit-points) equal to her Wisdom bonus + an
additional 1d6 temporary hit points per 2 shaman levels she has (maximum 10d6). These temporary hit
points last a number of minutes equal to the shaman's level.

The target always loses these temporary hit points first, even before other temporary hit points
(including those from a [kineticist's](ref/class/kineticist) [force ward](ref/kinetic/force-ward)
defense wild talent). If an attack deals fewer points of damage than the target's temporary hit
points from this shell of succor ability, it still reduces those temporary hit points but otherwise
counts as a miss for the purpose of abilities that trigger on a hit or a miss. The shaman can use
this hex a number of times per day equal to 1 + her Charisma bonus.

#### Spirit Boost (Su) {#spirit-boost}

Whenever the shaman casts a healing spell that heals a target up to its maximum hit points, any
excess hit points persist for 1 round per shaman level as temporary hit points (up to a maximum
number of temporary hit points equal to the shaman's level).

### Spirit Animal

The shaman's spirit animal appears to be a beautiful and very healthy version of its species, and
seems especially vibrant and full of life. Her animal companion gains
[fast healing](ref/umr/fast-healing) 1 (_Bestiary_ 300); if the spirit animal already has fast
healing, instead its fast healing increases by 1.

### Spirit Ability

#### Channel (Su) {#channel}

The shaman can [channel positive energy](ref/ability/channel-energy) like a cleric, using her shaman
level as her effective cleric level when determining the amount of damage healed (or dealt to
undead) and the DC. The shaman can use this ability a number of times per day equal to 1 + her
Charisma modifier.

### Greater Spirit Ability

#### Healer's Touch (Su) {#healer-s-touch}

The shaman gains a +4 bonus on Heal checks. As a standard action, the shaman can move up to half her
speed and touch up to six dying creatures. Each creature is automatically
[stabilized](ref/misc/stable) without the need of a Heal check.

### True Spirit Ability

The following true spirit ability replaces the quick healing ability of the life spirit.

#### Spirit of Life (Su) {#spirit-of-life}

The shaman's spirit animal transforms into a conduit of life energy able to store succoring magic
that can keep the shaman's allies safe. This allows the spirit animal to cast
_[stabilize](ref/spell/stabilize)_ as a [spell-like ability](ref/umr/spell-like-abilities) at will
using the shaman's level as the spell's caster level. In addition, the shaman can transfer any cure
spell (a spell with "cure" in its name) she casts to her spirit animal as a swift action, provided
that the spirit animal is within 30 feet of her. This functions like
_[imbue with spell ability](ref/spell/imbue-with-spell-ability)_, except a spirit animal can be
imbued with a cure spell of any spell level that its master can cast regardless of the spirit
animal's Intelligence or Wisdom score. The spirit animal can hold the spell indefinitely, but the
shaman cannot prepare a new spell in the imbued spell's spell slot until her spirit animal uses the
spell or it is slain, or until she dismisses the
_[imbue with spell ability](ref/spell/imbue-with-spell-ability)_ effect (a free action).

A spirit animal can be imbued with only one spell at a time in this manner.

If the spirit animal is slain while it is imbued with a cure spell, that spell is lost.

### Manifestation

Upon reaching 20th level, the shaman becomes a perfect channel for life energy. She gains immunity
to bleed, death attacks, and negative energy, as well as to the exhausted, fatigued, nauseated, and
sickened conditions. Ability damage and drain cannot reduce her to below 1 in any ability score. She
automatically succeeds at saving throws against massive damage. When she is reduced to below 0 hit
points, she doesn't die until her negative hit point total exceeds double her Constitution score.
