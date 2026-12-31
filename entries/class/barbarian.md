+++
id = "ref/class/barbarian"
kind = "class"
title = "Barbarian"
aon = "ClassDisplay.aspx?ItemName=Barbarian"
source_ids = ["core-rulebook", "advanced-players-guide", "chronicle-of-legends"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "barbarian", path = "json/classes7.json" },
]
[[sources]]
publication = "core-rulebook"
page = "31"
[[sources]]
publication = "advanced-players-guide"
page = "72"
[[sources]]
publication = "chronicle-of-legends"
page = "28"

[fields]
kind = "class"
class_type = "core"
hit_die = "d12"
skill_ranks = "4 + Int modifier"
features = [
  { anchor = "fast-movement", level = 1 },
  { anchor = "rage", level = 1 },
  { anchor = "rage-powers", level = 2 },
  { anchor = "uncanny-dodge", level = 2 },
  { anchor = "trap-sense", level = 3 },
  { anchor = "improved-uncanny-dodge", level = 5 },
  { anchor = "damage-reduction", level = 7 },
  { anchor = "greater-rage", level = 11 },
  { anchor = "indomitable-will", level = 14 },
  { anchor = "tireless-rage", level = 17 },
  { anchor = "mighty-rage", level = 20 },
]
+++

For some, there is only rage. In the ways of their people, in the fury of their passion, in the howl
of battle, conflict is all these brutal souls know. Savages, hired muscle, masters of vicious
martial techniques, they are not soldiers or professional warriors - they are the battle possessed,
creatures of slaughter and spirits of war. Known as barbarians, these warmongers know little of
training, preparation, or the rules of warfare; for them, only the moment exists, with the foes that
stand before them and the knowledge that the next moment might hold their death. They possess a
sixth sense in regard to danger and the endurance to weather all that might entail. These brutal
warriors might rise from all walks of life, both civilized and savage, though whole societies
embracing such philosophies roam the wild places of the world. Within barbarians storms the primal
spirit of battle, and woe to those who face their rage.

**Role:** Barbarians excel in combat, possessing the martial prowess and fortitude to take on foes
seemingly far superior to themselves. With rage granting them boldness and daring beyond that of
most other warriors, barbarians charge furiously into battle and ruin all who would stand in their
way.

**Alignment:** Any nonlawful

**Hit Die:** d12

**Starting Wealth:** 3d6 × 10 gp (average 105 gp)

**Skill Points per Level:** 4 + Int modifier

**Class Skills (Str):** Climb, Swim

**Class Skills (Dex):** Acrobatics, Ride

**Class Skills (Int):** Craft (any), Knowledge (nature)

**Class Skills (Wis):** Perception, Survival

**Class Skills (Cha):** Handle Animal, Intimidate

### Class Table {#sec-class-features}

|Level|Base Attack Bonus|Fort Save|Ref Save|Will Save|Special|
| --- | --- | --- | --- | --- | --- |
|1st|+1|+2|+0|+0|Fast movement, rage|
|2nd|+2|+3|+0|+0|Rage power, uncanny dodge|
|3rd|+3|+3|+1|+1|Trap sense +1|
|4th|+4|+4|+1|+1|Rage power|
|5th|+5|+4|+1|+1|Improved uncanny dodge|
|6th|+6/+1|+5|+2|+2|Rage power, Trap sense +2|
|7th|+7/+2|+5|+2|+2|[Damage reduction](ref/rule/damage-reduction) 1/-|
|8th|+8/+3|+6|+2|+2|Rage power|
|9th|+9/+4|+6|+3|+3|Trap sense +3|
|10th|+10/+5|+7|+3|+3|[Damage reduction](ref/rule/damage-reduction) 2/-, Rage power|
|11th|+11/+6/+1|+7|+3|+3|Greater rage|
|12th|+12/+7/+2|+8|+4|+4|Rage power, Trap sense +4|
|13th|+13/+8/+3|+8|+4|+4|[Damage reduction](ref/rule/damage-reduction) 3/-|
|14th|+14/+9/+4|+9|+4|+4|Indomitable will, Rage power|
|15th|+15/+10/+5|+9|+5|+5|Trap sense +5|
|16th|+16/+11/+6/+1|+10|+5|+5|[Damage reduction](ref/rule/damage-reduction) 4/-, Rage power|
|17th|+17/+12/+7/+2|+10|+5|+5|Tireless rage|
|18th|+18/+13/+8/+3|+11|+6|+6|Rage power, Trap sense +6|
|19th|+19/+14/+9/+4|+11|+6|+6|[Damage reduction](ref/rule/damage-reduction) 5/-|
|20th|+20/+15/+10/+5|+12|+6|+6|Mighty rage, Rage power|

**Weapon and Armor Proficiency:** A barbarian is proficient with all simple and martial weapons,
light armor, medium armor, and shields (except tower shields).

### Class Features {#class-features}

All of the following are class features of the barbarian.

#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}

A barbarian is proficient with all simple and martial weapons, light armor, medium armor, and
shields (except tower shields).

#### Fast Movement (Ex) {#fast-movement}

A barbarian's base speed is faster than the norm for her race by +10 feet. This benefit applies only
when she is wearing no armor, light armor, or medium armor, and not carrying a heavy load. Apply
this bonus before modifying the barbarian's speed because of any load carried or armor worn. This
bonus stacks with any other bonuses to the barbarian's base speed.

#### Rage (Ex) {#rage}

A barbarian can call upon inner reserves of strength and ferocity, granting her additional combat
prowess. Starting at 1st level, a barbarian can rage for a number of rounds per day equal to 4 + her
Constitution modifier. At each level after 1st, she can rage for 2 additional rounds. Temporary
increases to Constitution, such as those gained from rage and spells like
_[bear's endurance](ref/spell/bears-endurance),_ do not increase the total number of rounds that a
barbarian can rage per day. A barbarian can enter rage as a free action. The total number of rounds
of rage per day is renewed after resting for 8 hours, although these hours do not need to be
consecutive.

While in rage, a barbarian gains a +4 morale bonus to her Strength and Constitution, as well as a +2
morale bonus on Will saves. In addition, she takes a -2 penalty to Armor Class. The increase to
Constitution grants the barbarian 2 hit points per Hit Dice, but these disappear when the rage ends
and are not lost first like [temporary hit points](ref/rule/temporary-hit-points). While in rage, a
barbarian cannot use any Charisma-, Dexterity-, or Intelligence-based skills (except Acrobatics,
Fly, Intimidate, and Ride) or any ability that requires patience or concentration.

A barbarian can end her rage as a free action and is [fatigued](ref/misc/fatigued) after rage for a
number of rounds equal to 2 times the number of rounds spent in the rage. A barbarian cannot enter a
new rage while fatigued or [exhausted](ref/misc/exhausted) but can otherwise enter rage multiple
times during a single encounter or combat. If a barbarian falls unconscious, her rage immediately
ends, placing her in peril of death.

#### Rage Powers (Ex) {#rage-powers}

As a barbarian gains levels, she learns to use her rage in new ways. Starting at 2nd level, a
barbarian gains a rage power. She gains another rage power for every two levels of barbarian
attained after 2nd level. A barbarian gains the benefits of rage powers only while raging, and some
of these powers require the barbarian to take an action first. Unless otherwise noted, a barbarian
cannot select an individual power more than once. Totem rage powers grant powers in a theme. A
barbarian cannot select from more than one group of totem rage powers.

- [Animal Fury (Ex)](ref/ragepower/animal-fury)
- [Clear Mind (Ex)](ref/ragepower/clear-mind)
- [Fearless Rage (Ex)](ref/ragepower/fearless-rage)
- [Guarded Stance (Ex)](ref/ragepower/guarded-stance)
- [Increased Damage Reduction (Ex)](ref/ragepower/increased-damage-reduction)
- [Internal Fortitude (Ex)](ref/ragepower/internal-fortitude)
- [Intimidating Glare (Ex)](ref/ragepower/intimidating-glare)
- [Knockback (Ex)](ref/ragepower/knockback)
- [Low-Light Vision (Ex)](ref/ragepower/low-light-vision)
- [Mighty Swing (Ex)](ref/ragepower/mighty-swing)
- [Moment of Clarity (Ex)](ref/ragepower/moment-of-clarity)
- [Night Vision (Ex)](ref/ragepower/night-vision)
- [No Escape (Ex)](ref/ragepower/no-escape)
- [Powerful Blow (Ex)](ref/ragepower/powerful-blow)
- [Quick Reflexes (Ex)](ref/ragepower/quick-reflexes)
- [Raging Climber (Ex)](ref/ragepower/raging-climber)
- [Raging Leaper (Ex)](ref/ragepower/raging-leaper)
- [Raging Swimmer (Ex)](ref/ragepower/raging-swimmer)
- [Renewed Vigor (Ex)](ref/ragepower/renewed-vigor)
- [Rolling Dodge (Ex)](ref/ragepower/rolling-dodge)
- [Roused Anger (Ex)](ref/ragepower/roused-anger)
- [Scent (Ex)](ref/ragepower/scent)
- [Strength Surge (Ex)](ref/ragepower/strength-surge)
- [Superstition (Ex)](ref/ragepower/superstition)
- [Surprise Accuracy (Ex)](ref/ragepower/surprise-accuracy)
- [Swift Foot (Ex)](ref/ragepower/swift-foot)
- [Terrifying Howl (Ex)](ref/ragepower/terrifying-howl)
- [Unexpected Strike (Ex)](ref/ragepower/unexpected-strike)

#### Uncanny Dodge (Ex) {#uncanny-dodge}

At 2nd level, a barbarian gains the ability to react to danger before her senses would normally
allow her to do so. She cannot be caught [flat-footed](ref/rule/flat-footed), nor does she lose her
Dex bonus to AC if the attacker is invisible. She still loses her Dexterity bonus to AC if
immobilized. A barbarian with this ability can still lose her Dexterity bonus to AC if an opponent
successfully uses the feint action against her.

If a barbarian already has uncanny dodge from a different class, she automatically gains improved
uncanny dodge (see below) instead.

#### Trap Sense (Ex) {#trap-sense}

At 3rd level, a barbarian gains a +1 bonus on Reflex saves made to avoid traps and a +1 dodge bonus
to AC against attacks made by traps. These bonuses increase by +1 every three barbarian levels
thereafter (6th, 9th, 12th, 15th, and 18th level). Trap sense bonuses gained from multiple classes
stack.

#### Improved Uncanny Dodge (Ex) {#improved-uncanny-dodge}

At 5th level and higher, a barbarian can no longer be [flanked](ref/rule/flanking). This defense
denies a rogue the ability to [sneak attack](ref/ability/sneak-attack) the barbarian by flanking
her, unless the attacker has at least four more rogue levels than the target has barbarian levels.

If a character already has uncanny dodge (see above) from another class, the levels from the classes
that grant uncanny dodge stack to determine the minimum rogue level required to flank the character.

#### Damage Reduction (Ex) {#damage-reduction}

At 7th level, a barbarian gains [damage reduction](ref/rule/damage-reduction). Subtract 1 from the
damage the barbarian takes each time she is dealt damage from a weapon or a natural attack. At 10th
level, and every three barbarian levels thereafter (13th, 16th, and 19th level), this damage
reduction rises by 1 point. Damage reduction can reduce damage to 0 but not below 0.

#### Greater Rage (Ex) {#greater-rage}

At 11th level, when a barbarian enters rage, the morale bonus to her Strength and Constitution
increases to +6 and the morale bonus on her Will saves increases to +3.

#### Indomitable Will (Ex) {#indomitable-will}

While in rage, a barbarian of 14th level or higher gains a +4 bonus on Will saves to resist
enchantment spells. This bonus stacks with all other modifiers, including the morale bonus on Will
saves she also receives during her rage.

#### Tireless Rage (Ex) {#tireless-rage}

Starting at 17th level, a barbarian no longer becomes fatigued at the end of her rage.

#### Mighty Rage (Ex) {#mighty-rage}

At 20th level, when a barbarian enters rage, the morale bonus to her Strength and Constitution
increases to +8 and the morale bonus on her Will saves increases to +4.

### Ex-Barbarians

A barbarian who becomes lawful loses the ability to rage and cannot gain more levels in barbarian.
She retains all other benefits of the class.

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

**Unstoppable (Ex)**

At 20th level, nothing can kill the barbarian, though not for lack of trying. The barbarian gains DR
3/- or increases the value of any existing [damage reduction](ref/rule/damage-reduction) by 3. In
addition, she gains energy [resistance](ref/umr/resistance) to acid, cold, electricity, and fire
equal to her DR/- value.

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

**Armored Hulk**

**Class:** barbarian

**Modifies or Replaces:** Weapon and Armor Proficiency; Fast Movement; Uncanny Dodge; Trap Sense;
Improved Uncanny Dodge

**Description:** Some barbarians disdain the hides and leather used as armor by most of their kin.
Instead they master the heaviest of armors, even those created by more civilized people, to gain
greater protection and stability in battle.

**Beastkin Berserker**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; 4th, 8th, 12th-level Rage Power

**Description:** While some barbarians take on bestial aspects in their _rages,_ the beastkin
berserker descends so deeply into primal fury that she actually transforms into an animal.

**Breaker**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Trap Sense

**Description:** Breakers find the need to destroy their surroundings.

**Brutal Pugilist**

**Class:** barbarian

**Modifies or Replaces:** Uncanny Dodge; Trap Sense; Improved Uncanny Dodge

**Description:** Some barbarians focus on using their bare hands to tear their opponents limb from
limb.

**Brutish Swamper**

**Class:** barbarian

**Modifies or Replaces:** Skills; Fast Movement; Uncanny Dodge; Improved Uncanny Dodge; Trap Sense;
6th-level Rage Power

**Description:** The hardy and insular denizens of the swamp produce warriors of narrow focus and
great strength.

**Cave Dweller**

**Class:** barbarian

**Modifies or Replaces:** Skills; Fast Movement; Trap Sense;
[Damage Reduction](ref/rule/damage-reduction)

**Description:** Unused to the light of the sun, cave dwellers use their subterranean expertise to
protect their clans from the manifold dangers of deep caverns and tunnels.

**Deepwater Rager**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Uncanny Dodge; Improved Uncanny Dodge; Indomitable Will;
Tireless Rage

**Description:** Deepwater ragers bellow ferociously as they charge their enemies, tackling them
into the raging seas.

**Dreadnought**

**Class:** barbarian

**Modifies or Replaces:** Rage; Fast Movement; Indomitable Will; Tireless Rage

**Description:** Unstoppable and fearless, the dreadnought turns the terror of her enemies into
violent physical power.

**Drunken Brute**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement

**Description:** Drunken brutes use potent liquor to fuel their _rage_ and grant them additional
powers.

**Drunken Rager**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Uncanny Dodge; Trap Sense; Improved Uncanny Dodge;
12th-level Rage Power

**Description:** These hotheaded, hard-drinking ruffians and brawlers are as dangerous in the midst
of combat as they are in a tavern, and they wouldn't be caught dead without a libation for either
occasion.

**Elemental Kin**

**Class:** barbarian

**Modifies or Replaces:** Trap Sense

**Description:** Some barbarian tribes have strong ties to the elemental forces of nature.

**Fearsome Defender**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Uncanny Dodge; Trap Sense; Improved Uncanny Dodge

**Description:** These savage slaves feel little pain and exist only to rain terror down on the
enemies of their pitiless masters.

**Feral Gnasher**

**Class:** barbarian

**Modifies or Replaces:** Weapon/Armor Proficiency; Fast Movement; 2nd-level Rage Power; Trap Sense
1-5; Improved Uncanny Dodge

**Description:** (Goblin Only) Feral gnashers grow up in the wild, either raised by animals or
scraping by on their own, and soon learn to fend for themselves.

**Flesheater**

**Class:** barbarian

**Modifies or Replaces:** Rage; 2nd, 8th, and 14th-level Rage Powers; Uncanny Dodge; Improved
Uncanny Dodge; Greater Rage; Mighty Rage

**Description:** A flesheater eats flesh to create a spiritual bond between herself and the consumed
creature, allowing her to take on aspects of the creature that served as the meal.

**Geminate Invoker**

**Class:** barbarian

**Modifies or Replaces:** Alignment; Class Skills; Rage; Trap Sense; 4th, 8th, 12th-level Rage
Powers

**Description:** Geminate invokers are barbarians who use Rivethun traditions to invite spirits into
their bodies.

**Giant Stalker**

**Class:** barbarian

**Modifies or Replaces:** Rage; Uncanny Dodge; Trap Sense

**Description:** Giant stalkers are followers of the Mammoth Lords who have trained since childhood
to spot and track giants.

**Hateful Rager**

**Class:** barbarian

**Modifies or Replaces:** Rage; 2nd, 8th, 14th, 20th-level Rage Powers; Trap Sense +3; Improved
Uncanny Dodge

**Description:** (Half-Orc Only) From a young age, many half-orcs are treated cruelly, bullied,
ridiculed, and made outcasts. While some hide their shame, others foster a deep, burning hatred that
they channel into a raw fury and unleash against their enemies.

**Hurler**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement

**Description:** The hurler becomes skilled at throwing objects at their foes before closing in for
the kill.

**Invulnerable Rager**

**Class:** barbarian

**Modifies or Replaces:** Uncanny Dodge; Improved Uncanny Dodge;
[Damage Reduction](ref/rule/damage-reduction); Trap Sense

**Description:** Some barbarians learn to take whatever comes their way, shrugging off mortal wounds
with ease.

**Jungle Rager**

**Class:** barbarian

**Modifies or Replaces:** Uncanny Dodge; Trap Sense; Improved Uncanny Dodge;
[Damage Reduction](ref/rule/damage-reduction)

**Description:** A jungle rager can disappear from sight, strike from hiding, and use the
environment to shield herself from harm.

**Mad Dog**

**Class:** barbarian

**Modifies or Replaces:** 2nd, 6th, 10th, 14th, 18th-level Rage Powers; Rage; Uncanny Dodge;
Improved Uncanny Dodge; [Damage Reduction](ref/rule/damage-reduction); Indomitable Will

**Description:** Though named for the wild savages who fight alongside rabid dogs, mad dogs employ
all manner of beasts as their battle brethren.

**Mooncursed**

**Class:** barbarian

**Modifies or Replaces:** Rage; Improved Uncanny Dodge; Greater Rage; Mighty Rage

**Description:** Some barbarians exhibit an unusual form of lycanthropy powered by their fury. Such
a character transforms willfully but can maintain her animal or hybrid forms only while _raging._

**Mounted Fury**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Uncanny Dodge; Improved Uncanny Dodge

**Description:** Many barbarian tribes are masters of the horse, teaching their members how to ride
from a young age.

**Numerian Liberator**

**Class:** barbarian

**Modifies or Replaces:** Class Skills; Uncanny Dodge; Improved Uncanny Dodge; Indomitable Will

**Description:** While many native Kellids oppose the Technic League and its espousal of foul alien
artifacts, the most stalwart and staunchly dedicated of these technophobic traditionalists refer to
themselves as Numerian liberators.

**Pack Hunter**

**Class:** barbarian

**Modifies or Replaces:** Rage Powers; Trap Sense; 6th-level Rage Power

**Description:** Pack hunter barbarians team up to hunt dangerous prey to feed, to protect their
camps, and as a rite of passage.

**Pack Rager**

**Class:** barbarian

**Modifies or Replaces:** 2nd, 6th, 10th, 14th, and 18th-level Rage Powers;
[Damage Reduction](ref/rule/damage-reduction)

**Description:** Barbarian _rages_ can be a thing of savage beauty, exhibiting a lethal grace. While
such uncontrolled displays of carnage often disregard group tactics, there are those barbarians
whose _rages_ inspire and spur on their allies during the ferocious dance of death.

**Primal Hunter**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Rage

**Description:** Rather than exploding with anger, primal hunters focus their _rage_ to strike
distant targets.

**Raging Cannibal**

**Class:** barbarian

**Modifies or Replaces:** 2nd-level Rage Power; Uncanny Dodge; Trap Sense; Improved Uncanny Dodge;
[Damage Reduction](ref/rule/damage-reduction)

**Description:** While savagery is not inherently evil, some barbaric cultures thrive on depravity
and welcome the act of feeding on their own kind.

**Savage Barbarian**

**Class:** barbarian

**Modifies or Replaces:** Trap Sense; [Damage Reduction](ref/rule/damage-reduction)

**Description:** The savage barbarian learns to avoid blows and toughen up their skin.

**Savage Technologist**

**Class:** barbarian

**Modifies or Replaces:** Class Skills; Weapon/Armor Proficiency; Rage; Uncanny Dodge; Improved
Uncanny Dodge

**Description:** Savage technologists exhort Kellids to rise up against the depredations of the
Technic League. But rather than rejecting technology, they wield the League's own weapons against
it.

**Scarred Rager**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Uncanny Dodge; Trap Sense; Improved Uncanny Dodge

**Description:** The scarred rager believes each wound tells the tales of her prowess and bravery.

**Sea Reaver**

**Class:** barbarian

**Modifies or Replaces:** Weapon and Armor Proficiency; Fast Movement; Uncanny Dodge; Trap Sense;
Improved Uncanny Dodge

**Description:** Some sea reavers are no more than hunters of the open sea, while others are raiders
striking fear into coastal settlements within reach of the sea reavers' longships.

**Sharptooth**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Uncanny Dodge; Improved Uncanny Dodge; Trap Sense; 6th and
12th-level Rage Powers

**Description:** Coastal hunters and agents of the ocean's rage, sharptooth barbarians emulate the
greatest predators of the sea.

**Shoanti Burn Rider**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Uncanny Dodge; Trap Sense; 4th, 8th, 12th, 16th-level Rage
Powers; Improved Uncanny Dodge

**Description:** The Shoanti tribes who live in the Cinderlands have turned the deadly emberstorms
that plague the region into a rite of passage. A few who survive the experience begin to embrace the
adrenaline and surge of joy that comes from dancing along the edge of a whirling firestorm. These
thrill-seekers are known as burn riders, and their exploits are celebrated by all Shoanti.

**Superstitious**

**Class:** barbarian

**Modifies or Replaces:** Trap Sense; [Damage Reduction](ref/rule/damage-reduction)

**Description:** The superstitious barbarian is naturally distrusting, developing keen senses to
protect themselves from harm.

**Titan Mauler**

**Class:** barbarian

**Modifies or Replaces:** Fast Movement; Uncanny Dodge; Trap Sense; Improved Uncanny Dodge;
Indomitable Will

**Description:** In lands overrun by giants, dragons, and other hulking beasts, entire fellowships
of barbarians hone tactics and traditions with one purpose - to bring low these massive foes.

**Totem Warrior**

**Class:** barbarian

**Modifies or Replaces:** None

**Description:** The totem warrior has a special totem that is the patron of her tribe.

**True Primitive**

**Class:** barbarian

**Modifies or Replaces:** Weapon and Armor Proficiency; Fast Movement; Trap Sense

**Description:** Isolated and xenophobic tribes that dwell in areas untouched by civilization often
see anything from cities and organized settlements as strange, dangerous, and decadent.

**Untamed Rager**

**Class:** barbarian

**Modifies or Replaces:** Uncanny Dodge; Trap Sense; Improved Uncanny Dodge;
[Damage Reduction](ref/rule/damage-reduction)

**Description:** There are no rules in the wild. Some barbarians enter combat with only victory in
mind and do anything in their power to achieve it.

**Urban Barbarian**

**Class:** barbarian

**Modifies or Replaces:** Class Skills; Weapon and Armor Proficiency; Fast Movement; Rage

**Description:** Every barbarian knows that city life can soften the spirit and the body, but some
barbarians take on the trappings and ways of their adoptive homes and bend their savage powers to
its challenges.

**Wild Rager**

**Class:** barbarian

**Modifies or Replaces:** Rage; Uncanny Dodge; Improved Uncanny Dodge

**Description:** Rages are barely controlled, but there are those who wholly give in to their more
savage side, letting their _rages_ take them to a confusing and uncontrolled place of terrible
savagery.

**Wildborn**

**Class:** barbarian

**Modifies or Replaces:** Weapon/Armor Proficiency; Trap Sense; Rage Powers;
[Damage Reduction](ref/rule/damage-reduction)

**Description:** Some barbarians are born or bred outside the reach of civilization. These wildborn
fight and survive without ever seeing a forge or worked stone, and only dare a trip into the city
when no other option is available.

### Archetypes by Feature

|Archetype|Alignment|Class Skills|Damage Reduction|Fast Movement|Indomitable Will|Rage|Greater Rage|Tireless Rage|Mighty Rage|Rage Powers|2nd-level Rage Power|4th-level Rage Power|6th-level Rage Power|8th-level Rage Power|10th-level Rage Power|12th-level Rage Power|14th-level Rage Power|16th-level Rage Power|18th-level Rage Power|20th-level Rage Power|Trap Sense|Trap Sense +1|Trap Sense +2|Trap Sense +3|Trap Sense +4|Trap Sense +5|Uncanny Dodge|Improved Uncanny Dodge|Weapon/Armor Proficiency|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|[Armored Hulk](ref/arc-barbarian/armored-hulk)||||X|||||||||||||||||X||||||X|X|X|
|[Beastkin Berserker](ref/arc-barbarian/beastkin-berserker)||||X||||||||X||X||X||||||||||||||
|[Breaker](ref/arc-barbarian/breaker)||||X|||||||||||||||||X|||||||||
|[Brutal Pugilist](ref/arc-barbarian/brutal-pugilist)|||||||||||||||||||||X||||||X|X||
|[Brutish Swamper](ref/arc-barbarian/brutish-swamper)||X||X|||||||||X||||||||X||||||X|X||
|[Cave Dweller](ref/arc-barbarian/cave-dweller)||X|X|X|||||||||||||||||X|||||||||
|[Deepwater Rager](ref/arc-barbarian/deepwater-rager)||||X|X|||X|||||||||||||||||||X|X||
|[Dreadnought](ref/arc-barbarian/dreadnought)||||X|X|X||X||||||||||||||||||||||
|[Drunken Brute](ref/arc-barbarian/drunken-brute)||||X||||||||||||||||||||||||||
|[Drunken Rager](ref/arc-barbarian/drunken-rager)||||X||||||||||||X|||||X||||||X|X||
|[Elemental Kin](ref/arc-barbarian/elemental-kin)|||||||||||||||||||||X|||||||||
|[Fearsome Defender](ref/arc-barbarian/fearsome-defender)||||X|||||||||||||||||X||||||X|X||
|[Feral Gnasher](ref/arc-barbarian/feral-gnasher)||||X|||||||X|||||||||||X|X|X|X|X||X|X|
|[Flesheater](ref/arc-barbarian/flesheater)||||||X|X||X||X|||X|||X||||||||||X|X||
|[Geminate Invoker](ref/arc-barbarian/geminate-invoker)|X|X||||X||||||X||X||X|||||X|||||||||
|[Giant Stalker](ref/arc-barbarian/giant-stalker)||||||X|||||||||||||||X||||||X|||
|[Hateful Rager](ref/arc-barbarian/hateful-rager)||||||X|||||X|||X|||X|||X||||X||||X||
|[Hurler](ref/arc-barbarian/hurler)||||X||||||||||||||||||||||||||
|[Invulnerable Rager](ref/arc-barbarian/invulnerable-rager)|||X||||||||||||||||||X||||||X|X||
|[Jungle Rager](ref/arc-barbarian/jungle-rager)|||X||||||||||||||||||X||||||X|X||
|[Mad Dog](ref/arc-barbarian/mad-dog)|||X||X|X|||||X||X||X||X||X||||||||X|X||
|[Mooncursed](ref/arc-barbarian/mooncursed)||||||X|X||X|||||||||||||||||||X||
|[Mounted Fury](ref/arc-barbarian/mounted-fury)||||X|||||||||||||||||||||||X|X||
|[Numerian Liberator](ref/arc-barbarian/numerian-liberator)||X|||X||||||||||||||||||||||X|X||
|[Pack Hunter](ref/arc-barbarian/pack-hunter)||||||||||X|||X||||||||X|||||||||
|[Pack Rager](ref/arc-barbarian/pack-rager)|||X||||||||X||X||X||X||X|||||||||||
|[Primal Hunter](ref/arc-barbarian/primal-hunter)||||X||X||||||||||||||||||||||||
|[Raging Cannibal](ref/arc-barbarian/raging-cannibal)|||X||||||||X||||||||||X||||||X|X||
|[Savage Barbarian](ref/arc-barbarian/savage-barbarian)|||X||||||||||||||||||X|||||||||
|[Savage Technologist](ref/arc-barbarian/savage-technologist)||X||||X|||||||||||||||||||||X|X|X|
|[Scarred Rager](ref/arc-barbarian/scarred-rager)||||X|||||||||||||||||X||||||X|X||
|[Sea Reaver](ref/arc-barbarian/sea-reaver)||||X|||||||||||||||||X||||||X|X|X|
|[Sharptooth](ref/arc-barbarian/sharptooth)||||X|||||||||X|||X|||||X||||||X|X||
|[Shoanti Burn Rider](ref/arc-barbarian/shoanti-burn-rider)||||X||||||||X||X||X||X|||X||||||X|X||
|[Superstitious](ref/arc-barbarian/superstitious)|||X||||||||||||||||||X|||||||||
|[Titan Mauler](ref/arc-barbarian/titan-mauler)||||X|X||||||||||||||||X||||||X|X||
|Totem Warrior||||||||||||||||||||||||||||||
|[True Primitive](ref/arc-barbarian/true-primitive)||||X|||||||||||||||||X||||||||X|
|[Untamed Rager](ref/arc-barbarian/untamed-rager)|||X||||||||||||||||||X||||||X|X||
|[Urban Barbarian](ref/arc-barbarian/urban-barbarian)||X||X||X|||||||||||||||||||||||X|
|[Wild Rager](ref/arc-barbarian/wild-rager)||||||X|||||||||||||||||||||X|X||
|[Wildborn](ref/arc-barbarian/wildborn)|||X|||||||X|||||||||||X||||||||X|

### Favored Class Bonuses

_The favored class options for barbarian are listed on the
[separate class options page](ref/carried/advanced-race-guide/rules/core-races/alternate-racial-rules#favored-class-options)._
