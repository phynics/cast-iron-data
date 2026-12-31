+++
id = "ref/monster/demon-vrock"
kind = "creature"
title = "Vrock (Demon)"
source_ids = ["bestiary", "demons-revisited"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "demon_vrock", path = "json/monsters29.json" },
]
[[sources]]
publication = "bestiary"
page = "69"
[[sources]]
publication = "demons-revisited"
page = "62"

[fields]
kind = "creature"
cr = "9"
creature_type = "outsider"
subtypes = ["chaotic", "demon", "evil", "extraplanar"]
size = "large"
alignment = "chaotic evil"
ac = "22/11/20"
hp = "112~9d10+63"
fortitude = "+13"
reflex = "+10"
will = "+6"
melee = "2 claws +13 (2d6+5), bite +13 (1d8+5), 2 talons +13 (1d6+5)"
special_attacks = "dance of ruin~spores~stunning screech"
abilities = ["21", "15", "25", "14", "16", "16"]
+++

_A cloud of spores and a trail of feathers surrounds this twisted cross between a man and a gigantic
vulture._

::: statblock
Challenge rating: 9
Alignment: Chaotic evil
Initiative: +6
Size: large
Type: outsider
Perception: +23
Senses: Darkvision 60 ft.
Subtype: Chaotic, Demon, Evil, Extraplanar
Experience points: 6,400
:::

### Defense

::: statblock
Armor class: 22
Touch: 11
Flat-footed: 20
AC modifiers: +2 Dex, +11 natural, -1 size
Hit points: 112 (9d10+63)
Fort: +13
Ref: +10
Will: +6
Dr: 10/good
Immune: electricity, poison
Resist: acid 10, cold 10, fire 10
Sr: 20
:::

### Offense

::: statblock
Speed: 30 ft., fly 50 ft. (average)
Melee: 2 claws +13 (2d6+5), bite +13 (1d8+5), 2 talons +13 (1d6+5)
Reach: 10
Space: 10
Spec Att: dance of ruin, spores, stunning screech
:::

::: statblock
title = "Spell-Like Abilities"
Caster level: 12
At will: greater teleport (self plus 50 lbs. of objects only), telekinesis (DC 18)
Per day: 1/day: heroism, mirror image, summon (level 3, 1 vrock 35%)
:::

### Statistics

::: statblock
Ability scores: Str 21, Dex 15, Con 25, Int 14, Wis 16, Cha 16
Base attack bonus: +9
Combat maneuver bonus: +15
Combat maneuver defense: 27
Feats: Cleave, Combat Reflexes, Improved Initiative, Lightning Reflexes, Power Attack
Skills: Fly +12, Intimidate +15, Knowledge (planes) +14, Perception +23, Sense Motive +15, Spellcraft +14, Stealth +10, Survival +15
Racial Modifiers: +8 Perception
Languages: Abyssal, Celestial, Common; [telepathy](ref/umr/telepathy) 100 ft.
:::

### Ecology

::: statblock
Environment: any ([the Abyss](ref/rule/the-abyss))
Organization: solitary, pair, or gang (3-10)
Treasure: Standard
:::

### Special Abilities

**Dance of Ruin (Su)** A vrock can dance and chant as a full-round action-at the end of 3 rounds, a
crackling wave of energy explodes from the vrock, dealing 5d6 points of electricity damage to all
creatures within 100 feet. A DC 17 Reflex save halves this damage. For each additional vrock that
joins in the dance, the damage increases by 5d6 and the DC to avoid the effect increases by +1, to a
maximum of 20d6 when four or more vrocks are dancing (the DC continues to increase with additional
vrocks, but the damage does not). The dance immediately ends and must be started anew if any of the
participating vrocks is slain, stunned, or otherwise prevented from dancing. The save DC is
Charisma-based.

**Spores (Ex)** A vrock can release a cloud of spores from its body once every 3 rounds as a free
action. Adjacent creatures take 1d8 points of damage from the spores, plus 1d4 points of damage per
round for 10 rounds as the spores grow into thick green vines. Although ugly, the vines are harmless
and wither away in 1d4 days if not shaved off before then. The spores can be destroyed by casting
bless on the affected creatures or by sprinkling them with holy water. This attack can also be
halted by effects that remove or provide immunity to disease.

**Stunning Screech (Su)** Once per hour, a vrock can emit a shrill screech. All creatures except
demons within a 30-foot-radius spread must succeed on a DC 21 Fortitude save or be stunned for 1
round. The save DC is Constitution-based.

### Description

Profane champions of the Abyss, vrocks embody all the rage, hatred, and violence of that despicable
realm. As ravenous and grotesquely opportunistic as the scavengers they resemble, vrocks delight in
bloodshed, relishing the sounds and sensations of ripping the still-pulsing entrails from a living
husk.

A typical vrock stands 8 feet tall and weighs 400 pounds. Vrocks generally form from the evil souls
of hateful and wrathful mortals, particularly those who were career criminals, mercenaries, or
assassins.

### Demonic Sporulation

As vrocks grow in power by advancing Hit Dice or gaining class levels, the color and nature of the
spores that infest their bodies can change. Each of the following variant spore attacks replaces the
vrock's existing spores, but does not otherwise increase the vrock's CR - the CR listed for each
variant simply lists the minimum CR required before the vrock can gain the variant in question.
Other variants not listed here could also exist.

**Ebon Spores (CR 11):** These spores quickly slither along the victim's body, seeking out eyes and
ears and lips in an attempt to grow over these parts of the body. Each round for 10 rounds, the
victim must make a Fortitude save (same DC as the vrock's dance of ruin ability) or lose the ability
to speak, go blind, or go deaf (determine effect randomly). After 10 rounds, all conditions caused
by these spores end.

**Pallid Spores (CR 15):** A vrock can only release pallid spores once every 5 rounds. Each round
these pale gray spores grow, the victim must make a Will save (same DC as the vrock's dance of ruin
ability) to avoid becoming dominated by the vrock, as if by _[dominate
monster](ref/spell/dominate-monster)._ This effect ends once the spores cease growing in 10 rounds.

**Scarlet Spores (CR 18):** The vrock can only release its spores once every minute. Scarlet spores
take root in the victim's pores and leech willpower and personality away, inflicting 1 point of
ability drain from Charisma and Wisdom each round for 10 rounds before sloughing off and causing 1d4
points of Constitution drain (this final effect can be avoided entirely if the spore effect is ended
early).

**Family:** [Demon](ref/family/demon)
