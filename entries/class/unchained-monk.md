+++
id = "ref/class/unchained-monk"
kind = "class"
title = "Unchained Monk"
aon = "ClassDisplay.aspx?ItemName=Monk%20%28Unchained%29"
source_ids = ["pathfinder-unchained", "chronicle-of-legends"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unchained_monk", path = "json/classes3.json" },
]
[[sources]]
publication = "pathfinder-unchained"
page = "14"
[[sources]]
publication = "chronicle-of-legends"
page = "28-29"

[fields]
kind = "class"
class_type = "unchained"
hit_die = "d10"
skill_ranks = "4 + Int modifier"
features = [
  { anchor = "ac-bonus" },
  { anchor = "bonus-feat", level = 1 },
  { anchor = "flurry-of-blows", level = 1 },
  { anchor = "stunning-fist", level = 1 },
  { anchor = "unarmed-strike", level = 1 },
  { anchor = "evasion", level = 2 },
  { anchor = "fast-movement", level = 3 },
  { anchor = "ki-pool", level = 3 },
  { anchor = "ki-powers", level = 4 },
  { anchor = "still-mind", level = 4 },
  { anchor = "purity-of-body", level = 5 },
  { anchor = "style-strike", level = 5 },
  { anchor = "improved-evasion", level = 9 },
  { anchor = "tongue-of-the-sun-and-moon", level = 13 },
  { anchor = "timeless-body", level = 17 },
  { anchor = "flawless-mind", level = 19 },
  { anchor = "perfect-self", level = 20 },
]
+++

Physical and mental perfection: that is the life goal of every monk. For these skilled warriors,
martial prowess and mental clarity are one and the same. Capable of pummeling foes with both fist
and weapon, monks are among the more versatile combatants on the battlefield. Monks are also able to
harness their ki, a spiritual life force that resides within, allowing them to perform amazing acts
of acrobatics and mystical skill. All of this depends on incredible discipline and focus, and monks
spend their entire lives perfecting these arts.

> **Unchained:** Much of the [monk](ref/class/monk) has been reworked, including its base attack
> bonus, Hit Die, saves, and many of its special abilities. The result is a version of the monk that
> not only is easier to play, but also possesses a great deal more versatility. Flurry of blows is
> now much simpler to use in play. Many of the higher-level abilities of the monk, such as abundant
> step and quivering palm, have been incorporated into the new system of ki powers. As a monk
> advances in level, he can select from a variety of ki powers, allowing the player to truly
> customize his character.

**Alignment:** Any lawful

**Hit Die:** d10

**Starting Wealth:** 1d6 × 10 gp (average 35 gp)

**Skill Points per Level:** 4 + Int modifier

**Class Skills (Str):** Climb, Swim

**Class Skills (Dex):** Acrobatics, Escape Artist, Ride, Stealth

**Class Skills (Int):** Craft (any), Knowledge (history), Knowledge (religion)

**Class Skills (Wis):** Perception, Profession (any), Sense Motive

**Class Skills (Cha):** Intimidate, Perform (any)

### Class Features

|Level|Base Attack Bonus|Fort Save|Ref Save|Will Save|Special|Unarmed Damage|AC Bonus|Fast Movement|
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|1st|+1|+2|+2|+0|Bonus feat, flurry of blows (bonus attack), stunning fist, unarmed strike|1d6|+0|+0 ft.|
|2nd|+2|+3|+3|+0|Bonus feat, evasion|1d6|+0|+0 ft.|
|3rd|+3|+3|+3|+1|Fast movement, ki pool, ki strike (magic)|1d6|+0|+10 ft.|
|4th|+4|+4|+4|+1|Ki power, still mind|1d8|+1|+10 ft.|
|5th|+5|+4|+4|+1|Purity of body, style strike (1/round)|1d8|+1|+10 ft.|
|6th|+6/+1|+5|+5|+2|Bonus feat, ki power|1d8|+1|+20 ft.|
|7th|+7/+2|+5|+5|+2|Ki strike (cold iron/silver)|1d8|+1|+20 ft.|
|8th|+8/+3|+6|+6|+2|Ki power|1d10|+2|+20 ft.|
|9th|+9/+4|+6|+6|+3|Improved evasion, style strike|1d10|+2|+30 ft.|
|10th|+10/+5|+7|+7|+3|Bonus feat, ki power, ki strike (lawful)|1d10|+2|+30 ft.|
|11th|+11/+6/+1|+7|+7|+3|Flurry of blows (bonus attack)|1d10|+2|+30 ft.|
|12th|+12/+7/+2|+8|+8|+4|Ki power|2d6|+3|+40 ft.|
|13th|+13/+8/+3|+8|+8|+4|Style strike, tongue of the sun and moon|2d6|+3|+40 ft.|
|14th|+14/+9/+4|+9|+9|+4|Bonus feat, ki power|2d6|+3|+40 ft.|
|15th|+15/+10/+5|+9|+9|+5|Style strike (2/round)|2d6|+3|+50 ft.|
|16th|+16/+11/+6/+1|+10|+10|+5|Ki power, ki strike (adamantine)|2d8|+4|+50 ft.|
|17th|+17/+12/+7/+2|+10|+10|+5|Style strike, timeless body|2d8|+4|+50 ft.|
|18th|+18/+13/+8/+3|+11|+11|+6|Bonus feat, ki power|2d8|+4|+60 ft.|
|19th|+19/+14/+9/+4|+11|+11|+6|Flawless mind|2d8|+4|+60 ft.|
|20th|+20/+15/+10/+5|+12|+12|+6|Ki power, perfect self|2d10|+5|+60 ft.|

All of the following are class features of the monk.

#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}

Monks are proficient with the club, crossbow (light or heavy), dagger, handaxe, javelin, kama,
nunchaku, quarterstaff, sai, short sword, shortspear, shuriken, siangham, sling, spear, and any
weapon with the [monk](ref/misc/monk) special weapon quality.

Monks are not proficient with any armor or shields.

When wearing armor, using a shield, or carrying a medium or heavy load, a monk loses his AC bonus,
as well as his fast movement and flurry of blows abilities.

#### AC Bonus (Ex) {#ac-bonus}

When unarmored and unencumbered, the monk adds his Wisdom bonus (if any) to his AC and CMD. In
addition, a monk gains a +1 bonus to AC and CMD at 4th level. This bonus increases by 1 for every
four monk levels thereafter, up to a maximum of +5 at 20th level.

These bonuses to AC apply even against touch attacks or when the monk is
[flat-footed](ref/rule/flat-footed). He loses these bonuses when he is immobilized or helpless, when
he wears any armor, when he carries a shield, or when he carries a medium or heavy load.

#### Bonus Feat {#bonus-feat}

At 1st level, 2nd level, and every 4 levels thereafter, a monk can select a bonus feat. These feats
must be taken from the following list: [Catch Off-Guard](ref/feat/catch-off-guard),
[Combat Reflexes](ref/feat/combat-reflexes), [Deflect Arrows](ref/feat/deflect-arrows),
[Dodge](ref/feat/dodge), [Improved Grapple](ref/feat/improved-grapple),
[Scorpion Style](ref/feat/scorpion-style), and [Throw Anything](ref/feat/throw-anything). At 6th
level, the following feats are added to the list: [Gorgon's Fist](ref/feat/gorgons-fist),
[Improved Bull Rush](ref/feat/improved-bull-rush), [Improved Disarm](ref/feat/improved-disarm),
[Improved Feint](ref/feat/improved-feint), [Improved Trip](ref/feat/improved-trip), and
[Mobility](ref/feat/mobility). At 10th level, the following feats are added to the list:
[Improved Critical](ref/feat/improved-critical), [Medusa's Wrath](ref/feat/medusas-wrath),
[Snatch Arrows](ref/feat/snatch-arrows), and [Spring Attack](ref/feat/spring-attack). A monk need
not have any of the prerequisites normally required for these feats to select them.

#### Flurry of Blows (Ex) {#flurry-of-blows}

At 1st level, a monk can make a flurry of blows as a full-attack action. When making a flurry of
blows, the monk can make one additional attack at his highest base attack bonus. This additional
attack stacks with the bonus attacks from _[haste](ref/spell/haste)_ and other similar effects. When
using this ability, the monk can make these attacks with any combination of his unarmed strikes and
weapons that have the monk special weapon quality. He takes no penalty for using multiple weapons
when making a flurry of blows, but he does not gain any additional attacks beyond what's already
granted by the flurry for doing so. (He can still gain additional attacks from a high base attack
bonus, from this ability, and from _[haste](ref/spell/haste)_ and similar effects).

At 11th level, a monk can make an additional attack at his highest base attack bonus whenever he
makes a flurry of blows. This stacks with the first attack from this ability and additional attacks
from _[haste](ref/spell/haste)_ and similar effects.

#### Stunning Fist (Ex) {#stunning-fist}

At 1st level, the monk gains [Stunning Fist](ref/feat/stunning-fist) as a bonus feat, even if he
does not meet the prerequisites. At 4th level, and every 4 levels thereafter, the monk gains the
ability to apply a new condition to the target of his Stunning Fist. This condition replaces
stunning the target for 1 round, and a successful saving throw still negates the effect. At 4th
level, the monk can choose to make the target fatigued. At 8th level, he can make the target
[sickened](ref/misc/sickened) for 1 minute. At 12th level, he can make the target
[staggered](ref/misc/staggered) for 1d6+1 rounds. At 16th level, he can permanently
[blind](ref/misc/blinded) or [deafen](ref/misc/deafened) the target. At 20th level, he can
[paralyze](ref/rule/paralyzed) the target for 1d6+1 rounds. The monk must choose which condition
will apply before the attack roll is made. These effects do not stack with themselves (a creature
fatigued by Stunning Fist cannot become [exhausted](ref/misc/exhausted) if hit by Stunning Fist
again), but additional hits do increase the duration.

#### Unarmed Strike (Ex) {#unarmed-strike}

At 1st level, a monk gains [Improved Unarmed Strike](ref/feat/improved-unarmed-strike) as a bonus
feat. A monk's attacks can be with fists, elbows, knees, and feet. This means that a monk can make
unarmed strikes with his hands full. There is no such thing as an off-hand attack for a monk
striking unarmed. A monk can apply his full Strength bonus on damage rolls for all his unarmed
strikes. A monk's unarmed strikes deal lethal damage, although he can choose to deal nonlethal
damage with no penalty on his attack roll. He can make this choice while grappling as well.

A monk's unarmed strike is treated as both a manufactured weapon and a natural weapon for the
purpose of spells and effects that enhance or improve either manufactured weapons or natural
weapons.

The damage dealt by a monk's unarmed strike is determined by the unarmed damage column on Table 1–2:
Monk. The damage listed is for Medium monks. The damage for Small or Large monks is listed below.

|Level|Damage (Small Monk)|Damage (Large Monk)|
| --- | --- | --- |
|1st–3rd|1d4|1d8|
|4th–7th|1d6|2d6|
|8th–11th|1d8|2d8|
|12th–15th|1d10|3d6|
|16th–19th|2d6|3d8|
|20th|2d8|4d8|

#### Evasion (Ex) {#evasion}

At 2nd level, a monk can avoid damage from many area-effect attacks. If a monk succeeds at a Reflex
saving throw against an attack that normally deals half damage on a successful save, he instead
takes no damage. Evasion can be used only if a monk is wearing light armor or no armor. A
[helpless](ref/misc/helpless) monk does not gain the benefit of evasion.

#### Fast Movement (Ex) {#fast-movement}

At 3rd level, a monk gains an enhancement bonus to his land speed, as shown on Table 1–2. A monk in
armor or carrying a medium or heavy load loses this extra speed.

#### Ki Pool (Su) {#ki-pool}

At 3rd level, a monk gains a pool of ki points, supernatural energy he can use to accomplish amazing
feats. The number of points in a monk's ki pool is equal to 1/2 his monk level + his Wisdom
modifier. As long as he has at least 1 point in his ki pool, he can make a ki strike. At 3rd level,
ki strike allows his unarmed attacks to be treated as magic weapons for the purpose of overcoming
[damage reduction](ref/rule/damage-reduction). At 7th level, his unarmed attacks are also treated as
cold iron and silver for the purpose of overcoming [damage reduction](ref/rule/damage-reduction). At
10th level, his unarmed attacks are also treated as lawful weapons for the purpose of overcoming
[damage reduction](ref/rule/damage-reduction). At 16th level, his unarmed attacks are treated as
[adamantine](ref/eq-material/adamantine) weapons for the purpose of overcoming
[damage reduction](ref/rule/damage-reduction) and bypassing [hardness](ref/rule/breaking-things).

By spending 1 point from his ki pool as a swift action, a monk can make one additional unarmed
strike at his highest attack bonus when making a flurry of blows attack. This bonus attack stacks
with all bonus attacks gained from flurry of blows, as well as those from _[haste](ref/spell/haste)_
and similar effects. A monk gains additional powers that consume points from his ki pool as he gains
levels.

The ki pool is replenished each morning after 8 hours of rest or meditation; these hours do not need
to be consecutive.

#### Ki Powers (Su) {#ki-powers}

At 4th level and every 2 levels thereafter, a monk can select one ki power. These powers allow the
monk to perform amazing feats of mystical power and acrobatic prowess by expending points from his
ki pool. Once a ki power is selected, it cannot be changed. Some ki powers require the monk to be of
a specific level or higher before they can be chosen. Unless otherwise noted, a monk cannot select
an individual ki power more than once.

- [Abundant Step (Su)](ref/kipower/abundant-step)
- [Cobra Breath (Su)](ref/kipower/cobra-breath)
- [Diamond Body (Su)](ref/kipower/diamond-body)
- [Diamond Mind (Su)](ref/kipower/diamond-mind)
- [Diamond Resilience (Ex)](ref/kipower/diamond-resilience)
- [Diamond Soul (Ex)](ref/kipower/diamond-soul)
- [Elemental Fury (Su)](ref/kipower/elemental-fury)
- [Elemental Burst (Su)](ref/kipower/elemental-burst)
- [Empty Body (Su)](ref/kipower/empty-body)
- [Feather Balance (Ex)](ref/kipower/feather-balance)
- [Formless Mastery (Ex)](ref/kipower/formless-mastery)
- [Furious Defense (Ex)](ref/kipower/furious-defense)
- [High Jump (Ex)](ref/kipower/high-jump)
- [Insightful Wisdom (Su)](ref/kipower/insightful-wisdom)
- [Ki Blocker (Su)](ref/kipower/ki-blocker)
- [Ki Guardian (Su)](ref/kipower/ki-guardian)
- [Ki Hurricane (Ex)](ref/kipower/ki-hurricane)
- [Ki Metabolism (Su)](ref/kipower/ki-metabolism)
- [Ki Mount (Su)](ref/kipower/ki-mount)
- [Ki Range (Su)](ref/kipower/ki-range)
- [Ki Visions (Su)](ref/kipower/ki-visions)
- [Ki Volley (Su)](ref/kipower/ki-volley)
- [Light Steps (Ex)](ref/kipower/light-steps)
- [One Touch (Ex)](ref/kipower/one-touch)
- [Qinggong Power (Su)](ref/kipower/qinggong-power)
- [Quivering Palm (Su)](ref/kipower/quivering-palm)
- [Slow Fall (Su)](ref/kipower/slow-fall)
- [Sudden Speed (Su)](ref/kipower/sudden-speed)
- [Water Sprint (Su)](ref/kipower/water-sprint)
- [Wind Jump (Su)](ref/kipower/wind-jump)
- [Wholeness of Body (Su)](ref/kipower/wholeness-of-body)

#### Still Mind (Ex) {#still-mind}

At 4th level, a monk gains a +2 bonus on saving throws against enchantment spells and effects.

#### Purity of Body (Ex) {#purity-of-body}

At 5th level, a monk gains immunity to all diseases, including supernatural and magical diseases.

#### Style Strike (Ex) {#style-strike}

At 5th level, a monk can learn one type of style strike. Whenever he makes a flurry of blows, he can
designate one of his unarmed strikes as a style strike. This attack is resolved as normal, but it
has an additional effect depending on the type of strike chosen. At 9th level, and every 4 levels
thereafter, a monk learns an additional style strike. He must choose which style strike to apply
before the attack roll is made. At 15th level, he can designate up to two of his unarmed strikes
each round as a style strike, and each one can be a different type. The monk can choose from any of
the following strikes.

- [Defensive Spin](ref/stylestrike/defensive-spin)
- [Elbow Smash](ref/stylestrike/elbow-smash)
- [Flying Kick](ref/stylestrike/flying-kick)
- [Foot Stomp](ref/stylestrike/foot-stomp)
- [Hammerblow](ref/stylestrike/hammerblow)
- [Head-Butt](ref/stylestrike/head-butt)
- [Knockback Kick](ref/stylestrike/knockback-kick)
- [Leg Sweep](ref/stylestrike/leg-sweep)
- [Shattering Punch](ref/stylestrike/shattering-punch)
- [Spin Kick](ref/stylestrike/spin-kick)

#### Improved Evasion (Ex) {#improved-evasion}

At 9th level, a monk's evasion ability improves. He still takes no damage on successful Reflex
saving throws against attacks, but henceforth he takes only half damage on failed saves. A helpless
monk does not gain the benefit of improved evasion.

#### Tongue of the Sun and Moon (Ex) {#tongue-of-the-sun-and-moon}

At 13th level, a monk can understand and speak with any living creature, as if under a permanent
_[tongues](ref/spell/tongues)_ effect.

#### Timeless Body (Ex) {#timeless-body}

At 17th level, a monk no longer takes penalties to his ability scores for aging and cannot be
magically [aged](ref/rule/age). Any such penalties that he has already taken, however, remain in
place. Age bonuses still accrue, and the monk still dies of old age when his time is up.

#### Flawless Mind {#flawless-mind}

At 19th level, a monk gains total control over his mental faculties. Whenever he attempts a Will
save, he can roll twice and take the better result. If he fails a Will saving throw against a spell
or effect that has a duration longer than 1 hour, the monk can attempt a new saving throw at the end
of each hour to end the effect.

#### Perfect Self {#perfect-self}

At 20th level, a monk becomes a magical creature. He is forevermore treated as an outsider rather
than a humanoid (or whatever his original creature type was) for the purpose of spells and magical
effects. Additionally, the monk gains damage reduction 10/chaotic, which allows him to ignore the
first 10 points of damage from any attack made by a nonchaotic weapon. Unlike other outsiders, the
monk can still be brought back from the dead as if he were a member of his previous creature type.
Finally, the monk gains the ability to enter a state of perfect calm. During this time, the monk can
take no actions, but he does regain ki at the rate of 1 point per 10 minutes spent at calm. He
cannot use this ability to gain an amount of ki in excess of his maximum.

### Ex-Monks

A monk who becomes nonlawful cannot gain new levels as a monk but retains all monk abilities.

### Alternate Capstones

When a character reaches the 20th level of a class, she gains a powerful class feature or ability,
sometimes referred to as a capstone. The following section provides new capstones for characters to
select at 20th level. A character can select one of the following capstones in place of the capstone
provided by her class. Some capstones are for specific classes, while others are for a range of
classes that qualify for them. In some cases, a capstone specifies what ability it replaces. A
character can't select a new capstone if she has previously traded away her class capstone via an
archetype. Clerics and wizards can receive a capstone at 20th level, despite not having one to begin
with. A character that gains certain abilities may be eligible for capstones other than those listed
below.

**Old Master (Ex)**

At 20th level, the monk has reached the highest levels of his martial arts school. The monk gains
one additional attack at his highest base attack bonus when using flurry of blows, and his dodge
bonus to AC increases by 2.

**Also available:** Old Dog, New Tricks, Ki Sage

### Archetypes

From the noble paladin to the skillful rogue, each class draws upon a central archetype. Yet, beyond
that basic concept exists the potential for innumerable interpretations, details, and refinements;
and some archetypes prove pervasive and exciting enough to see use in play time and time again.

To help players interested in creating iconic fantasy characters, **archetypes** were introduced.
These optional features represent a unique view of what a class deliberately designed to capture a
specific character archetype might become. While the types of options presented for each class
differ, each subsystem is customized to best serve that class, emulate the abilities and talents of
classic fantasy archetypes, and expand players' freedom to design exactly the characters they
desire.

**Black Asp (UC)**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Still Mind

**Description:** The black asps are a sinister order of monks who train as assassins and
infiltrators with no need for weapons to achieve their goals.

**Brazen Disciple (UC)**

**Class:** monk

**Modifies or Replaces:** Class Skills; 1st, 6th-level Bonus Feats; Still Mind; 12th-level Ki Power;
Perfect Self

**Description:** Brazen disciples use deception in their fighting style, and many go a step further,
incorporating fire and smoke both mundane and magical.

**Disciple of Wholeness (UC)**

**Class:** monk

**Modifies or Replaces:** Ki Pool; Purity of Body; 4th, 12th, 14th level Ki Power

**Description:** Disciples of wholeness train to bring themselves and others closer to physical and
spiritual perfection.

**Elemental Monk (UC)**

**Class:** monk

**Modifies or Replaces:** Alignment; Stunning Fist; Bonus Feats; Evasion; Purity of Body; 10th-level
Ki Power; Ki Pool

**Description:** Elemental monks draw inspiration from genies to create their fighting style. Their
adaptability and versatility make them capable of serving as emissaries of elemental balance.

**Invested Regent (UC)**

**Class:** monk

**Modifies or Replaces:** 1st-level Bonus Feat

**Description:** The invested regent can harness a divine spark to perform superhuman stunts,
influence others, and escape injury.

**Lifting Hand (UC)**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Bonus Feats; 12th-level Ki Power

**Description:** When facing a master of the lifting hand, an enemy is likely to find itself sailing
through the air or locked in a tortuous compliance hold.

**Monk of the Mantis (UC)**

**Class:** monk

**Modifies or Replaces:** 2nd, 6th, 10th, 14th, and 18th-level Bonus Feats; 6th, 10th, 12th-level Ki
Powers; Quivering Palm

**Description:** A body contains many points where the flesh, mind, and spirit coincide. A monk of
the mantis is skilled at manipulating these points.

**Perfect Scholar (UC)**

**Class:** monk

**Modifies or Replaces:** Class Skills; Still Mind; 4th-level Ki Power; Tongue of the Sun and Moon;
Perfect Self

**Description:** Perfect scholars, often worshipers of Irori, hone their minds and bodies through
the accumulation of knowledge

**Sage Counselor (UC)**

**Class:** monk

**Modifies or Replaces:** Class Skills; Flurry of Blows; 1st, 2nd, 6th, 10th-level Bonus Feat; Ki
Pool; 4th-level Ki Power

**Description:** Sage counselors are ascetics and mystics who leave the confines of the monastery
walls to advise secular people about spiritual truths and to seek knowledge of the outside world.

**Scaled Fist (UC)**

**Class:** monk

**Modifies or Replaces:** Bonus Feats; Still Mind; 4th, 12th-level Ki Power

**Description:** Scaled fists eschew passive introspection in favor of unshakable confidence.
Steeped in traditions that trace their origins to the warrior-monks who trained under the tutelage
of draconic masters in Tian Xia, scaled fists eschew passive introspection in favor of unshakable
confidence. Scaled fists learn to combine brutal intimidation with the brazen ferocity of an ancient
wyrm to devastate their foes.

**Serpent-Fire Adept (UC)**

**Class:** monk

**Modifies or Replaces:** Class Skills; Stunning Fist; 1st, 2nd, 6th, 10th, 14th, and 18th-level
Bonus Feats; 4th, 8th-level Ki Power

**Description:** A serpent-fire adept embraces the secrets of her chakras and mastery of their
energetic flow.

**Softstrike Monk (UC)**

**Class:** monk

**Modifies or Replaces:** Weapon Proficiency; Unarmed Strike; 6th, 10th-level Bonus Feats; Wholeness
of Body; Quivering Palm; Empty Body

**Description:** Softstrike monks employ a nonlethal but effective form of combat.

**Soul Shepherd (UC)**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Evasion; Improved Evasion; 12th, 16th-level Ki Power

**Description:** Whether studying at the feet of psychopomps or merely imitating the creatures'
philosophy and methods, soul shepherds believe in safeguarding the Cycle of Souls.

**Windstep Master (UC)**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; 4th-level Ki Power; Ki Pool

**Description:** Most monks are agile and fleet of foot, but few can rival a windstep master's
lightness of step.

### Archetypes by Feature

|Archetype|Alignment|Bonus Feats|1st-level Bonus Feat|2nd-level Bonus Feat|6th-level Bonus Feat|10th-level Bonus Feat|14th-level Bonus Feat|18th-level Bonus Feat|Class Skills|Empty Body|Evasion|Improved Evasion|Flurry of Blows|Ki Pool|4th-level Ki Power|6th-level Ki Power|8th-level Ki Power|10th-level Ki Power|12th-level Ki Power|14th-level Ki Power|16th-level Ki Power|Perfect Self|Purity of Body|Quivering Palm|Still Mind|Stunning Fist|Tongue of the Sun and Moon|Unarmed Strike|Weapon Proficiency|Wholeness of Body|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|Black Asp|||||||||||||||||||||||||X|X|||||
|Brazen Disciple|||X||X||||X||||||||||X|||X|||X||||||
|Disciple of Wholeness||||||||||||||X|X||||X|X|||X||||||||
|Elemental Monk|X|X|||||||||X|||X||||X|||||X|||X|||||
|Invested Regent|||X||||||||||||||||||||||||||||
|Lifting Hand||X|||||||||||||||||X|||||||X|||||
|Monk of the Mantis||||X|X|X|X|X||||||||X||X|X|||||X|||||||
|Perfect Scholar|||||||||X||||||X|||||||X|||X||X||||
|Sage Counselor|||X|X|X|X|||X||||X|X|X||||||||||||||||
|Scaled Fist||X|||||||||||||X||||X||||||X||||||
|Serpent-Fire Adept|||X|X|X|X|X|X|X||||||X||X|||||||||X|||||
|Softstrike Monk|||||X|X||||X||||||||||||||X||||X|X|X|
|Soul Shepherd|||||||||||X|X|||||||X||X|||||X|||||
|Windstep Master||||||||||||||X|X|||||||||||X|||||

### Favored Class Bonuses

_The favored class options for the unchained monk are listed on the
[separate class options page](ref/carried/advanced-race-guide/rules/core-races/alternate-racial-rules#favored-class-options)._
