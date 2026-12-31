+++
id = "ref/class/cavalier"
kind = "class"
title = "Cavalier"
aon = "ClassDisplay.aspx?ItemName=Cavalier"
source_ids = ["advanced-players-guide", "chronicle-of-legends"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "cavalier", path = "json/classes5.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "32"
[[sources]]
publication = "chronicle-of-legends"
page = "4, 28"

[fields]
kind = "class"
class_type = "base"
hit_die = "d10"
skill_ranks = "4 + Int modifier"
features = [
  { anchor = "challenge", level = 1 },
  { anchor = "mount", level = 1 },
  { anchor = "order", level = 1 },
  { anchor = "tactician", level = 1 },
  { anchor = "cavalier-s-charge", level = 3 },
  { anchor = "expert-trainer", level = 4 },
  { anchor = "banner", level = 5 },
  { anchor = "bonus-feat", level = 6 },
  { anchor = "greater-tactician", level = 9 },
  { anchor = "mighty-charge", level = 11 },
  { anchor = "demanding-challenge", level = 12 },
  { anchor = "greater-banner", level = 14 },
  { anchor = "master-tactician", level = 17 },
  { anchor = "supreme-charge", level = 20 },
]
+++

While many warriors strive to perfect their art, spending all of their time honing their skill at
martial arms, others spend as much effort dedicating themselves to a cause. These warriors, known as
cavaliers, swear themselves to a purpose, serving it above all else. Cavaliers are skilled at
fighting from horseback, and are often found charging across a battlefield, with the symbol of their
order trailing on a long, fluttering banner. The cavalier's true power comes from the conviction of
his ideals, the oaths that he swears, and the challenges he makes.

**Role:** Cavaliers tend to marshal forces on the battlefield, using their mounted talents and
challenges to control the flow of the fight. Outside of battle, cavaliers can be found advancing
their cause through diplomacy and, if needed, subterfuge. The cavalier is no stranger to courtly
intrigue and can hold his own in even the most delicate of social situations.

**Alignment:** Any

**Hit Die:** d10

**Starting Wealth:** 5d6 × 10 gp (average 175 gp)

**Skill Points per Level:** 4 + Int modifier

**Class Skills (Str):** Climb, Swim

**Class Skills (Dex):** Ride

**Class Skills (Int):** Craft (any)

**Class Skills (Wis):** Profession (any), Sense Motive

**Class Skills (Cha):** Bluff, Diplomacy, Handle Animal, Intimidate

### Class Table {#sec-class-features}

|Level|Base Attack Bonus|Fort Save|Ref Save|Will Save|Special|
| --- | --- | --- | --- | --- | --- |
|1st|+1|+2|+0|+0|Challenge 1/day, mount, order, tactician|
|2nd|+2|+3|+0|+0|Order ability|
|3rd|+3|+3|+1|+1|Cavalier's charge|
|4th|+4|+4|+1|+1|Challenge 2/day, expert trainer|
|5th|+5|+4|+1|+1|Banner|
|6th|+6/+1|+5|+2|+2|Bonus feat|
|7th|+7/+2|+5|+2|+2|Challenge 3/day|
|8th|+8/+3|+6|+2|+2|Order ability|
|9th|+9/+4|+6|+3|+3|Greater tactician|
|10th|+10/+5|+7|+3|+3|Challenge 4/day|
|11th|+11/+6/+1|+7|+3|+3|Mighty charge|
|12th|+12/+7/+2|+8|+4|+4|Bonus feat, demanding challenge|
|13th|+13/+8/+3|+8|+4|+4|Challenge 5/day|
|14th|+14/+9/+4|+9|+4|+4|Greater banner|
|15th|+15/+10/+5|+9|+5|+5|Order ability|
|16th|+16/+11/+6/+1|+10|+5|+5|Challenge 6/day|
|17th|+17/+12/+7/+2|+10|+5|+5|Master tactician|
|18th|+18/+13/+8/+3|+11|+6|+6|Bonus feat|
|19th|+19/+14/+9/+4|+11|+6|+6|Challenge 7/day|
|20th|+20/+15/+10/+5|+12|+6|+6|Supreme charge|

### Class Features {#class-features}

The following are the class features of the cavalier.

#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}

Cavaliers are proficient with all simple and martial weapons, with all types of armor (heavy, light,
and medium) and with shields (except tower shields).

#### Challenge (Ex) {#challenge}

Once per day, a cavalier can challenge a foe to combat. As a swift action, the cavalier chooses one
target within sight to challenge. The cavalier's melee attacks deal extra damage whenever the
attacks are made against the target of his challenge. This extra damage is equal to the cavalier's
level. The cavalier can use this ability once per day at 1st level, plus one additional time per day
for every three levels beyond 1st, to a maximum of seven times per day at 19th level.

Challenging a foe requires much of the cavalier's concentration. The cavalier takes a -2 penalty to
his Armor Class, except against attacks made by the target of his challenge.

The challenge remains in effect until the target is dead or unconscious or until the combat ends.
Each cavalier's challenge also includes another effect which is listed in the section describing the
cavalier's order.

#### Mount (Ex) {#mount}

A cavalier gains the service of a loyal and trusty steed to carry him into battle. This mount
functions as a druid's [animal companion](ref/sidekick/animal-companion), using the cavalier's level
as his effective druid level. The creature must be one that he is capable of riding and is suitable
as a mount. A Medium cavalier can select a [camel](ref/companion/camel) or a
[horse](ref/companion/horse). A Small cavalier can select a [pony](ref/companion/pony) or
[wolf](ref/companion/wolf), but can also select a [boar](ref/companion/boar) or a
[dog](ref/companion/dog) if he is at least 4th level. The GM might approve other animals as suitable
mounts.

A cavalier does not take an armor check penalty on Ride checks while riding his mount. The mount is
always considered combat trained and begins play with
[Light Armor Proficiency](ref/feat/armor-proficiency-light) as a bonus feat. A cavalier's mount does
not gain the share spells special ability.

A cavalier's bond with his mount is strong, with the pair learning to anticipate each other's moods
and moves. Should a cavalier's mount die, the cavalier may find another mount to serve him after 1
week of mourning. This new mount does not gain the link, evasion, devotion, or improved evasion
special abilities until the next time the cavalier gains a level.

##### Cavalier Mounts (Wilderness Origins page 23) {#cavalier-mounts-wilderness-origins}

A Medium cavalier can select an [axe beak](ref/companion/axe-beak), [elk](ref/companion/elk),
[giant tortoise](ref/companion/tortoise-giant), [giant seahorse](ref/companion/seahorse-giant), or
[giraffe](ref/companion/giraffe) as a mount. A Small cavalier can select an
[antelope](ref/companion/antelope), [giant weasel](ref/companion/weasel-giant),
[kangaroo](ref/companion/kangaroo), lizard ([giant gecko](ref/companion/lizard-giant-gecko)),
[ram](ref/companion/ram), or [stag](ref/companion/stag) as a mount. The augmented companion,
bodyguard, bully, daredevil, draconic companion, racer, and wrecker companion archetypes are all
particularly appropriate for a cavalier's mount.

##### Cavalier Mounts (Ultimate Wilderness page 178) {#cavalier-mounts-ultimate-wilderness}

A Medium cavalier can select a [zebra](ref/companion/zebra) as a mount. A Small cavalier can select
a [capybara](ref/companion/capybara), [reindeer](ref/companion/reindeer), or
[wolfdog](ref/companion/wolfdog) as a mount.

#### Order (Ex) {#order}

At 1st level, a cavalier must pledge himself to a specific [order](ref/ability/orders). The order
grants the cavalier a number of bonuses, class skills, and special abilities. In addition, each
order includes a number of edicts that the cavalier must follow. If he violates any of these edicts,
he loses the benefits from his order's challenge ability for 24 hours. The violation of an edict is
subject to GM interpretation.

A cavalier cannot change his order without undertaking a lengthy process to dedicate himself to a
new cause. When this choice is made, he immediately loses all of the benefits from his old order. He
must then follow the edicts of his new order for one entire level without gaining any benefits from
that order. Once accomplished, he gains all of the bonuses from his new order. Note that the names
of these orders might vary depending upon the campaign setting or GM's preference.

#### Tactician (Ex) {#tactician}

At 1st level, a cavalier receives a teamwork feat as a bonus feat. He must meet the prerequisites
for this feat. As a standard action, the cavalier can grant this feat to all allies within 30 feet
who can see and hear him. Allies retain the use of this bonus feat for 3 rounds plus 1 round for
every two levels the cavalier possesses. Allies do not need to meet the prerequisites of these bonus
feats. The cavalier can use this ability once per day at 1st level, plus one additional time per day
at 5th level and for every 5 levels thereafter.

#### Cavalier's Charge (Ex) {#cavalier-s-charge}

At 3rd level, a cavalier learns to make more accurate [charge](ref/rule/charge) attacks while
mounted. The cavalier receives a +4 bonus on melee attack rolls on a charge while mounted (instead
of the normal +2). In addition, the cavalier does not suffer any penalty to his AC after making a
charge attack while mounted.

#### Expert Trainer (Ex) {#expert-trainer}

At 4th level, a cavalier learns to train mounts with speed and unsurpassed expertise. The cavalier
receives a bonus equal to 1/2 his cavalier level whenever he uses
[Handle Animal](ref/skill/handle-animal) on an animal that serves as a mount. In addition, he can
reduce the time needed to teach a mount a new [trick](ref/ability/animal-tricks) or train a mount
for a general purpose to 1 day per 1 week required by increasing the DC by +5. He can also train
more than one mount at once, although each mount after the first adds +2 to the DC.

#### Banner (Ex) {#banner}

At 5th level, a cavalier's banner becomes a symbol of inspiration to his allies and companions. As
long as the cavalier's banner is clearly visible, all allies within 60 feet receive a +2 morale
bonus on saving throws against fear and a +1 morale bonus on attack rolls made as part of a charge.
At 10th level, and every five levels thereafter, these bonuses increase by +1. The banner must be at
least Small or larger and must be carried or displayed by the cavalier or his mount to function.

##### Flying the Flag of War (Chronicle of Legends page 4) {#flying-the-flag-of-war}

Some knights inspire and direct their allies with specialized tactics. A cavalier or samurai can
select one of the following battle standards upon gaining the banner class feature, and its benefits
replace the normal benefits of the banner and greater banner class features. A battle standard
functions as the banner or greater banner class feature except where otherwise noted. A cavalier or
samurai who replaces the banner or greater banner class feature via an archetype cannot select a
battle standard, with the following exception: a standard bearer cavalier can select a battle
standard at 1st level, and its effects increase as per the standard bearer's banner.

##### Fleet Standard (Ex) (Chronicle of Legends page 4) {#fleet-standard}

These banners are common among Jininese samurai. An ally who benefits from this standard increases
her land speed by 5 feet and gains a +1 dodge bonus to AC during any round in which she moved at
least 10 feet. This increase to land speed is an enhancement bonus. At 10th level and every 5 levels
thereafter, the bonus to speed increases by 5 feet. At 14th level, an ally benefiting from the
banner gains a +2 morale bonus on Reflex saving throws against effects that target an area, such as
[fireball](ref/spell/fireball) or [breath weapons](ref/umr/breath-weapon). When the cavalier or
samurai waves this standard, each ally within 60 feet can move up to her speed as an immediate
action.

##### Jinx Standard (Ex) (Chronicle of Legends page 4) {#jinx-standard}

These grim fetishes are common among Jadwiga cavaliers. An ally who benefits from this standard
gains a +1 bonus on caster level checks to bypass [spell resistance](ref/rule/spell-resistance) and
a +1 bonus to the DC of her hexes and necromancy or enchantment spell she casts. At 10th level and
every 5 levels thereafter, the bonus on caster level checks increases by 1. At 14th level, an ally
benefiting from the banner gains a +2 morale bonus on saving throws against spells or effects that
deal hit point damage. When the cavalier or samurai waves this standard, a number of allies equal to
the cavalier or samurai's Charisma modifier (minimum 1) within 60 feet can attempt an Intimidate
check to demoralize a foe as an immediate action.

##### Knave Standard (Ex) (Chronicle of Legends page 4) {#knave-standard}

The knave standard is common among cavaliers of the River Kingdoms. An ally who benefits from this
standard gains a +2 dodge bonus to AC against attacks of opportunity provoked by movement and a +1
morale bonus on attack rolls that benefit from [flanking](ref/rule/flanking). At 10th level and
every 5 levels thereafter, the bonus to AC increases by 1. At 14th level, an ally benefiting from
the banner gains [sneak attack](ref/ability/sneak-attack) +1d6; this stacks with other sources of
sneak attack. When the cavalier or samurai waves this standard, a number of allies equal to the
cavalier or samurai's Charisma modifier (minimum 1) within 60 feet can each attempt a
[feint](ref/rule/feint) against a foe she threatens as an immediate action.

##### Stalwart Standard (Ex) (Chronicle of Legends page 4) {#stalwart-standard}

These banners are common among the dwarven defenders of Kraggodan. An ally who benefits from this
standard gains a +2 morale bonus to CMD and a +1 morale bonus on attack rolls to creatures
threatening an ally. At 10th level and every 5 levels thereafter, the bonus to CMD increases by +1.
At 14th level, an ally benefiting from the banner is treated as one size category larger for the
purposes of determining which creatures can affect him with combat maneuvers. When the cavalier or
samurai waves this standard, each ally within 60 feet can move up to 10 feet without provoking
attacks of opportunities and ignoring [difficult terrain](ref/rule/terrain-and-obstacles) as an
immediate action.

#### Bonus Feat {#bonus-feat}

At 6th level, and at every six levels thereafter, a cavalier gains a bonus feat in addition to those
gained from normal advancement. These bonus feats must be selected from those listed as combat
feats. The cavalier must meet the prerequisites of these bonus feats.

#### Greater Tactician (Ex) {#greater-tactician}

At 9th level, the cavalier receives an additional teamwork feat as a bonus feat. He must meet the
prerequisites for this feat. The cavalier can grant this feat to his allies using the tactician
ability. Using the tactician ability is a swift action.

#### Mighty Charge (Ex) {#mighty-charge}

At 11th level, a cavalier learns to make devastating charge attacks while mounted. Double the threat
range of any weapons wielded during a charge while mounted. This increase does not stack with other
effects that increase the threat range of the weapon. In addition, the cavalier can make a free
[bull rush](ref/rule/bull-rush), [disarm](ref/rule/disarm), [sunder](ref/rule/sunder), or
[trip](ref/rule/trip) combat maneuver if his charge attack is successful. This free combat maneuver
does not provoke an attack of opportunity.

#### Demanding Challenge (Ex) {#demanding-challenge}

At 12th level, whenever a cavalier declares a challenge, his target must pay attention to the threat
he poses. As long as the target is within the threatened area of the cavalier, it takes a -2 penalty
to its AC from attacks made by anyone other than the cavalier.

#### Greater Banner (Ex) {#greater-banner}

At 14th level, the cavalier's banner becomes a rallying call to his allies. All allies within 60
feet receive a +2 morale bonus on saving throws against charm and compulsion spells and effects. In
addition, while his banner is displayed, the cavalier can spend a standard action to wave the banner
through the air, granting all allies within 60 feet an additional saving throw against any one spell
or effect that is targeting them. This save is made at the original DC. Spells and effects that do
not allow saving throws are unaffected by this ability. An ally cannot benefit from this ability
more than once per day.

#### Master Tactician (Ex) {#master-tactician}

At 17th level, the cavalier receives an additional teamwork feat as a bonus feat. He must meet the
prerequisites for this feat. The cavalier can grant this feat to his allies using the tactician
ability. Whenever the cavalier uses the tactician ability, he grants any two teamwork feats that he
knows. He can select from any of his teamwork feats, not just his bonus feats.

#### Supreme Charge (Ex) {#supreme-charge}

At 20th level, whenever the cavalier makes a charge attack while mounted, he deals double the normal
amount of damage (or triple if using a [lance](ref/eq-weapon/lance)). In addition, if the cavalier
confirms a critical hit on a charge attack while mounted, the target is [stunned](ref/misc/stunned)
for 1d4 rounds. A Will save reduces this to [staggered](ref/misc/staggered) for 1d4 rounds. The DC
is equal to 10 + the cavalier's base attack bonus.

### Cavalier Orders {#cavalier-orders}

The following orders represent the most common chosen by cavaliers. Members of these orders are not
necessarily bound together, but some organizations do exist that are comprised of cavaliers that all
belong to one specific order.

### Alternate Capstones

**Source** Chronicle of Legends pg. 28\
When a character reaches the 20th level of a class, she gains a powerful class feature or ability,
sometimes referred to as a capstone. The following section provides new capstones for characters to
select at 20th level. A character can select one of the following capstones in place of the capstone
provided by her class. Some capstones are for specific classes, while others are for a range of
classes that qualify for them. In some cases, a capstone specifies what ability it replaces. A
character can't select a new capstone if she has previously traded away her class capstone via an
archetype. Clerics and wizards can receive a capstone at 20th level, despite not having one to begin
with. A character that gains certain abilities may be eligible for capstones other than those listed
below.

**Tactical Genius (Ex)**

At 20th level, the cavalier is a maestro of the battlefield, commanding and moving troops like so
many game pieces. The cavalier gains a bonus teamwork feat, can grant up to three bonus feats with
_tactician,_ and increases the range of _tactician_ by 90 feet.

**Also available:** Great Beast

### Archetypes

**Source** Advanced Player's Guide pg. 72\
From the noble paladin to the skillful rogue, each class draws upon a central archetype. Yet, beyond
that basic concept exists the potential for innumerable interpretations, details, and refinements;
and some archetypes prove pervasive and exciting enough to see use in play time and time again.

To help players interested in creating iconic fantasy characters, **archetypes** were introduced.
These optional features represent a unique view of what a class deliberately designed to capture a
specific character archetype might become. While the types of options presented for each class
differ, each subsystem is customized to best serve that class, emulate the abilities and talents of
classic fantasy archetypes, and expand players' freedom to design exactly the characters they
desire.

**Beast Rider**

**Class:** cavalier

**Modifies or Replaces:** Weapon and Armor Proficiency; Mount; Expert Trainer

**Description:** Where some cavaliers are simply skilled with horses or well-trained knights, the
beast rider spends his life in constant pursuit of the most perfect mount, forming bonds with
greater, more powerful, and more exotic creatures.

**Castellan**

**Class:** cavalier

**Modifies or Replaces:** Mount; Cavalier's Charge; Expert Trainer; Mighty Charge; Demanding
Challenge; Supreme Charge

**Description:** A castellan is a cavalier who dedicates himself to the defense of a castle or
walled city.

**Charger**

**Class:** cavalier

**Modifies or Replaces:** Class Skills; Weapon/Armor Proficiencies; Mount; Cavalier's Charge; Expert
Trainer; Mighty Charge

**Description:** (Centaur Only) No warrior better epitomizes the centaur's devastating martial power
than the charger.

**Circuit Judge**

**Class:** cavalier

**Modifies or Replaces:** Tactician; Greater Tactician; Master Tactician; Challenge; Demanding
Challenge

**Description:** A circuit judge claims a specific region, becoming an expert in the local laws and,
perhaps, becoming a fearsome executioner.

**Constable**

**Class:** cavalier

**Modifies or Replaces:** Class Skills; Mount; Cavalier's Charge; Expert Trainer; Banner; Mighty
Charge; Supreme Charge; Greater Banner

**Description:** Constables keep order in the narrow streets and dark alleys of settlements.

**Courtly Knight**

**Class:** cavalier

**Modifies or Replaces:** Tactician; Greater Tactician; Master Tactician

**Description:** These courtly knights are equally at home in a duel with words or swords.

**Daring Champion**

**Class:** cavalier

**Modifies or Replaces:** Weapon/Armor Proficiencies; Mount; Cavalier's Charge; Expert Trainer;
Mighty Charge; Supreme Charge

**Description:** While many cavaliers are the champions of old fighting forms, some younger, more
daring cavaliers mix a martial style influenced by the lighter armored and more flamboyant
swashbuckler forms with the dedication of cavalier orders.

**Daring General**

**Class:** cavalier

**Modifies or Replaces:** Bonus Feats; Demanding Challenge; Supreme Charge

**Description:** Those cavaliers most gifted at command often become daring generals.

**Disciple of the Pike**

**Class:** cavalier

**Modifies or Replaces:** Mount; Cavalier's Charge; Expert Trainer; Banner; Greater Banner; Mighty
Charge; Supreme Charge

**Description:** The Hellknight Order of the Pike are renowned monster hunters, taking on large game
using ancient weapon arts combined with modern equipment.

**Drakerider**

**Class:** cavalier

**Modifies or Replaces:** Mount; Tactician; Cavalier's Charge; Expert Trainer; Banner; Greater
Tactician; Greater Banner; Master Tactician

**Description:** While many cavaliers dream of riding a dragon into battle, drakeriders come to
learn that the reality involves far more effort than they had expected.

**Emissary**

**Class:** cavalier

**Modifies or Replaces:** Weapon and Armor Proficiency; Tactician; Banner; Greater Tactician;
Greater Banner; Supreme Charge

**Description:** Some cavaliers focus more on speed and mobility than they do on the raw power of
the mounted charge.

**Esquire**

**Class:** cavalier

**Modifies or Replaces:** Mount; Cavalier's Charge; Expert Trainer; Banner; Mighty Charge; Supreme
Charge

**Description:** The esquire is a roving knight who acquires the services of a faithful follower -
an aide-de-camp - who serves as the esquire's assistant, spear carrier, and guard.

**Fell Rider**

**Class:** cavalier

**Modifies or Replaces:** Mount; Cavalier's Charge; Expert Trainer; Banner; Mighty Charge; Greater
Banner; Supreme Charge

**Description:** (Hobgoblin Only) The fell rider rides a bestial steed, a mount mastered by him
alone. He tramples his enemies down, leaving twisted bodies in his wake, and fear rides with him.

**First Mother's Fang**

**Class:** cavalier

**Modifies or Replaces:** Class Skills; Weapon Proficiencies; Mount; Order

**Description:** A first mother's fang acts as a servant of his nation, a skilled general and
tactician in times of war and a noble governor during times of peace.

**Gallant**

**Class:** cavalier

**Modifies or Replaces:** Alignment; Order; Banner; Greater Banner

**Description:** Gallants embody the virtues of honor, generosity, and civility. Their personal
symbol serves as an inspiration to others in a courtly setting as much as on a battlefield.

**Gendarme**

**Class:** cavalier

**Modifies or Replaces:** Tactician; Bonus Feats; Greater Tactician; Master Tactician; Supreme
Charge

**Description:** The gendarme cares less for the finer points of tactical precision than he does for
the exhilaration of the charge: the rush of wind through the visor of his helmet, the feel of his
couched lance, the satisfying shriek of armor giving way before his weapon's force as the point
drives past metal into his foes.

**Ghost Rider**

**Class:** cavalier

**Modifies or Replaces:** Mount; Tactician; Greater Tactician; Master Tactician; Cavalier's Charge;
Expert Trainer; Banner; Mighty Charge; Greater Banner

**Description:** Ghost riders are conflicted warriors who use the powers of the phantasmal dead even
while seeking out and banishing the corruption of undeath from plagued communities.

**Green Knight**

**Class:** cavalier

**Modifies or Replaces:** Tactician; Mount; Order; Cavalier's Charge; Expert Trainer; Banner;
Greater Tactician; Mighty Charge; Greater Banner; Master Tactician; Supreme Charge

**Description:** Some knights serve nature itself and can be found protecting unspoiled natural
places or serving fey beings.

**Herald Squire**

**Class:** cavalier

**Modifies or Replaces:** Tactician; 2nd-level Order Ability; Cavalier's Charge

**Description:** The herald squire is the eyes and ears of a traveling knight.

**Honor Guard**

**Class:** cavalier

**Modifies or Replaces:** Challenge; Cavalier's Charge; Mighty Charge; Demanding Challenge

**Description:** Certain cavaliers are trained not as advance combatants, but as loyal guards,
standing as firm defenders in the face of threats to their chosen charge.

**Hooded Knight**

**Class:** cavalier

**Modifies or Replaces:** Class Skills; Mount; Tactician; Greater Tactician; Master Tactician

**Description:** Some cavaliers wander the lonely roads of the world - any world, including the
First World - protecting travelers and acting as their honor guard.

**Huntmaster**

**Class:** cavalier

**Modifies or Replaces:** Class Skills; Weapon/Armor Proficiency; Challenge; Mount; Tactician;
Greater Tactician; Master Tactician; Cavalier's Charge; Expert Trainer; Banner; Bonus Feats; Mighty
Charge; Greater Banner; Supreme Charge

**Description:** Huntmasters train the beasts favored by lordly castes into swift and deadly
trackers.

**Hussar**

**Class:** cavalier

**Modifies or Replaces:** Armor Proficiencies; Class Skills; Tactician; Banner; Greater Banner;
Bonus Feats; Greater Tactician; Master Tactician

**Description:** Agile and maneuverable cavalry, hussars make up for their relatively light armor
with their speed and cunning.

**Knight of Arnisant**

**Class:** cavalier

**Modifies or Replaces:** Tactician; Expert Trainer; Banner; Greater Tactician; Demanding Challenge

**Description:** The cavaliers known as knights of Arnisant revere the famous general who was
crucial in the defeat of the Whispering Tyrant, the powerful wizard-king. Knights of Arnisant call
upon Arnisant to grant them protection from evil magic, just as the Shield of Aroden protected him.

**Luring Cavalier**

**Class:** cavalier

**Modifies or Replaces:** Challenge; Cavalier's Charge; Mighty Charge; Demanding Challenge; Supreme
Charge

**Description:** Those who study the perfection of strategy and tactics know that picking the
battlefield can grant advantages that only overwhelming numbers of allies can eclipse.

**Musketeer**

**Class:** cavalier

**Modifies or Replaces:** Weapon and Armor Proficiency; Mount; Expert Trainer

**Description:** Some cavaliers are entrusted by their masters with the care and use of expensive
and powerful oddities - firearms.

**Oceanrider**

**Class:** cavalier

**Modifies or Replaces:** Armor Proficiency; Mount; Expert Trainer

**Description:** Oceanriders are underwater cavaliers who ride dolphins, orcas, or seahorses.

**Qabarat Outrider**

**Class:** cavalier

**Modifies or Replaces:** Armor Proficiency; Tactician; Greater Tactician; Master Tactician; Banner;
Greater Banner

**Description:** (Lashunta Only) The war colleges of the Castrovelian city-state of Qabarat produce
a distinctive breed of cavalier known as the Qabarat outrider. In defense of the lashunta
city-states, outriders lead small units of regular troops, the members of which can link minds with
one another to form bonds in battle few can match.

**Qadiran Horselord**

**Class:** cavalier

**Modifies or Replaces:** Weapon and Armor Proficiency; Mount; Tactician; Cavalier's Charge;
6th-level Bonus Feat; Greater Tactician; Master Tactician

**Description:** Much like the breed of horses they ride, Qadiran horselords pride themselves on
their mobility and endurance.

**Saurian Champion**

**Class:** cavalier

**Modifies or Replaces:** Class Skills; Weapon/Armor Proficiencies; Challenge; Order; Mount;
Tactician; Greater Tactician; Master Tactician; Banner; Greater Banner

**Description:** These primeval cavaliers idolize dinosaurs as apex predators and value them as
powerful, oversized mounts.

**Sister-in-Arms**

**Class:** cavalier

**Modifies or Replaces:** Challenge; Order; Mount; Cavalier's Charge; Expert Trainer; Mighty Charge;
Supreme Charge

**Description:** Some of the most charismatic Gray Maidens combine their devotion to their sisters
with the intense tactical training they received, learning to perfectly direct their companions and
inspiring them to survive and emerge victorious.

**Spellscar Drifter**

**Class:** cavalier

**Modifies or Replaces:** Weapon/Armor Proficiency; Tactician; Cavalier's Charge; Banner; Bonus
Feats; Greater Tactician; Mighty Charge; Demanding Challenge; Master Tactician; Supreme Charge

**Description:** Spellscar drifters are self-reliant and always keep their firearms loaded - in the
Spellscar Desert, a rider with a slow draw doesn't live long.

**Standard Bearer**

**Class:** cavalier

**Modifies or Replaces:** Mount; Banner; Mighty Charge; Supreme Charge

**Description:** Some cavaliers prefer to stand away from the fray, their banners a beacon shining
brightly over the battlefield, rallying their troops to victory.

**Strategist**

**Class:** cavalier

**Modifies or Replaces:** Tactician; Expert Trainer; Greater Banner; 18th-level Bonus Feat

**Description:** Some cavaliers make a lifelong mission out of their exceptional ability to direct
troops on the battlefield, combining tactical insight with a preternatural skill at improving the
teamwork of their allies in order to win the day.

**Verdivant**

**Class:** cavalier

**Modifies or Replaces:** Mount; Expert Trainer; Tactician; Banner; Greater Tactician; Greater
Banner; Master Tactician; Bonus Feats; Cavalier's Charge

**Description:** Some vine leshys' spirits are vibrant enough to project this animus beyond their
own bodies

**Vermin Tamer**

**Class:** cavalier

**Modifies or Replaces:** Mount; Expert Trainer; Demanding Challenge

**Description:** Due to the strange terrain, the lack of sunlight, and numerous other hazards,
keeping a traditional mount in the Darklands can prove difficult. Cavaliers native to or traveling
the region may choose to tame local creatures instead.

**Wave Rider**

**Class:** cavalier

**Modifies or Replaces:** Weapon/Armor Proficiency; Mount

**Description:** Throughout the Inner Sea region, wave riders patrol harbors, keeping them safe from
dangerous sea creatures and watching for smugglers. The most famous of these is the
hippocampus-riding Sea Cavalry of Absalom.

### Archetypes by Feature

|Archetype|Alignment|Armor Proficiency|Banner|Greater Banner|Bonus Feats|6th-level Bonus Feat|18th-level Bonus Feat|Cavalier's Charge|Mighty Charge|Supreme Charge|Challenge|Demanding Challenge|Class Skills|Expert Trainer|Mount|Order|2nd-level Order Ability|Tactician|Greater Tactician|Master Tactician|Weapon Proficiency|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|[Beast Rider](ref/arc-cavalier/beast-rider)||X||||||||||||X|X||||||X|
|[Castellan](ref/arc-cavalier/castellan)||||||||X|X|X||X||X|X|||||||
|[Charger](ref/arc-cavalier/charger)||X||||||X|X||||X|X|X||||||X|
|[Circuit Judge](ref/arc-cavalier/circuit-judge)|||||||||||X|X||||||X|X|X||
|[Constable](ref/arc-cavalier/constable)|||X|X||||X|X|X|||X|X|X|||||||
|[Courtly Knight](ref/arc-cavalier/courtly-knight)||||||||||||||||||X|X|X||
|[Daring Champion](ref/arc-cavalier/daring-champion)||X||||||X|X|X||||X|X||||||X|
|[Daring General](ref/arc-cavalier/daring-general)|||||X|||||X||X||||||||||
|[Disciple of the Pike](ref/arc-cavalier/disciple-of-the-pike)|||X|X||||X|X|X||||X|X|||||||
|[Drakerider](ref/arc-cavalier/drakerider)|||X|X||||X||||||X|X|||X|X|X||
|[Emissary](ref/arc-cavalier/emissary)||X|X|X||||||X||||||||X|X||X|
|[Esquire](ref/arc-cavalier/esquire)|||X|||||X|X|X||||X|X|||||||
|[Fell Rider](ref/arc-cavalier/fell-rider)|||X|X||||X|X|X||||X|X|||||||
|[First Mother's Fang](ref/arc-cavalier/first-mothers-fang)|||||||||||||X||X|X|||||X|
|[Gallant](ref/arc-cavalier/gallant)|X||X|X||||||||||||X||||||
|[Gendarme](ref/arc-cavalier/gendarme)|||||X|||||X||||||||X|X|X||
|[Ghost Rider](ref/arc-cavalier/ghost-rider)|||X|X||||X|X|||||X|X|||X|X|X||
|[Green Knight](ref/arc-cavalier/green-knight)|||X|X||||X|X|X||||X|X|X||X|X|X||
|[Herald Squire](ref/arc-cavalier/herald-squire)||||||||X|||||||||X|X||||
|[Honor Guard](ref/arc-cavalier/honor-guard)||||||||X|X||X|X||||||||||
|[Hooded Knight](ref/arc-cavalier/hooded-knight)|||||||||||||X||X|||X|X|X||
|[Huntmaster](ref/arc-cavalier/huntmaster)||X|X|X|X|||X|X|X|X||X|X|X|||X|X|X|X|
|[Hussar](ref/arc-cavalier/hussar)||X|X|X|X||||||||X|||||X|X|X||
|[Knight of Arnisant](ref/arc-cavalier/knight-of-arnisant)|||X|||||||||X||X||||X|X|||
|[Luring Cavalier](ref/arc-cavalier/luring-cavalier)||||||||X|X|X|X|X||||||||||
|[Musketeer](ref/arc-cavalier/musketeer)||X||||||||||||X|X||||||X|
|[Oceanrider](ref/arc-cavalier/oceanrider)||X||||||||||||X|X|||||||
|[Qabarat Outrider](ref/arc-cavalier/qabarat-outrider)||X|X|X||||||||||||||X|X|X||
|[Qadiran Horselord](ref/arc-cavalier/qadiran-horselord)||X||||X||X|||||||X|||X|X|X|X|
|[Saurian Champion](ref/arc-cavalier/saurian-champion)||X|X|X|||||||X||X||X|X||X|X|X|X|
|[Sister-in-Arms](ref/arc-cavalier/sister-in-arms)||||||||X|X|X|X|||X|X|X||||||
|[Spellscar Drifter](ref/arc-cavalier/spellscar-drifter)||X|X||X|||X|X|X||X||||||X|X|X|X|
|[Standard Bearer](ref/arc-cavalier/standard-bearer)|||X||||||X|X|||||X|||||||
|[Strategist](ref/arc-cavalier/strategist)||||X|||X|||||||X||||X||||
|[Verdivant](ref/arc-cavalier/verdivant)|||X|X|X|||X||||||X|X|||X|X|X||
|[Vermin Tamer](ref/arc-cavalier/vermin-tamer)||||||||||||X||X|X|||||||
|[Wave Rider](ref/arc-cavalier/wave-rider)||X|||||||||||||X||||||X|

### Favored Class Bonuses

_The favored class options for cavalier are listed on the
[separate class options page](ref/carried/advanced-race-guide/rules/core-races/alternate-racial-rules#favored-class-options)._
