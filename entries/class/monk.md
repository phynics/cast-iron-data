+++
id = "ref/class/monk"
kind = "class"
title = "Monk"
aon = "ClassDisplay.aspx?ItemName=Monk"
source_ids = ["core-rulebook", "chronicle-of-legends", "advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "monk", path = "json/classes5.json" },
]
[[sources]]
publication = "core-rulebook"
page = "56"
[[sources]]
publication = "chronicle-of-legends"
page = "28-29"
[[sources]]
publication = "advanced-players-guide"
page = "72"

[fields]
kind = "class"
class_type = "core"
hit_die = "d8"
skill_ranks = "4 + Int modifier"
features = [
  { anchor = "ac-bonus" },
  { anchor = "flurry-of-blows", level = 1 },
  { anchor = "unarmed-strike", level = 1 },
  { anchor = "bonus-feat", level = 1 },
  { anchor = "stunning-fist", level = 1 },
  { anchor = "evasion", level = 2 },
  { anchor = "fast-movement", level = 3 },
  { anchor = "maneuver-training", level = 3 },
  { anchor = "still-mind", level = 3 },
  { anchor = "ki-pool", level = 4 },
  { anchor = "slow-fall", level = 4 },
  { anchor = "high-jump", level = 5 },
  { anchor = "purity-of-body", level = 5 },
  { anchor = "wholeness-of-body", level = 7 },
  { anchor = "improved-evasion", level = 9 },
  { anchor = "diamond-body", level = 11 },
  { anchor = "abundant-step", level = 12 },
  { anchor = "diamond-soul", level = 13 },
  { anchor = "quivering-palm", level = 15 },
  { anchor = "timeless-body", level = 17 },
  { anchor = "tongue-of-the-sun-and-moon", level = 17 },
  { anchor = "empty-body", level = 19 },
  { anchor = "perfect-self", level = 20 },
]
+++

For the truly exemplary, martial skill transcends the battlefield - it is a lifestyle, a doctrine, a
state of mind. These warrior-artists search out methods of battle beyond swords and shields, finding
weapons within themselves just as capable of crippling or killing as any blade. These monks (so
called since they adhere to ancient philosophies and strict martial disciplines) elevate their
bodies to become weapons of war, from battle-minded ascetics to self-taught brawlers. Monks tread
the path of discipline, and those with the will to endure that path discover within themselves not
what they are, but what they are meant to be.

**Role:** Monks excel at overcoming even the most daunting perils, striking where it's least
expected, and taking advantage of enemy vulnerabilities. Fleet of foot and skilled in combat, monks
can navigate any battlefield with ease, aiding allies wherever they are needed most.

**Alignment:** Any lawful

**Hit Die:** d8

**Starting Wealth:** 1d6 × 10 gp (average 35 gp)

**Skill Points per Level:** 4 + Int modifier

**Class Skills (Str):** Climb, Swim

**Class Skills (Dex):** Acrobatics, Escape Artist, Ride, Stealth

**Class Skills (Int):** Craft (any), Knowledge (history), Knowledge (religion)

**Class Skills (Wis):** Perception, Profession (any), Sense Motive

**Class Skills (Cha):** Intimidate, Perform (any)

### Class Features

|Level|Base Attack Bonus|Fort Save|Ref Save|Will Save|Special|Flurry of Blows Attack Bonus|Unarmed Damage\*|AC Bonus|Fast Movement|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|1st|+0|+2|+2|+2|Bonus feat, flurry of blows, stunning fist, unarmed strike|-1/-1|1d6|+0|+0 ft.|
|2nd|+1|+3|+3|+3|Bonus feat, evasion|+0/+0|1d6|+0|+0 ft.|
|3rd|+2|+3|+3|+3|Fast movement, maneuver training, still mind|+1/+1|1d6|+0|+10 ft.|
|4th|+3|+4|+4|+4|_Ki_ pool (magic), slow fall 20 ft.|+2/+2|1d8|+1|+10 ft.|
|5th|+3|+4|+4|+4|High jump, purity of body|+3/+3|1d8|+1|+10 ft.|
|6th|+4|+5|+5|+5|Bonus feat, slow fall 30 ft.|+4/+4/-1|1d8|+1|+20 ft.|
|7th|+5|+5|+5|+5|_Ki_ pool (cold iron/silver), wholeness of body|+5/+5/+0|1d8|+1|+20 ft.|
|8th|+6/+1|+6|+6|+6|Slow fall 40 ft.|+6/+6/+1/+1|1d10|+2|+20 ft.|
|9th|+6/+1|+6|+6|+6|Improved evasion|+7/+7/+2/+2|1d10|+2|+30 ft.|
|10th|+7/+2|+7|+7|+7|Bonus feat, _ki_ pool (lawful), slow fall 50 ft.|+8/+8/+3/+3|1d10|+2|+30 ft.|
|11th|+8/+3|+7|+7|+7|Diamond body|+9/+9/+4/+4/-1|1d10|+2|+30 ft.|
|12th|+9/+4|+8|+8|+8|Abundant step, slow fall 60 ft.|+10/+10/+5/+5/+0|2d6|+3|+40 ft.|
|13th|+9/+4|+8|+8|+8|Diamond soul|+11/+11/+6/+6/+1|2d6|+3|+40 ft.|
|14th|+10/+5|+9|+9|+9|Bonus feat, slow fall 70 ft.|+12/+12/+7/+7/+2|2d6|+3|+40 ft.|
|15th|+11/+6/+1|+9|+9|+9|Quivering palm|+13/+13/+8/+8/+3/+3|2d6|+3|+50 ft.|
|16th|+12/+7/+2|+10|+10|+10|_Ki_ pool (adamantine), slow fall 80 ft.|+14/+14/+9/+9/+4/+4/-1|2d8|+4|+50 ft.|
|17th|+12/+7/+2|+10|+10|+10|Timeless body, tongue of the sun and moon|+15/+15/+10/+10/+5/+5/+0|2d8|+4|+50 ft.|
|18th|+13/+8/+3|+11|+11|+11|Bonus feat, slow fall 90 ft.|+16/+16/+11/+11/+6/+6/+1|2d8|+4|+60 ft.|
|19th|+14/+9/+4|+11|+11|+11|Empty body|+17/+17/+12/+12/+7/+7/+2|2d8|+4|+60 ft.|
|20th|+15/+10/+5|+12|+12|+12|Perfect self, slow fall any distance|+18/+18/+13/+13/+8/+8/+3|2d10|+5|+60 ft.|

\* The value shown is for Medium monks. See below for Small or Large monk damage.

All of the following are class features of the monk.

#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}

Monks are proficient with the club, crossbow (light or heavy), dagger, handaxe, javelin, kama,
nunchaku, quarterstaff, sai, shortspear, short sword, shuriken, siangham, sling, and spear.

Monks are not proficient with any armor or shields.

When wearing armor, using a shield, or carrying a medium or heavy load, a monk loses his AC bonus,
as well as his fast movement and flurry of blows abilities.

#### AC Bonus (Ex) {#ac-bonus}

When unarmored and unencumbered, the monk adds his Wisdom bonus (if any) to his AC and his CMD. In
addition, a monk gains a +1 bonus to AC and CMD at 4th level. This bonus increases by 1 for every
four monk levels thereafter, up to a maximum of +5 at 20th level.

These bonuses to AC apply even against touch attacks or when the monk is
[flat-footed](ref/rule/flat-footed). He loses these bonuses when he is immobilized or
[helpless](ref/misc/helpless), when he wears any armor, when he carries a shield, or when he carries
a medium or heavy load.

#### Flurry of Blows (Ex) {#flurry-of-blows}

Starting at 1st level, a monk can make a flurry of blows as a full-attack action. When doing so, he
may make one additional attack, taking a -2 penalty on all of his attack rolls, as if using the
[Two-Weapon Fighting](ref/feat/two-weapon-fighting) feat. These attacks can be any combination of
unarmed strikes and attacks with a monk special weapon (he does not need to use two weapons to
utilize this ability). For the purpose of these attacks, the monk's base attack bonus from his monk
class levels is equal to his monk level. For all other purposes, such as qualifying for a feat or a
prestige class, the monk uses his normal base attack bonus.

At 8th level, the monk can make two additional attacks when he uses flurry of blows, as if using
[Improved Two-Weapon Fighting](ref/feat/improved-two-weapon-fighting) (even if the monk does not
meet the prerequisites for the feat).

At 15th level, the monk can make three additional attacks using flurry of blows, as if using
[Greater Two-Weapon Fighting](ref/feat/greater-two-weapon-fighting) (even if the monk does not meet
the prerequisites for the feat).

A monk applies his full Strength bonus to his damage rolls for all successful attacks made with
flurry of blows, whether the attacks are made with an off-hand or with a weapon wielded in both
hands. A monk may substitute [disarm](ref/rule/disarm), [sunder](ref/rule/sunder), and
[trip](ref/rule/trip) combat maneuvers for unarmed attacks as part of a flurry of blows. A monk
cannot use any weapon other than an unarmed strike or a special monk weapon as part of a flurry of
blows. A monk with natural weapons cannot use such weapons as part of a flurry of blows, nor can he
make natural attacks in addition to his flurry of blows attacks.

#### Unarmed Strike {#unarmed-strike}

At 1st level, a monk gains [Improved Unarmed Strike](ref/feat/improved-unarmed-strike) as a bonus
feat. A monk's attacks may be with fist, elbows, knees, and feet. This means that a monk may make
unarmed strikes with his hands full. There is no such thing as an off-hand attack for a monk
striking unarmed. A monk may thus apply his full Strength bonus on damage rolls for all his unarmed
strikes.

Usually a monk's unarmed strikes deal lethal damage, but he can choose to deal nonlethal damage
instead with no penalty on his attack roll. He has the same choice to deal lethal or nonlethal
damage while grappling.

A monk's unarmed strike is treated as both a manufactured weapon and a natural weapon for the
purpose of spells and effects that enhance or improve either manufactured weapons or natural
weapons.

A monk also deals more damage with his unarmed strikes than a normal person would, as shown above on
Table 3–10. The unarmed damage values listed on Table 3–10 is for Medium monks. A Small monk deals
less damage than the amount given there with his unarmed attacks, while a Large monk deals more
damage; see Small or Large Monk Unarmed Damage on the table given below.

|Level|Damage (Small Monk)|Damage (Large Monk)|
| --- | --- | --- |
|1st–3rd|1d4|1d8|
|4th–7th|1d6|2d6|
|8th–11th|1d8|2d8|
|12th–15th|1d10|3d6|
|16th–19th|2d6|3d8|
|20th|2d8|4d8|

#### Bonus Feat {#bonus-feat}

At 1st level, 2nd level, and every 4 levels thereafter, a monk may select a bonus feat. These feats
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

#### Stunning Fist (Ex) {#stunning-fist}

At 1st level, the monk gains [Stunning Fist](ref/feat/stunning-fist) as a bonus feat, even if he
does not meet the prerequisites. At 4th level, and every 4 levels thereafter, the monk gains the
ability to apply a new condition to the target of his Stunning Fist. This condition replaces
stunning the target for 1 round, and a successful saving throw still negates the effect. At 4th
level, he can choose to make the target fatigued. At 8th level, he can make the target
[sickened](ref/misc/sickened) for 1 minute. At 12th level, he can make the target
[staggered](ref/misc/staggered) for 1d6+1 rounds. At 16th level, he can permanently
[blind](ref/misc/blinded) or [deafen](ref/misc/deafened) the target. At 20th level, he can
[paralyze](ref/rule/paralyzed) the target for 1d6+1 rounds. The monk must choose which condition
will apply before the attack roll is made. These effects do not stack with themselves (a creature
sickened by Stunning Fist cannot become nauseated if hit by Stunning Fist again), but additional
hits do increase the duration.

#### Evasion (Ex) {#evasion}

At 2nd level or higher, a monk can avoid even magical and unusual attacks with great agility. If a
monk makes a successful Reflex saving throw against an attack that normally deals half damage on a
successful save, he instead takes no damage. Evasion can be used only if a monk is wearing light
armor or no armor. A [helpless](ref/misc/helpless) monk does not gain the benefit of evasion.

#### Fast Movement (Ex) {#fast-movement}

At 3rd level, a monk gains an enhancement bonus to his base speed, as shown on Table 3–10. A monk in
armor or carrying a medium or heavy load loses this extra speed.

#### Maneuver Training (Ex) {#maneuver-training}

At 3rd level, a monk uses his monk level in place of his base attack bonus when calculating his
Combat Maneuver Bonus. Base attack bonuses granted from other classes are unaffected and are added
normally.

#### Still Mind (Ex) {#still-mind}

A monk of 3rd level or higher gains a +2 bonus on saving throws against enchantment spells and
effects.

#### Ki Pool (Su) {#ki-pool}

At 4th level, a monk gains a pool of ki points, supernatural energy he can use to accomplish amazing
feats. The number of points in a monk's ki pool is equal to 1/2 his monk level + his Wisdom
modifier. As long as he has at least 1 point in his ki pool, he can make a ki strike. At 4th level,
ki strike allows his unarmed attacks to be treated as magic weapons for the purpose of overcoming
[damage reduction](ref/rule/damage-reduction). At 7th level, his unarmed attacks are also treated as
cold iron and silver for the purpose of overcoming [damage reduction](ref/rule/damage-reduction). At
10th level, his unarmed attacks are also treated as lawful weapons for the purpose of overcoming
[damage reduction](ref/rule/damage-reduction). At 16th level, his unarmed attacks are treated as
[adamantine](ref/eq-material/adamantine) weapons for the purpose of overcoming
[damage reduction](ref/rule/damage-reduction) and bypassing [hardness](ref/rule/breaking-things).

By spending 1 point from his ki pool, a monk can make one additional attack at his highest attack
bonus when making a flurry of blows attack. In addition, he can spend 1 point to increase his base
speed by 20 feet for 1 round. Finally, a monk can spend 1 point from his ki pool to give himself a
+4 dodge bonus to AC for 1 round. Each of these powers is activated as a swift action. A monk gains
additional powers that consume points from his ki pool as he gains levels.

The ki pool is replenished each morning after 8 hours of rest or meditation; these hours do not need
to be consecutive.

#### Slow Fall (Ex) {#slow-fall}

At 4th level or higher, a monk within arm's reach of a wall can use it to slow his descent. When
first gaining this ability, he takes damage as if the fall were 20 feet shorter than it actually is.
The monk's ability to slow his fall (that is, to reduce the effective distance of the fall when next
to a wall) improves with his monk level until at 20th level he can use a nearby wall to slow his
descent and fall any distance without harm.

#### High Jump (Ex) {#high-jump}

At 5th level, a monk adds his level to all Acrobatics checks made to jump, both for vertical jumps
and horizontal jumps. In addition, he always counts as having a running start when making jump
checks using Acrobatics. By spending 1 point from his ki pool as a swift action, a monk gains a +20
bonus on Acrobatics checks made to jump for 1 round.

#### Purity of Body (Ex) {#purity-of-body}

At 5th level, a monk gains immunity to all diseases, including supernatural and magical diseases.

#### Wholeness of Body (Su) {#wholeness-of-body}

At 7th level or higher, a monk can heal his own wounds as a standard action. He can heal a number of
hit points of damage equal to his monk level by using 2 points from his ki pool.

#### Improved Evasion (Ex) {#improved-evasion}

At 9th level, a monk's evasion ability improves. He still takes no damage on a successful Reflex
saving throw against attacks, but henceforth he takes only half damage on a failed save. A helpless
monk does not gain the benefit of improved evasion.

#### Diamond Body (Su) {#diamond-body}

At 11th level, a monk gains immunity to poisons of all kinds.

#### Abundant Step (Su) {#abundant-step}

At 12th level or higher, a monk can slip magically between spaces, as if using the spell
_[dimension door](ref/spell/dimension-door)_. Using this ability is a move action that consumes 2
points from his ki pool. His caster level for this effect is equal to his monk level. He cannot take
other creatures with him when he uses this ability.

#### Diamond Soul (Ex) {#diamond-soul}

At 13th level, a monk gains [spell resistance](ref/rule/spell-resistance) equal to his current monk
level + 10. In order to affect the monk with a spell, a spellcaster must get a result on a caster
level check (1d20 + caster level) that equals or exceeds the monk's spell resistance.

#### Quivering Palm (Su) {#quivering-palm}

Starting at 15th level, a monk can set up vibrations within the body of another creature that can
thereafter be fatal if the monk so desires. He can use this quivering palm attack once per day, and
he must announce his intent before making his attack roll. Creatures immune to critical hits cannot
be affected. Otherwise, if the monk strikes successfully and the target takes damage from the blow,
the quivering palm attack succeeds. Thereafter, the monk can try to slay the victim at any later
time, as long as the attempt is made within a number of days equal to his monk level. To make such
an attempt, the monk merely wills the target to die (a free action), and unless the target makes a
Fortitude saving throw (DC 10 + 1/2 the monk's level + the monk's Wis modifier), it dies. If the
saving throw is successful, the target is no longer in danger from that particular quivering palm
attack, but it may still be affected by another one at a later time. A monk can have no more than 1
quivering palm in effect at one time. If a monk uses quivering palm while another is still in
effect, the previous effect is negated.

#### Timeless Body (Ex) {#timeless-body}

At 17th level, a monk no longer takes penalties to his ability scores for aging and cannot be
magically [aged](ref/rule/age). Any such penalties that he has already taken, however, remain in
place. Age bonuses still accrue, and the monk still dies of old age when his time is up.

#### Tongue of the Sun and Moon (Ex) {#tongue-of-the-sun-and-moon}

A monk of 17th level or higher can speak with any living creature.

#### Empty Body (Su) {#empty-body}

At 19th level, a monk gains the ability to assume an ethereal state for 1 minute as though using the
spell _[etherealness](ref/spell/etherealness)._ Using this ability is a move action that consumes 3
points from his ki pool. This ability only affects the monk and cannot be used to make other
creatures ethereal.

#### Perfect Self {#perfect-self}

At 20th level, a monk becomes a magical creature. He is forevermore treated as an
[outsider](ref/type/outsider) rather than as a humanoid (or whatever the monk's creature type was)
for the purpose of spells and magical effects. Additionally, the monk gains damage reduction
10/chaotic, which allows him to ignore the first 10 points of damage from any attack made by a
nonchaotic weapon or by any natural attack made by a creature that doesn't have similar damage
reduction. Unlike other outsiders, the monk can still be brought back from the dead as if he were a
member of his previous creature type.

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
one additional attack at his highest base attack bonus when using _flurry of blows,_ and his dodge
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

**Black Asp**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Still Mind

**Description:** The black asps are a sinister order of monks who train as assassins and
infiltrators with no need for weapons to achieve their goals.

**Brazen Disciple**

**Class:** monk

**Modifies or Replaces:** Class Skills; 1st, 6th-level Bonus Feats; Still Mind; Abundant Step;
Perfect Self

**Description:** Brazen disciples use deception in their fighting style, and many go a step further,
incorporating fire and smoke both mundane and magical.

**Disciple of Wholeness**

**Class:** monk

**Modifies or Replaces:** Ki Pool; Purity of Body; Diamond Body; Diamond Soul

**Description:** Disciples of wholeness train to bring themselves and others closer to physical and
spiritual perfection.

**Drunken Master**

**Class:** monk

**Modifies or Replaces:** Still Mind; Purity of Body; Diamond Body; Diamond Soul; Empty Body

**Description:** The drunken master finds perfection through excess.

**Elemental Monk**

**Class:** monk

**Modifies or Replaces:** Alignment; Stunning Fist; Bonus Feats; Evasion; Purity of Body; Diamond
Body; Ki Pool

**Description:** Elemental monks draw inspiration from genies to create their fighting style. Their
adaptability and versatility make them capable of serving as emissaries of elemental balance.

**Far Strike Monk**

**Class:** monk

**Modifies or Replaces:** Weapon/Armor Proficiencies; Flurry of Blows; Bonus Feats; Stunning Fist;
Still Mind; Purity of Body; Diamond Body

**Description:** Far strike monks are masters of thrown weapons, from shuriken to throwing axes to
spears.

**Flowing Monk**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; 2nd-level Bonus Feat; Fast Movement; Purity of Body;
Diamond Body; Quivering Palm

**Description:** The flowing monk is the wind and the river. He knows how the world flows, and
forces his enemies to flow with it.

**Gray Disciple**

**Class:** monk

**Modifies or Replaces:** Slow Fall; Still Mind; High Jump; 6th-level Bonus Feat; Wholeness of Body;
Abundant Step; Quivering Palm; Tongue of the Sun and Moon; Empty Body

**Description:** (Duergar Only) The gray disciple contemplates the inner voice of duergar magic and
the silent eternity of stone, mastering these dual mysteries and combining them to deadly effect.

**Hamatulatsu Master**

**Class:** monk

**Modifies or Replaces:** Alignment; Bonus Feats; Stunning Fist; Ki Pool; Purity of Body

**Description:** Once part of the Sisterhood of Eiseth, the Sisterhood of the Golden Erinyes is an
order of female monks dedicated to emulating the painful strikes of the barbed devil, leaving
targets alive but permanently scarred and broken by pain - a method called hamatulatsu.

**Harrow Warden**

**Class:** monk

**Modifies or Replaces:** Weapon/Armor Proficiencies; Stunning Fist; Improved Evasion; Diamond Body;
Quivering Palm

**Description:** Some who study the mysteries of the harrow do so to restore lost knowledge and
pride to the Varisian people. The harrow warden fulfills this role as she seeks to bring her mind
and body into alignment, and she protects her people by invoking the folklore that has guided them
for so long. In mastering her own place in fate, a harrow warden learns how to misalign the
destinies of others.

**Hellcat**

**Class:** monk

**Modifies or Replaces:** Alignment; Class Skills; Weapon Proficiencies; Bonus Feats; Stunning Fist;
Fast Movement; Evasion; Purity of Body; Improved Evasion; Slow Fall; Still Mind; Ki Pool; Wholeness
of Body; Diamond Body

**Description:** Monks of the hellcat sect follow the teachings of Asmodeus or another infernal
power.

**Hungry Ghost Monk**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Purity of Body; Wholeness of Body; Diamond Body; Diamond
Soul

**Description:** The hungry ghost monk looks to spirits that prey upon the living as models of
perfection.

**Invested Regent**

**Class:** monk

**Modifies or Replaces:** 1st-level Bonus Feat

**Description:** The invested regent can harness a divine spark to perform superhuman stunts,
influence others, and escape injury.

**Ironskin Monk**

**Class:** monk

**Modifies or Replaces:** Monk's AC; AC Bonus; Bonus Feats; Evasion; Ki Pool; High Jump; Fast
Movement; Slow Fall; Improved Evasion; Tongue of the Sun and Moon; Perfect Self

**Description:** (Hobgoblin Only) Through discipline and training, an ironskin monk hardens his body
to withstand punishing blows.

**Karmic Monk**

**Class:** monk

**Modifies or Replaces:** Alignment; Class Skills; Stunning Fist; Still Mind; Ki Pool; Improved
Evasion; Slow Fall; Perfect Self

**Description:** A karmic monk contemplates the myriad harmonies that guide existence. He learns to
use the disharmony in others against them, and to alter his own inner harmonies to exploit
weaknesses in his opponents' defenses.

**Kata Master**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Still Mind; Ki Pool; Wholeness of Body; Quivering Palm

**Description:** The kata master takes the visual aspect of his martial art to its logical extreme,
harnessing her flowing movements and skilled maneuvers as a psychological weapon against her
enemies.

**Ki Mystic**

**Class:** monk

**Modifies or Replaces:** Ki Pool; Still Mind; Purity of Body; Diamond Body; Diamond Soul; Empty
Body

**Description:** The ki mystic believes that violence is sometimes necessary, but knowing and
understanding is the true root of perfection.

**Lifting Hand**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Bonus Feats; Abundant Step

**Description:** When facing a master of the lifting hand, an enemy is likely to find itself sailing
through the air or locked in a tortuous compliance hold.

**Maneuver Master**

**Class:** monk

**Modifies or Replaces:** Flurry of Blows; Still Mind; Slow Fall; Purity of Body; Diamond Body;
Quivering Palm

**Description:** The maneuver master specializes in more complicated moves than simple
damage-dealing strikes.

**Martial Artist**

**Class:** monk

**Modifies or Replaces:** Alignment; Still Mind; Slow Fall; Ki Pool; Purity of Body; Diamond Body;
Quivering Palm; Perfect Self; Wholeness of Body; Timeless Body; Tongue of Sun and Moon; Abundant
Step; Diamond Soul; Empty Body

**Description:** The martial artist pursues a mastery of pure martial arts without the monastic
traditions. He is a master of form, but lacks the ability to harness his ki.

**Master of Many Styles**

**Class:** monk

**Modifies or Replaces:** Bonus Feats; Flurry of Blows; Perfect Self

**Description:** The master of many styles is a collector. For every move, he seeks a counter. For
every style, he has a riposte.

**Menhir Guardian**

**Class:** monk

**Modifies or Replaces:** Alignment; Weapon/Armor Proficiencies; Unarmed Strike; Ki Pool; Flurry of
Blows; Stunning Fist; High Jump; Quivering Palm

**Description:** Menhir guardians are ascetic protectors of sacred druidic sites, less concerned
with structure and maintaining internal order than they are with preserving the natural balance of
the world.

**Monk of the Empty Hand**

**Class:** monk

**Modifies or Replaces:** Monk Weapon Proficiencies; Flurry of Blows; Still Mind; Purity of Body;
Diamond Body

**Description:** The monk of the empty hand eschews normal weapons in favor of whatever is lying
around - rocks, chair legs, flagons of ale, even a simple quill pen all become deadly weapons in the
hands of such a monk.

**Monk of the Four Winds**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Abundant Step; Timeless Body; Perfect Self

**Description:** The monk of the four winds is connected to the natural world in a way few other
creatures - even other monks - can hope to match.

**Monk of the Healing Hand**

**Class:** monk

**Modifies or Replaces:** Wholeness of Body; Diamond Body; Quivering Palm; Perfect Self

**Description:** Monks of the healing hand seek perfection through helping others.

**Monk of the Lotus**

**Class:** monk

**Modifies or Replaces:** Class Skills; Stunning Fist; Abundant Step; Quivering Palm; Tongue of the
Sun and the Moon

**Description:** While a monk of the lotus realizes that combat cannot always be avoided - and is
more than capable in a fight - he understands that all creatures are connected, and to harm another
is to harm the self.

**Monk of the Mantis**

**Class:** monk

**Modifies or Replaces:** 2nd, 6th, 10th, 14th, and 18th-level Bonus Feats; Wholeness of Body;
Diamond Body; Diamond Soul; Quivering Palm

**Description:** A body contains many points where the flesh, mind, and spirit coincide. A monk of
the mantis is skilled at manipulating these points.

**Monk of the Sacred Mountain**

**Class:** monk

**Modifies or Replaces:** Evasion; Slow Fall; High Jump; Improved Evasion; Tongue of the Sun and the
Moon

**Description:** The monk of the sacred mountain finds strength and power in the earth beneath his
feet.

**Monk of the Seven Forms**

**Class:** monk

**Modifies or Replaces:** Bonus Feats; Stunning Fist; Maneuver Training; Abundant Step; Quivering
Palm

**Description:** In their place, the monks of the isolated sanctuary now teach a style featuring
lightning-fast strikes that mimic both dervish dances and the searing winds of the arid desert,
favoring mobility and endurance.

**Nimble Guardian**

**Class:** monk

**Modifies or Replaces:** Evasion; Still Mind; Purity of Body; Wholeness of Body; Improved Evasion

**Description:** (Catfolk Only) Some catfolk monks dedicate their graceful prowess to the defense of
others, especially those dedicated to a similar ethos or who prove themselves as stalwart allies of
the monk's cause.

**Nornkith**

**Class:** monk

**Modifies or Replaces:** Key Ability Score; Stunning Fist; 1st-, 10th-level Bonus Feat; Purity of
Body; Diamond Soul; Quivering Palm; Empty Body; Perfect Self

**Description:** Nornkith hone their bodies and minds to follow the branching threefold paths of
fate.

**Ouat**

**Class:** monk

**Modifies or Replaces:** Greed, Hatred, Defensive Training, Stonecunning, Weapon Familiarity
(Dwarven Racial Traits); Stunning Fist; Wholeness of Body

**Description:** (Dwarf Only) The ascetic, desert-dwelling dwarves known as the Ouat have eschewed
dwarven traditions, whose unchanging rigidity, they believe, shackles their people to the past and
inhibits self-improvement.

**Perfect Scholar**

**Class:** monk

**Modifies or Replaces:** Class Skills; Still Mind; Slow Fall; Tongue of the Sun and Moon; Perfect
Self

**Description:** Perfect scholars, often worshipers of Irori, hone their minds and bodies through
the accumulation of knowledge

**Qinggong Monk**

**Class:** monk

**Modifies or Replaces:** Slow Fall; High Jump; Wholeness of Body; Diamond Body; Abundant Step;
Diamond Soul; Quivering Palm; Timeless Body; Tongue of the Sun and Moon; Empty Body; Perfect Self

**Description:** The qinggong monk is a master of her ki, using it to perform superhuman stunts or
even blast opponents with supernatural energy.

**Sage Counselor**

**Class:** monk

**Modifies or Replaces:** Class Skills; Flurry of Blows; 1st, 2nd, 6th, 10th-level Bonus Feat; Ki
Pool

**Description:** Sage counselors are ascetics and mystics who leave the confines of the monastery
walls to advise secular people about spiritual truths and to seek knowledge of the outside world.

**Scaled Fist**

**Class:** monk

**Modifies or Replaces:** Bonus Feats; Still Mind; Maneuver Training; Quivering Palm

**Description:** Scaled fists eschew passive introspection in favor of unshakable confidence.
Steeped in traditions that trace their origins to the warrior-monks who trained under the tutelage
of draconic masters in Tian Xia, scaled fists eschew passive introspection in favor of unshakable
confidence. Scaled fists learn to combine brutal intimidation with the brazen ferocity of an ancient
wyrm to devastate their foes.

**Scarred Monk**

**Class:** monk

**Modifies or Replaces:** Ki Pool; High Jump; Wholeness of Body; Abundant Step; Empty Body

**Description:** For monks who seek the truth hidden in pain, the practice of mortifications of the
flesh helps to achieve enlightenment and acquire disturbing powers.

**Sensei**

**Class:** monk

**Modifies or Replaces:** Class Skills; Flurry of Blows; Fast Movement; Improved Evasion; Evasion;
2nd, 6th, 10th, 14th-level Bonus Feats

**Description:** The sensei is a revered teacher who imparts lessons on the oneness of mind, body,
and spirit, along with occasional correction that is subtle and swift.

**Serpent-Fire Adept**

**Class:** monk

**Modifies or Replaces:** Class Skills; Stunning Fist; 1st, 2nd, 6th, 10th, 14th, and 18th-level
Bonus Feats; Slow Fall; High Jump; Wholeness of Body

**Description:** A serpent-fire adept embraces the secrets of her chakras and mastery of their
energetic flow.

**Sin Monk**

**Class:** monk

**Modifies or Replaces:** Ki Pool; High Jump; Wholeness of Body; Abundant Step; Empty Body; Perfect
Self

**Description:** (Ex-monk archetype) Martial experts who have allowed such passions to lead them
astray may find themselves gaining powers drawn from their newly embraced sins.

**Softstrike Monk**

**Class:** monk

**Modifies or Replaces:** Weapon Proficiency; Unarmed Strike; 6th, 10th-level Bonus Feats; Wholeness
of Body; Quivering Palm; Empty Body

**Description:** Softstrike monks employ a nonlethal but effective form of combat.

**Sohei**

**Class:** monk

**Modifies or Replaces:** Class Skills; Weapon/Armor Proficiency; Stunning Fist; Fast Movement;
Increased Unarmed Damage; Slow Fall; Abundant Step; Purity of Body; Diamond Body; Quivering Palm;
Timeless Body; Tongue of Sun and Moon

**Description:** The sohei are masters of the horse and the hunt.

**Soul Shepherd**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Evasion; Improved Evasion; Abundant Step; Quivering Palm

**Description:** Whether studying at the feet of psychopomps or merely imitating the creatures'
philosophy and methods, soul shepherds believe in safeguarding the Cycle of Souls.

**Spirit Master**

**Class:** monk

**Modifies or Replaces:** Still Mind; Maneuver Training; Purity of Body; Wholeness of Body;
Quivering Palm; Empty Body; Perfect Self

**Description:** Spirit masters are monks who specialize in combating the undead, laying their
corpses to rest, and sending their souls to final judgment.

**Student of Stone**

**Class:** monk

**Modifies or Replaces:** Evasion; Fast Movement; Bonus Feat; High Jump; Improved Evasion; Abundant
Step

**Description:** (Oread Only) By following the path of the stone, students of stone give up much of
monks' mobility in favor of sheer resilience.

**Terra-Cotta Monk**

**Class:** monk

**Modifies or Replaces:** Class Skills; Evasion; High Jump; Improved Evasion; Abundant Step;
Quivering Palm; Empty Body

**Description:** Possessing a natural affinity for all things earthen, terracotta monks are experts
at turning the stone around them against their enemies.

**Tetori**

**Class:** monk

**Modifies or Replaces:** Bonus Feats; Flurry of Blows; Slow Fall; High Jump; Abundant Step;
Improved Evasion; Timeless Body; Tongue of Sun and Moon; Diamond Soul; Empty Body

**Description:** The style of the tetori is that of the majestic wrestler - a warrior with a
dizzying array of grabs, holds, and locks with which to bewilder and incapacitate his foes.

**Treetop Monk**

**Class:** monk

**Modifies or Replaces:** Still Mind; Purity of Body; Abundant Step

**Description:** (Vanara Only) While many vanaras follow traditional monastic training and
traditions, others learn to blend exotic combat and the mysterious forces of ki with the natural
world, allowing them to move through trees and overgrowth to deliver devastating attacks.

**Underfoot Adept**

**Class:** monk

**Modifies or Replaces:** 1st-level Bonus Feat; Stunning Fist; High Jump

**Description:** (Halfling Only) An underfoot adept turns his diminutive stature and unorthodox
footwork into a powerful weapon.

**Wanderer**

**Class:** monk

**Modifies or Replaces:** Class Skills; 1st-level Bonus Feat; Still Mind; Slow Fall; High Jump;
Wholeness of Body; Abundant Step; Diamond Soul

**Description:** (Human Only) Some monks wander the world in humility to learn and to share wisdom
and philosophy from their teachers with those they meet, often aiding those who are in need.

**Wasteland Meditant**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Evasion; Slow Fall; Improved Evasion; Quivering Palm

**Description:** Some monks journey to remote and isolated corners of the world to find serenity and
a heightened sense of awareness.

**Water Dancer**

**Class:** monk

**Modifies or Replaces:** Flurry of Blows; Stunning Fist; Quivering Palm; 1st, 2nd, 6th, 10th, 14th,
and 18th-level Bonus Feats; Unarmed Strike; Evasion; Slow Fall; Improved Evasion; Abundant Step

**Description:** Water dancers derive their martial training from ancient nereid traditions
jealously guarded by these enigmatic fey.

**Weapon Adept**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Evasion; Improved Evasion; Timeless Body; Perfect Self

**Description:** While all monks train in both unarmed combat and with weapons, the weapon adept
seeks to become one with his weapons, transforming them into perfect extensions of his own body.

**Wildcat**

**Class:** monk

**Modifies or Replaces:** Still Mind; Ki Pool; High Jump; Slow Fall; Improved Evasion; Abundant
Step; Diamond Soul; Empty Body

**Description:** A wildcat is a student of the school of hard knocks, who dedicates himself to
learning how to take down foes by any means necessary.

**Windstep Master**

**Class:** monk

**Modifies or Replaces:** Stunning Fist; Slow Fall; Ki Pool

**Description:** Most monks are agile and fleet of foot, but few can rival a windstep master's
lightness of step.

**Zen Archer**

**Class:** monk

**Modifies or Replaces:** Weapon and Armor Proficiency; Flurry of Blows; Bonus Feats; Stunning Fist;
Ki Pool; Evasion; Maneuver Training; Still Mind; Purity of Body; Improved Evasion; Diamond Body;
Tongue of the Sun and the Moon

**Description:** The zen archer takes a weapon most other monks eschew and seeks perfection in the
pull of a taut bowstring, the flex of a bow's limbs, and the flight of an arrow fired true.

### Archetypes by Feature

|Archetype|Abundant Step|AC Bonus|Alignment|Armor Proficiency|Bonus Feats|1st-level Bonus Feat|2nd-level Bonus Feat|6th-level Bonus Feat|10th-level Bonus Feat|12th-level Bonus Feat|14th-level Bonus Feat|18th-level Bonus Feat|Class Skills|Diamond Body|Diamond Soul|Empty Body|Evasion|Improved Evasion|Fast Movement|Flurry of Blows|High Jump|Key Ability Score|Ki Pool|Maneuver Training|Monk's AC|Perfect Self|Purity of Body|Quivering Palm|Slow Fall|Still Mind|Stunning Fist|Timeless Body|Tongue of the Sun and Moon|Unarmed Strike|Weapon Proficiency|Wholeness of Body|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|[Black Asp](ref/arc-monk/black-asp)||||||||||||||||||||||||||||||X|X||||||
|[Brazen Disciple](ref/arc-monk/brazen-disciple)|X|||||X||X|||||X|||||||||||||X||||X|||||||
|[Disciple of Wholeness](ref/arc-monk/disciple-of-wholeness)||||||||||||||X|X||||||||X||||X||||||||||
|[Drunken Master](ref/arc-monk/drunken-master)||||||||||||||X|X|X|||||||||||X|||X|||||||
|[Elemental Monk](ref/arc-monk/elemental-monk)|||X||X|||||||||X|||X||||||X||||X||||X||||||
|[Far Strike Monk](ref/arc-monk/far-strike-monk)||||X|X|||||||||X||||||X|||||||X|||X|X||||X||
|[Flowing Monk](ref/arc-monk/flowing-monk)|||||||X|||||||X|||||X||||||||X|X|||X||||||
|[Gray Disciple](ref/arc-monk/gray-disciple)|X|||||||X||||||||X|||||X|||||||X|X|X|||X|||X|
|[Hamatulatsu Master](ref/arc-monk/hamatulatsu-master)|||X||X||||||||||||||||||X||||X||||X||||||
|[Harrow Warden](ref/arc-monk/harrow-warden)||||X||||||||||X||||X||||||||||X|||X||||X||
|[Hellcat](ref/arc-monk/hellcat)|||X||X||||||||X|X|||X|X|X||||X||||X||X|X|X||||X|X|
|[Hungry Ghost Monk](ref/arc-monk/hungry-ghost-monk)||||||||||||||X|X||||||||||||X||||X|||||X|
|[Invested Regent](ref/arc-monk/invested-regent)||||||X|||||||||||||||||||||||||||||||
|[Ironskin Monk](ref/arc-monk/ironskin-monk)||X|||X||||||||||||X|X|X||X||X||X|X|||X||||X||||
|[Karmic Monk](ref/arc-monk/karmic-monk)|||X||||||||||X|||||X|||||X|||X|||X|X|X||||||
|[Kata Master](ref/arc-monk/kata-master)|||||||||||||||||||||||X|||||X||X|X|||||X|
|[Ki Mystic](ref/arc-monk/ki-mystic)||||||||||||||X|X|X|||||||X||||X|||X|||||||
|[Lifting Hand](ref/arc-monk/lifting-hand)|X||||X||||||||||||||||||||||||||X||||||
|[Maneuver Master](ref/arc-monk/maneuver-master)||||||||||||||X||||||X|||||||X|X|X|X|||||||
|[Martial Artist](ref/arc-monk/martial-artist)|X||X|||||||||||X|X|X|||||||X|||X|X|X|X|X||X|X|||X|
|[Master of Many Styles](ref/arc-monk/master-of-many-styles)|||||X|||||||||||||||X||||||X|||||||||||
|[Menhir Guardian](ref/arc-monk/menhir-guardian)|||X|X||||||||||||||||X|X||X|||||X|||X|||X|X||
|[Monk of the Empty Hand](ref/arc-monk/monk-of-the-empty-hand)||||||||||||||X||||||X|||||||X|||X|||||X||
|[Monk of the Four Winds](ref/arc-monk/monk-of-the-four-winds)|X|||||||||||||||||||||||||X|||||X|X|||||
|[Monk of the Healing Hand](ref/arc-monk/monk-of-the-healing-hand)||||||||||||||X||||||||||||X||X||||||||X|
|[Monk of the Lotus](ref/arc-monk/monk-of-the-lotus)|X||||||||||||X|||||||||||||||X|||X||X||||
|[Monk of the Mantis](ref/arc-monk/monk-of-the-mantis)|||||||X|X|X||X|X||X|X|||||||||||||X||||||||X|
|[Monk of the Sacred Mountain](ref/arc-monk/monk-of-the-sacred-mountain)|||||||||||||||||X|X|||X||||||||X||||X||||
|[Monk of the Seven Forms](ref/arc-monk/monk-of-the-seven-forms)|X||||X|||||||||||||||||||X||||X|||X||||||
|[Nimble Guardian](ref/arc-monk/nimble-guardian)|||||||||||||||||X|X|||||||||X|||X||||||X|
|[Nornkith](ref/arc-monk/nornkith)||||||X|||X||||||X|X||||||X||||X|X|X|||X||||||
|[Ouat](ref/arc-monk/ouat)|||||||||||||||||||||||||||||||X|||||X|
|[Perfect Scholar](ref/arc-monk/perfect-scholar)|||||||||||||X|||||||||||||X|||X|X|||X||||
|[Qinggong Monk](ref/arc-monk/qinggong-monk)|X|||||||||||||X|X|X|||||X|||||X||X|X|||X|X|||X|
|[Sage Counselor](ref/arc-monk/sage-counselor)||||||X|X|X|X||||X|||||||X|||X||||||||||||||
|[Scaled Fist](ref/arc-monk/scaled-fist)|||||X|||||||||||||||||||X||||X||X|||||||
|[Scarred Monk](ref/arc-monk/scarred-monk)|X|||||||||||||||X|||||X||X|||||||||||||X|
|[Sensei](ref/arc-monk/sensei)|||||||X|X|X||X||X||||X|X|X|X|||||||||||||||||
|[Serpent-Fire Adept](ref/arc-monk/serpent-fire-adept)||||||X|X|X|X||X|X|X||||||||X||||||||X||X|||||X|
|[Sin Monk](ref/arc-monk/sin-monk)|X|||||||||||||||X|||||X||X|||X||||||||||X|
|[Softstrike Monk](ref/arc-monk/softstrike-monk)||||||||X|X|||||||X||||||||||||X||||||X|X|X|
|[Sohei](ref/arc-monk/sohei)|X|||X|||||||||X|X|||||X||||||||X|X|X||X|X|X|X|X||
|[Soul Shepherd](ref/arc-monk/soul-shepherd)|X||||||||||||||||X|X||||||||||X|||X||||||
|[Spirit Master](ref/arc-monk/spirit-master)||||||||||||||||X||||||||X||X|X|X||X||||||X|
|[Student of Stone](ref/arc-monk/student-of-stone)|X||||X||||||||||||X|X|X||X||||||||||||||||
|[Terra-Cotta Monk](ref/arc-monk/terra-cotta-monk)|X||||||||||||X|||X|X|X|||X|||||||X|||||||||
|[Tetori](ref/arc-monk/tetori)|X||||X||||||||||X|X||X||X|X||||||||X|||X|X||||
|[Treetop Monk](ref/arc-monk/treetop-monk)|X||||||||||||||||||||||||||X|||X|||||||
|[Underfoot Adept](ref/arc-monk/underfoot-adept)||||||X|||||||||||||||X||||||||||X||||||
|[Wanderer](ref/arc-monk/wanderer)|X|||||X|||||||X||X||||||X||||||||X|X||||||X|
|[Wasteland Meditant](ref/arc-monk/wasteland-meditant)|||||||||||||||||X|X||||||||||X|X||X||||||
|[Water Dancer](ref/arc-monk/water-dancer)|X|||||X|X|X|X||X|X|||||X|X||X||||||||X|X||X|||X|||
|[Weapon Adept](ref/arc-monk/weapon-adept)|||||||||||||||||X|X||||||||X|||||X|X|||||
|[Wildcat](ref/arc-monk/wildcat)|X||||||||||||||X|X||X|||X||X||||||X|X|||||||
|[Windstep Master](ref/arc-monk/windstep-master)|||||||||||||||||||||||X||||||X||X||||||
|[Zen Archer](ref/arc-monk/zen-archer)|||||X|||||||||X|||X|X||X|||X|X|||X|||X|X||X||X||

### Favored Class Bonuses

_The favored class options for monk are listed on the
[separate class options page](ref/carried/advanced-race-guide/rules/core-races/alternate-racial-rules#favored-class-options)._
