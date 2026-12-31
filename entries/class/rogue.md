+++
id = "ref/class/rogue"
kind = "class"
title = "Rogue"
aon = "ClassDisplay.aspx?ItemName=Rogue"
source_ids = ["core-rulebook", "chronicle-of-legends", "advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rogue", path = "json/classes8.json" },
]
[[sources]]
publication = "core-rulebook"
page = "67"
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
skill_ranks = "8 + Int modifier"
features = [
  { anchor = "sneak-attack", level = 1 },
  { anchor = "trapfinding", level = 1 },
  { anchor = "evasion", level = 2 },
  { anchor = "rogue-talents", level = 2 },
  { anchor = "trap-sense", level = 3 },
  { anchor = "uncanny-dodge", level = 4 },
  { anchor = "improved-uncanny-dodge", level = 8 },
  { anchor = "advanced-talents", level = 10 },
  { anchor = "master-strike", level = 20 },
]
+++

Life is an endless adventure for those who live by their wits. Ever just one step ahead of danger,
rogues bank on their cunning, skill, and charm to bend fate to their favor. Never knowing what to
expect, they prepare for everything, becoming masters of a wide variety of skills, training
themselves to be adept manipulators, agile acrobats, shadowy stalkers, or masters of any of dozens
of other professions or talents. Thieves and gamblers, fast talkers and diplomats, bandits and
bounty hunters, and explorers and investigators all might be considered rogues, as well as countless
other professions that rely upon wits, prowess, or luck. Although many rogues favor cities and the
innumerable opportunities of civilization, some embrace lives on the road, journeying far, meeting
exotic people, and facing fantastic danger in pursuit of equally fantastic riches. In the end, any
who desire to shape their fates and live life on their own terms might come to be called rogues.

**Role:** Rogues excel at moving about unseen and catching foes unaware, and tend to avoid
head-to-head combat. Their varied skills and abilities allow them to be highly versatile, with great
variations in expertise existing between different rogues. Most, however, excel in overcoming
hindrances of all types, from unlocking doors and disarming traps to outwitting magical hazards and
conning dull-witted opponents.

**Alignment:** Any

**Hit Die:** d8

**Starting Wealth:** 4d6 × 10 gp (average 140 gp)

**Skill Points per Level:** 8 + Int modifier

**Class Skills (Str):** Climb, Swim

**Class Skills (Dex):** Acrobatics, Disable Device, Escape Artist, Sleight of Hand, Stealth

**Class Skills (Int):** Appraise, Craft (any), Knowledge (dungeoneering), Knowledge (local),
Linguistics

**Class Skills (Wis):** Perception, Profession (any), Sense Motive

**Class Skills (Cha):** Bluff, Diplomacy, Disguise, Intimidate, Perform (any), Use Magic Device

### Class Table {#sec-class-features}

|Level|Base Attack Bonus|Fort Save|Ref Save|Will Save|Special|
| --- | --- | --- | --- | --- | --- |
|1st|+0|+0|+2|+0|Sneak attack +1d6, trapfinding|
|2nd|+1|+0|+3|+0|Evasion, rogue talent|
|3rd|+2|+1|+3|+1|Sneak attack +2d6, trap sense +1|
|4th|+3|+1|+4|+1|Rogue talent, uncanny dodge|
|5th|+3|+1|+4|+1|Sneak attack +3d6|
|6th|+4|+2|+5|+2|Rogue talent, trap sense +2|
|7th|+5|+2|+5|+2|Sneak attack +4d6|
|8th|+6/+1|+2|+6|+2|Improved uncanny dodge, rogue talent|
|9th|+6/+1|+3|+6|+3|Sneak attack +5d6, trap sense +3|
|10th|+7/+2|+3|+7|+3|Advanced talents, rogue talent|
|11th|+8/+3|+3|+7|+3|Sneak attack +6d6|
|12th|+9/+4|+4|+8|+4|Rogue talent, trap sense +4|
|13th|+9/+4|+4|+8|+4|Sneak attack +7d6|
|14th|+10/+5|+4|+9|+4|Rogue talent|
|15th|+11/+6/+1|+5|+9|+5|Sneak attack +8d6, trap sense +5|
|16th|+12/+7/+2|+5|+10|+5|Rogue talent|
|17th|+12/+7/+2|+5|+10|+5|Sneak attack +9d6|
|18th|+13/+8/+3|+6|+11|+6|Rogue talent, trap sense +6|
|19th|+14/+9/+4|+6|+11|+6|Sneak attack +10d6|
|20th|+15/+10/+5|+6|+12|+6|Master strike, rogue talent|

### Class Features {#class-features}

The following are class features of the rogue.

#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}

Rogues are proficient with all simple weapons, plus the hand crossbow, rapier, sap, shortbow, and
short sword. They are proficient with light armor, but not with shields.

#### Sneak Attack {#sneak-attack}

If a rogue can catch an opponent when he is unable to defend himself effectively from her attack,
she can strike a vital spot for extra damage.

The rogue's attack deals extra damage anytime her target would be denied a Dexterity bonus to AC
(whether the target actually has a Dexterity bonus or not), or when the rogue flanks her target.
This extra damage is 1d6 at 1st level, and increases by 1d6 every two rogue levels thereafter.
Should the rogue score a critical hit with a sneak attack, this extra damage is not multiplied.
Ranged attacks can count as sneak attacks only if the target is within 30 feet.

With a weapon that deals nonlethal damage (like a sap, whip, or an unarmed strike), a rogue can make
a sneak attack that deals nonlethal damage instead of lethal damage. She cannot use a weapon that
deals lethal damage to deal nonlethal damage in a sneak attack, not even with the usual -4 penalty.

The rogue must be able to see the target well enough to pick out a vital spot and must be able to
reach such a spot. A rogue cannot sneak attack while striking a creature with
[concealment](ref/rule/concealment).

#### Trapfinding {#trapfinding}

A rogue adds 1/2 her level to Perception skill checks made to locate traps and to Disable Device
skill checks (minimum +1). A rogue can use Disable Device to disarm magic traps.

#### Evasion (Ex) {#evasion}

At 2nd level and higher, a rogue can avoid even magical and unusual attacks with great agility. If
she makes a successful Reflex saving throw against an attack that normally deals half damage on a
successful save, she instead takes no damage. Evasion can be used only if the rogue is wearing light
armor or no armor. A [helpless](ref/misc/helpless) rogue does not gain the benefit of evasion.

#### Rogue Talents {#rogue-talents}

As a rogue gains experience, she learns a number of talents that aid her and confound her foes.
Starting at 2nd level, a rogue gains one rogue talent. She gains an additional rogue talent for
every 2 levels of rogue attained after 2nd level. A rogue cannot select an individual talent more
than once.

Talents marked with an asterisk add effects to a rogue's sneak attack. Only one of these talents can
be applied to an individual attack and the decision must be made before the attack roll is made.

- [Bleeding Attack (Ex)](ref/talent/bleeding-attack)\*
- [Combat Trick](ref/talent/combat-trick)
- [Fast Stealth (Ex)](ref/talent/fast-stealth)
- [Finesse Rogue](ref/talent/finesse-rogue)
- [Ledge Walker (Ex)](ref/talent/ledge-walker)
- [Major Magic (Sp)](ref/talent/major-magic)
- [Minor Magic (Sp)](ref/talent/minor-magic)
- [Quick Disable (Ex)](ref/talent/quick-disable)
- [Resiliency (Ex)](ref/talent/resiliency)
- [Rogue Crawl (Ex)](ref/talent/rogue-crawl)
- [Slow Reactions (Ex)](ref/talent/slow-reactions)\*
- [Stand Up (Ex)](ref/talent/stand-up)
- [Surprise Attack (Ex)](ref/talent/surprise-attack)
- [Trap Spotter (Ex)](ref/talent/trap-spotter)
- [Weapon Training](ref/talent/weapon-training)

#### Trap Sense (Ex) {#trap-sense}

At 3rd level, a rogue gains an intuitive sense that alerts her to danger from traps, giving her a +1
bonus on Reflex saves made to avoid traps and a +1 dodge bonus to AC against attacks made by traps.
These bonuses rise to +2 when the rogue reaches 6th level, to +3 when she reaches 9th level, to +4
when she reaches 12th level, to +5 at 15th, and to +6 at 18th level.

Trap sense bonuses gained from multiple classes stack.

#### Uncanny Dodge (Ex) {#uncanny-dodge}

Starting at 4th level, a rogue can react to danger before her senses would normally allow her to do
so. She cannot be caught [flat-footed](ref/rule/flat-footed), nor does she lose her Dex bonus to AC
if the attacker is invisible. She still loses her Dexterity bonus to AC if immobilized. A rogue with
this ability can still lose her Dexterity bonus to AC if an opponent successfully uses the
[feint](ref/rule/feint) action (see Chapter 8) against her.

If a rogue already has uncanny dodge from a different class, she automatically gains improved
uncanny dodge (see below) instead.

#### Improved Uncanny Dodge (Ex) {#improved-uncanny-dodge}

A rogue of 8th level or higher can no longer be [flanked](ref/rule/flanking).

This defense denies another rogue the ability to sneak attack the character by flanking her, unless
the attacker has at least four more rogue levels than the target does.

If a character already has uncanny dodge (see above) from another class, the levels from the classes
that grant uncanny dodge stack to determine the minimum rogue level required to flank the character.

#### Advanced Talents {#advanced-talents}

At 10th level, and every two levels thereafter, a rogue can choose one of the following advanced
talents in place of a rogue talent.

- [Crippling Strike (Ex)](ref/talent/crippling-strike)\*
- [Defensive Roll (Ex)](ref/talent/defensive-roll)
- [Dispelling Attack (Su)](ref/talent/dispelling-attack)\*
- [Improved Evasion (Ex)](ref/talent/improved-evasion)
- [Opportunist (Ex)](ref/talent/opportunist)
- [Skill Mastery](ref/talent/skill-mastery)
- [Slippery Mind (Ex)](ref/talent/slippery-mind)
- [Feat](ref/talent/feat)

#### Master Strike (Ex) {#master-strike}

Upon reaching 20th level, a rogue becomes incredibly deadly when dealing sneak attack damage. Each
time the rogue deals sneak attack damage, she can choose one of the following three effects: the
target can be put to sleep for 1d4 hours, [paralyzed](ref/rule/paralyzed) for 2d6 rounds, or slain.
Regardless of the effect chosen, the target receives a Fortitude save to negate the additional
effect. The DC of this save is equal to 10 + 1/2 the rogue's level + the rogue's Intelligence
modifier. Once a creature has been the target of a master strike, regardless of whether or not the
save is made, that creature is immune to that rogue's master strike for 24 hours. Creatures that are
immune to sneak attack damage are also immune to this ability.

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

**Masterful Talent (Ex)**

At 20th level, the rogue has been a thief, an actor, a merchant, a scout, a confessor, a friend, an
assassin, and a dozen more things besides. The rogue gains a +4 bonus on all of her skills.

**Also available:** The Right Spot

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

**Acrobat**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** Whether they are daring thieves, infiltrating assassins, or intrepid spies, proper
training in acrobatics is a valuable boon for rogues.

**Bandit**

**Class:** rogue

**Modifies or Replaces:** Uncanny Dodge; Improved Uncanny Dodge

**Description:** Bandits tend to have a variety of skills; sometimes these skills are similar to a
ranger's, but a bandit's tactics always deal with surprise followed by intimidation, with the clear
threat of naked force if intimidation does not do the trick.

**Bekyar Kidnapper**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** A Bekyar kidnapper is not only adept at hiding herself in thick jungles and quickly
subduing her prey, but also at spreading rumors of hidden ruins, buried treasure, and other such
valuables that might lure an unwary foreigner into her traps.

**Bellflower Irrigator**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 4th-level Rogue Talent; Uncanny Dodge; Improved Uncanny Dodge

**Description:** Rather than focusing on saving slaves, Bellflower irrigators seek to defeat slavery
by aiming to eliminate the source.

**Burglar**

**Class:** rogue

**Modifies or Replaces:** Uncanny Dodge; Improved Uncanny Dodge

**Description:** Adept at infiltration, trap removal, and lock picking, burglars prey on the homes
of the wealthy and forgotten tombs alike.

**Carnivalist**

**Class:** rogue

**Modifies or Replaces:** Class Skills; 2nd, 4th, 6th-level Rogue Talents; Sneak Attack; Trap Sense

**Description:** Carnivalists train their miniature minions to perform acts of larceny and often
hide their true talents behind theatrical sideshows.

**Cat Burglar**

**Class:** rogue

**Modifies or Replaces:** Uncanny Dodge; Improved Uncanny Dodge

**Description:** (Catfolk Only) Cat burglars are masters of breaking and entering, using their
feline grace to make it seem as though no crime was ever committed in the first place.

**Chameleon**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** An absolute master of disguise, a chameleon effortlessly blends into any
environment.

**Charlatan**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** A charlatan is a master of lies and deception.

**Consigliere**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Trapfinding; Evasion; Uncanny Dodge; Improved Uncanny Dodge;
Trap Sense; 10th-level Rogue Talent

**Description:** Consiglieres act as trusted mediators and administrators for crime families and
various criminal organizations, and many serve as the right hand to the leaders of such groups.

**Construct Saboteur**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Trapfinding; 2nd-level Rogue Talent; Trap Sense

**Description:** The construct saboteur harnesses arcane energy to combat the golems and eldritch
guardians that prowl the depths of ancient ruins and forgotten tombs.

**Counterfeit Mage**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 4th-level Rogue Talent

**Description:** Charlatans and stage magicians use sleight of hand to fake magic. A counterfeit
mage goes a step further, parroting the motions and activation phrases used by arcane casters to
activate wands or other magical accoutrements.

**Cutpurse**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** Cutpurses are often trained by guilds to collect the guild's tax from local
businesses on a daily basis, whether through intimidation or pickpocketing. Some find themselves
taking up the mantle of adventurer, and their talents are generally appreciated in this role, but
the cutpurse is still the first person her companions look to when an item goes missing.

**Dark Lurker**

**Class:** rogue

**Modifies or Replaces:** Evasion; 2nd, 8th, 14th, and 20th-level Rogue Talents

**Description:** Dark lurkers use darkness as an ally.

**Deadly Courtesan**

**Class:** rogue

**Modifies or Replaces:** Class Skills; 2nd-level Rogue Talent; Trap Sense; Improved Uncanny Dodge

**Description:** (Vishkanya Only) Skilled at manipulation and diversion, the deadly courtesan builds
up those around her and periodically takes them down.

**Desert Raider**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Trapfinding; 2nd-level Rogue Talents; Trap Sense

**Description:** Desert raider learn the secrets of the deserts and become inured to their dangers.

**Discretion Specialist**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense/Danger Sense; 4th, 12th-level Rogue Talents;
Uncanny Dodge; Improved Uncanny Dodge

**Description:** Discretion specialists deal with bodies, inconvenient witnesses, and other loose
ends.

**Dreamthief**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Sneak Attack; Master Strike; Trap Sense; Uncanny Dodge;
Improved Uncanny Dodge; 12th-level Rogue Talent

**Description:** Each dreamthief bears a focused fragment of emotion, known as a dreamshard, within
her soul. This metaphysical crystal grants a dreamthief supernatural powers, which she supplements
with skill and grace.

**Driver**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** A driver makes her living driving vehicles in the service of those who can pay for
her considerable talents.

**Earthshadow**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Evasion; 4th, 8th, 12th, 16th-level Rogue Talents

**Description:** In the centuries since the Quest for the Sky, the mystic lore the dwarves call
earthcraft has been passed down through the generations, and its practitioners are called
earthshadows.

**Eldritch Raider**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Skill Ranks; 2nd-level Rogue Talent; Trap Sense

**Description:** (Gillman Only) An eldritch raider is a rogue who seeks to unravel the mysteries of
the destruction of the gillmen's homeland.

**Eldritch Scoundrel**

**Class:** rogue

**Modifies or Replaces:** Skill Ranks; Armor Proficiency; Skills; Trap Sense; Sneak Attack; Rogue
Talents; Uncanny Dodge; Improved Uncanny Dodge; Advanced Talents

**Description:** Students of arcane magic, legerdemain, and stealth, eldritch scoundrels are a rare
breed of adventurer most commonly found seeking lost and valuable arcane writings in the ruins of
fallen empires, such as Thassilon or the Jistka Imperium.

**Escapologist**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Uncanny Dodge; Improved Uncanny Dodge

**Description:** The escapologist excels at escaping any confinement, whether physical, magical, or
mental. Few restraints can hold an escapologist for long.

**False Medium**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd-level Rogue Talent; Trap Sense

**Description:** The false medium is a master of pretending to have occult powers in order to
manipulate the emotions and atmosphere of the people and places around him, often reaping a healthy
reward from the bereaved, who find solace in his comforting lies.

**Fey Prankster**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd, 6th, 8th, and 12th-level Rogue Talents; Uncanny Dodge;
Improved Uncanny Dodge

**Description:** (Gathlain) Fey pranksters specialize in tricking others to teach a lesson or for
their own entertainment.

**Filcher**

**Class:** rogue

**Modifies or Replaces:** Evasion; Trap Sense 1-6; Uncanny Dodge; Improved Uncanny Dodge

**Description:** (Halfling Only) Whether cutting purses in the midst of combat or replacing prized
items with fakes under the noses of their owners, the filcher is the master of the quick and quiet
steal.

**Galtan Agitator**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense; 4th, 8th, 12th-level Rogue Talent

**Description:** Galtan agitators fight mightily to cast down the enemies of their ideals within the
shambles of the tumultuous nation of Galt.

**Guerrilla**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Evasion; Trap Sense; Uncanny Dodge; Improved Uncanny Dodge

**Description:** Guerrillas fight against oppressive leadership and governments including Chelish
colonization in Sargava and the power structures in Cheliax proper, Nidal, and Razmiran

**Guild Agent**

**Class:** rogue

**Modifies or Replaces:** Evasion; Uncanny Dodge; Improved Evasion; Master Strike

**Description:** Guild agents are members of a thieves' guild or other shadowy organization. What
they lose in independence, they more than make up for in benefits gained due to their association's
infrastructure.

**Gun Smuggler**

**Class:** rogue

**Modifies or Replaces:** Weapon Proficiencies; Trapfinding; Sneak Attack; Trap Finding; 6th-level
Rogue Talent; Trap Sense; Uncanny Dodge; Improved Uncanny Dodge

**Description:** Gun smugglers are adept at procuring firearms and concealing their secret weapons

**Heister**

**Class:** rogue

**Modifies or Replaces:** 2nd, 4th, 8th-level Rogue Talent; Uncanny Dodge; Improved Uncanny Dodge

**Description:** Notorious for their stealth, imagination, and elaborately planned thefts and
capers, heisters specialize in breaking into secure locations, stealing items of value, and escaping
undetected.

**Investigator**

**Class:** rogue

**Modifies or Replaces:** Trapfinding

**Description:** Not all rogues work against the law. Investigators use their skills to serve the
law, often in the employ of nobles or in the pursuit of noble causes.

**Kintargo Rebel**

**Class:** rogue

**Modifies or Replaces:** Trap Sense; Uncanny Dodge

**Description:** Whenever the Chelish navy sails into the port, these rebels are quick to appear
agreeably subservient in order to conceal their non-compliance and avoid retribution.

**Kitsune Trickster**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** (Kitsune Only) The kitsune trickster combines her sharpened wit with minor arcane
powers of charm and persuasion.

**Knife Master**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Sneak Attack; Trap Sense

**Description:** The knife master is a trained killer who specializes in close-up combat and the
wave and weave of knife fighting.

**Makeshift Scrapper**

**Class:** rogue

**Modifies or Replaces:** Weapon Proficiencies; Trapfinding; Trap Sense; 12th-level Rogue Talent

**Description:** Some combatants specialize in the study of certain weapons, but those without
formal training often learn to survive a fight by making brilliant use of whatever is lying around.

**Master of Disguise**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd, 10th-level Rogue Talent

**Description:** A master of disguise believes that never letting her adversaries know her true
identity protects her from bad luck or missteps on a job.

**Nameless Shadow**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd, 4th, 6th, 8th, 10th, 14th, 18th-level Rogue Talents

**Description:** Where bandits and tyrants prey on merchants and caravans, the nameless shadow preys
on bandits and tyrants.

**Needler**

**Class:** rogue

**Modifies or Replaces:** Evasion; Uncanny Dodge; 6th-level Rogue Talent; Improved Uncanny Dodge

**Description:** Needlers use subtlety and misdirection to deliver deadly poisons to unsuspecting
victims in creative and unorthodox ways.

**Numerian Scavenger**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Uncanny Dodge; Improved Uncanny Dodge

**Description:** A Numerian scavenger lives for the discovery of new technological wonders scraped
from the depths of the strange ruins, metal caverns, and outlandish junkyards of Numeria.

**Okeno Liberator**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense; Uncanny Dodge

**Description:** The sight of yellow sails on the Inner Sea signals the approach of a ship from
Okeno, home port of the most ruthless and feared of all slaving operations. Most who see these sails
flee in terror, but some freedom fighters actually endeavor to be captured, knowing that being taken
to Stonespine Island in manacles is the easiest way to infiltrate the city, liberate other slaves,
and lead them to freedom.

**Phantom Thief**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Sneak Attack; Trapfinding; Rogue Talents; Trap Sense; Master
Strike

**Description:** Phantom thieves come from the ranks of the elite, having grown bored with their
finery, and seek thrills from acts of daring, skill, and crime.

**Pirate**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd-level Rogue Talent; Trap Sense

**Description:** A pirate breaks from the confines of country and king to commit her crimes upon the
high seas.

**Planar Sneak**

**Class:** rogue

**Modifies or Replaces:** Trap Sense; Uncanny Dodge; Improved Uncanny Dodge

**Description:** A planar sneak finds creative ways to defy conventional limitations when trying to
overcome extraplanar obstacles.

**Poisoner**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** The poisoner knows poison is just a tool toward an end, and is no different than
any other weapon.

**Rake**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** The rake is a rogue who is open about her skills and talents, often to the point of
being boastful.

**Relic Raider**

**Class:** rogue

**Modifies or Replaces:** Uncanny Dodge; Improved Uncanny Dodge

**Description:** Relic raiders are rogues who specialize in recovering treasures from ruins and
tombs, some in a quest for knowledge, others out of a desire for riches.

**River Rat**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Trapfinding; Trap Sense

**Description:** River rats are skilled at hiding amid reeds and roots, striking the unwary from the
shallows as others would from the shadows.

**Roof Runner**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** A specialized urban acrobat, the roof runner makes her home high atop the spires
and gables of great cities.

**Rotdrinker**

**Class:** rogue

**Modifies or Replaces:** Evasion; Uncanny Dodge; Improved Uncanny Dodge

**Description:** Poisons are common tools in a rogue's trade, and some poison-using rogues are so
frequently exposed to these toxins that they have developed resistances to particular poisons.

**Sanctified Rogue**

**Class:** rogue

**Modifies or Replaces:** Uncanny Dodge; Improved Uncanny Dodge

**Description:** The sanctified rogue serves a higher purpose, acting as a representative of a
church or cult, or following the tenets of a specific faith or deity.

**Sapper**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd and 4th-level Rogue Talents

**Description:** The sapper is a trained siege engineer and can deal with traps and other obstacles
given plenty of time.

**Scout**

**Class:** rogue

**Modifies or Replaces:** Uncanny Dodge; Improved Uncanny Dodge

**Description:** Scouts frequently roam the wilderness, often banding together as bandits, but
sometimes serving as guides, as trailblazers, or as companions to a ranger or barbarian warrior.

**Scroll Scoundrel**

**Class:** rogue

**Modifies or Replaces:** 2nd-level Rogue Talent, Trap Sense, Uncanny Dodge, Improved Uncanny Dodge,
10th-level Rogue Talent

**Description:** Using knowledge from extensive research, the scroll scoundrel exploits
overconfidence and predictability to better stay alive.

**Sczarni Swindler**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Evasion; Trap Sense; Uncanny Dodge; Improved Uncanny Dodge

**Description:** If life is a game, the Sczarni play to win. When skill and luck aren't enough,
cheating is often the best option.

**Seeker of the Lost**

**Class:** rogue

**Modifies or Replaces:** 2nd-level Rogue Talent; Uncanny Dodge; Improved Uncanny Dodge

**Description:** Aquatic elven adventurers descending into the ruins of sunken Azlant developed
techniques to ease their explorations, and they now share these techniques among a loose group of
acquaintances calling themselves the seekers of the lost.

**Shadow Scion**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd, 8th, 14th-level Rogue Talent; Master Strike

**Description:** Shadow scions have learned the secrets of light and dark and draw power from the
shadows themselves.

**Shadow Walker**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd-level Rogue Talent; Trap Sense; Uncanny Dodge; Improved
Uncanny Dodge

**Description:** Shadow walkers are comfortable in light, darkness, and the shadows in between.

**Sharper**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd, 4th, 6th, 8th, 10th, 16th-level Rogue Talent; Trap Sense

**Description:** Sharpers use trickery and deception to part an owner from his valuables.

**Skulking Slayer**

**Class:** rogue

**Modifies or Replaces:** Skill Ranks; Weapon/Armor Proficiency; Class Skills; Trapfinding; Rogue
Talent; Advanced Rogue Talent; Trap Sense 1-4

**Description:** (Half-Orc Only) Pushed into a life of crime by the society around them, half-orcs
gravitate toward criminal activities that suit them best.

**Sly Saboteur**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Trap Sense; Uncanny Dodge; Improved Uncanny Dodge

**Description:** Sly saboteurs are irregular soldiers who specialize in sabotage and surprise
attacks.

**Smuggler**

**Class:** rogue

**Modifies or Replaces:** Trap Sense; Trapfinding; Evasion

**Description:** Smugglers specialize in moving contraband from one area to another while avoiding
detection by authorities.

**Snare Setter**

**Class:** rogue

**Modifies or Replaces:** Sneak Attack; Trapfinding; Master Strike

**Description:** (Kobold Only) Deep in darkness, the snare setter constructs his deadly traps and
brutal mechanisms to confound and destroy any who try to invade his domain.

**Sniper**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** Some say that the sniper is the worst kind of assassin: a killer who waits silently
in the shadows and then strikes from a distance without remorse.

**Snoop**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Evasion; Uncanny Dodge; Improved Uncanny Dodge; 8th-level
Rogue Talent

**Description:** Snoops act as information peddlers, specializing in gathering secrets through
investigation, subterfuge, and coercion, and selling or trading those secrets for personal gain.

**Spy**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** The best spies are like chameleons, but not only can they change their appearances
to fit the situation, they can also change their personalities, allegiances, and even loves if
that's what it takes to achieve their clandestine goals.

**Survivalist**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** The survivalist focuses her talents on surviving harsh and unforgiving conditions
that would kill a lesser rogue.

**Swamp Poisoner**

**Class:** rogue

**Modifies or Replaces:** Racial Traits; Trapfinding; 2nd-level Rogue Talent; Trap Sense

**Description:** (Grippli) Swamp poisoners use their own toxins to defend their homes and level the
playing field

**Swashbuckler**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense; Weapon Proficiency

**Description:** A paragon of mobile swordplay, the swashbuckler is a rogue who focuses almost
exclusively on honing her skill at arms and perfecting daring acrobatic moves and elaborate
flourishes that border on performance.

**Swordmaster**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Trap Sense

**Description:** (Tengu Only) A swordmaster meditates to strengthen her spiritual connection to her
blade. She strives to perfect her skills by mastering six deadly trances.

**Sylvan Trickster**

**Class:** rogue

**Modifies or Replaces:** Class Skills; Trapfinding; Rogue Talents; Uncanny Dodge; Improved Uncanny
Dodge

**Description:** Sylvan tricksters are rogues who model themselves after the mischievous fey of
legend.

**Thug**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Trap Sense

**Description:** Some criminals steal with finesse, their victims only discovering the crime when
the rogue is long gone and the coin already spent. A thug, on the other hand, cares nothing for
finesse.

**Tidal Trickster**

**Class:** rogue

**Modifies or Replaces:** Sneak Attack; Trapfinding; Trap Sense; Uncanny Dodge; Improved Uncanny
Dodge; 4th, 8th-level Rogue Talent

**Description:** Tidal tricksters roam the seas, using their skillful mastery of the currents to
move across aquatic battlefields and throw their enemies off-balance.

**Toxic Talon**

**Class:** rogue

**Modifies or Replaces:** Weapon Proficiencies; Trapfinding; Trap Sense; Uncanny Dodge; Improved
Uncanny Dodge

**Description:** A toxic talon spends resources and time combining easy-to-obtain materials into
dangerous toxins to aid in the defense of Andoran.

**Trapsmith**

**Class:** rogue

**Modifies or Replaces:** Uncanny Dodge; Improved Uncanny Dodge

**Description:** Some rogues are not content with just disabling traps - they love to build them,
finding a captivating beauty in the turning of gears and the slither of ropes over pulleys.

**Underground Chemist**

**Class:** rogue

**Modifies or Replaces:** Evasion; 4th-level Rogue Talent; Advanced Talents

**Description:** Underground chemists are part of the rotting, fetid underbelly of the alchemical
world.

**Vexing Dodger**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; 2nd-level Rogue Talent; Trap Sense; Uncanny Dodge; Improved
Uncanny Dodge

**Description:** Vexing dodgers take advantage of their smaller size to outmaneuver larger foes such
as giants.

**Waylayer**

**Class:** rogue

**Modifies or Replaces:** Trapfinding; Uncanny Dodge; Improved Uncanny Dodge; 12th and 20th-level
Rogue Talents

**Description:** A clever rogue knows the easiest battle to win is the one that's over before your
foe knows it has begun.

### Archetypes by Feature

|Archetype|Armor Proficiency|Class Skills|Evasion|Improved Evasion|Master Strike|Rogue Talents|2nd-level Rogue Talent|4th-level Rogue Talent|6th-level Rogue Talent|8th-level Rogue Talent|10th-level Rogue Talent|12th-level Rogue Talent|14th-level Rogue Talent|16th-level Rogue Talent|18th-level Rogue Talent|20th-level Rogue Talent|Advanced Talents|Skill Ranks|Sneak Attack|Trap Sense|Trap Sense 1|Trap Sense 2|Trap Sense 3|Trap Sense 4|Trapfinding|Uncanny Dodge|Improved Uncanny Dodge|Weapon Proficiency|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|[Acrobat](ref/arc-rogue/acrobat)||||||||||||||||||||X|||||X||||
|[Bandit](ref/arc-rogue/bandit)||||||||||||||||||||||||||X|X||
|[Bekyar Kidnapper](ref/arc-rogue/bekyar-kidnapper)||||||||||||||||||||X|||||X||||
|[Bellflower Irrigator](ref/arc-rogue/bellflower-irrigator)||||||||X|||||||||||||||||X|X|X||
|[Burglar](ref/arc-rogue/burglar)||||||||||||||||||||||||||X|X||
|[Carnivalist](ref/arc-rogue/carnivalist)||X|||||X|X|X||||||||||X|X|||||||||
|[Cat Burglar](ref/arc-rogue/cat-burglar)||||||||||||||||||||||||||X|X||
|[Chameleon](ref/arc-rogue/chameleon)||||||||||||||||||||X|||||X||||
|[Charlatan](ref/arc-rogue/charlatan)||||||||||||||||||||X|||||X||||
|[Consigliere](ref/arc-rogue/consigliere)||X|X||||||||X|||||||||X|||||X|X|X||
|[Construct Saboteur](ref/arc-rogue/construct-saboteur)||X|||||X|||||||||||||X|||||X||||
|[Counterfeit Mage](ref/arc-rogue/counterfeit-mage)||||||||X|||||||||||||||||X||||
|[Cutpurse](ref/arc-rogue/cutpurse)||||||||||||||||||||X|||||X||||
|[Dark Lurker](ref/arc-rogue/dark-lurker)|||X||||X|||X|||X|||X|||||||||||||
|[Deadly Courtesan](ref/arc-rogue/deadly-courtesan)||X|||||X|||||||||||||X|||||||X||
|[Desert Raider](ref/arc-rogue/desert-raider)||X|||||X|||||||||||||X|||||X||||
|[Discretion Specialist](ref/arc-rogue/discretion-specialist)||||||||X||||X||||||||X|||||X|X|X||
|[Dreamthief](ref/arc-rogue/dreamthief)||X|||X|||||||X|||||||X|X||||||X|X||
|[Driver](ref/arc-rogue/driver)||||||||||||||||||||X|||||X||||
|[Earthshadow](ref/arc-rogue/earthshadow)|||X|||||X||X||X||X|||||||||||X||||
|[Eldritch Raider](ref/arc-rogue/eldritch-raider)||X|||||X|||||||||||X||X|||||||||
|[Eldritch Scoundrel](ref/arc-rogue/eldritch-scoundrel)|X|X||||X|||||||||||X|X|X|X||||||X|X||
|[Escapologist](ref/arc-rogue/escapologist)|||||||||||||||||||||||||X|X|X||
|[False Medium](ref/arc-rogue/false-medium)|||||||X|||||||||||||X|||||X||||
|[Fey Prankster](ref/arc-rogue/fey-prankster)|||||||X||X|X||X|||||||||||||X|X|X||
|[Filcher](ref/arc-rogue/filcher)|||X|||||||||||||||||X||||||X|X||
|[Galtan Agitator](ref/arc-rogue/galtan-agitator)||||||||X||X||X||||||||X|||||X||||
|[Guerrilla](ref/arc-rogue/guerrilla)|||X|||||||||||||||||X|||||X|X|X||
|[Guild Agent](ref/arc-rogue/guild-agent)|||X|X|X|||||||||||||||||||||X|||
|[Gun Smuggler](ref/arc-rogue/gun-smuggler)|||||||||X||||||||||X|X|||||X|X|X|X|
|[Heister](ref/arc-rogue/heister)|||||||X|X||X||||||||||||||||X|X||
|[Investigator](ref/arc-rogue/investigator)|||||||||||||||||||||||||X||||
|[Kintargo Rebel](ref/arc-rogue/kintargo-rebel)||||||||||||||||||||X||||||X|||
|[Kitsune Trickster](ref/arc-rogue/kitsune-trickster)||||||||||||||||||||X|||||X||||
|[Knife Master](ref/arc-rogue/knife-master)|||||||||||||||||||X|X|||||X||||
|[Makeshift Scrapper](ref/arc-rogue/makeshift-scrapper)||||||||||||X||||||||X|||||X|||X|
|[Master of Disguise](ref/arc-rogue/master-of-disguise)|||||||X||||X||||||||||||||X||||
|[Nameless Shadow](ref/arc-rogue/nameless-shadow)|||||||X|X|X|X|X||X||X||||||||||X||||
|[Needler](ref/arc-rogue/needler)|||X||||||X|||||||||||||||||X|X||
|[Numerian Scavenger](ref/arc-rogue/numerian-scavenger)|||||||||||||||||||||||||X|X|X||
|[Okeno Liberator](ref/arc-rogue/okeno-liberator)||||||||||||||||||||X|||||X|X|||
|[Phantom Thief](ref/arc-rogue/phantom-thief)||X|||X|X|||||||||||||X|X|||||X||||
|[Pirate](ref/arc-rogue/pirate)|||||||X|||||||||||||X|||||X||||
|[Planar Sneak](ref/arc-rogue/planar-sneak)||||||||||||||||||||X||||||X|X||
|[Poisoner](ref/arc-rogue/poisoner)||||||||||||||||||||X|||||X||||
|[Rake](ref/arc-rogue/rake)||||||||||||||||||||X|||||X||||
|[Relic Raider](ref/arc-rogue/relic-raider)||||||||||||||||||||||||||X|X||
|[River Rat](ref/arc-rogue/river-rat)||X||||||||||||||||||X|||||X||||
|[Roof Runner](ref/arc-rogue/roof-runner)||||||||||||||||||||X|||||X||||
|[Rotdrinker](ref/arc-rogue/rotdrinker)|||X|||||||||||||||||||||||X|X||
|[Sanctified Rogue](ref/arc-rogue/sanctified-rogue)||||||||||||||||||||||||||X|X||
|[Sapper](ref/arc-rogue/sapper)|||||||X|X|||||||||||||||||X||||
|[Scout](ref/arc-rogue/scout)||||||||||||||||||||||||||X|X||
|[Scroll Scoundrel](ref/arc-rogue/scroll-scoundrel)|||||||X||||X|||||||||X||||||X|X||
|[Sczarni Swindler](ref/arc-rogue/sczarni-swindler)|||X|||||||||||||||||X|||||X|X|X||
|[Seeker of the Lost](ref/arc-rogue/seeker-of-the-lost)|||||||X|||||||||||||||||||X|X||
|[Shadow Scion](ref/arc-rogue/shadow-scion)|||||X||X|||X|||X||||||||||||X||||
|[Shadow Walker](ref/arc-rogue/shadow-walker)|||||||X|||||||||||||X|||||X|X|X||
|[Sharper](ref/arc-rogue/sharper)|||||||X|X|X|X|X|||X||||||X|||||X||||
|[Skulking Slayer](ref/arc-rogue/skulking-slayer)|X|X||||X|||||||||||X|X|||X|X|X|X|X|||X|
|[Sly Saboteur](ref/arc-rogue/sly-saboteur)||X||||||||||||||||||X||||||X|X||
|[Smuggler](ref/arc-rogue/smuggler)|||X|||||||||||||||||X|||||X||||
|[Snare Setter](ref/arc-rogue/snare-setter)|||||X||||||||||||||X||||||X||||
|[Sniper](ref/arc-rogue/sniper)||||||||||||||||||||X|||||X||||
|[Snoop](ref/arc-rogue/snoop)|||X|||||||X|||||||||||||||X|X|X||
|[Spy](ref/arc-rogue/spy)||||||||||||||||||||X|||||X||||
|[Survivalist](ref/arc-rogue/survivalist)||||||||||||||||||||X|||||X||||
|[Swamp Poisoner](ref/arc-rogue/swamp-poisoner)|||||||X|||||||||||||X|||||X||||
|[Swashbuckler](ref/arc-rogue/swashbuckler)||||||||||||||||||||X|||||X|||X|
|[Swordmaster](ref/arc-rogue/swordmaster)||X||||||||||||||||||X|||||||||
|[Sylvan Trickster](ref/arc-rogue/sylvan-trickster)||X||||X|||||||||||||||||||X|X|X||
|[Thug](ref/arc-rogue/thug)||||||||||||||||||||X|||||X||||
|[Tidal Trickster](ref/arc-rogue/tidal-trickster)||||||||X||X|||||||||X|X|||||X|X|X||
|[Toxic Talon](ref/arc-rogue/toxic-talon)||||||||||||||||||||X|||||X|X|X|X|
|[Trapsmith](ref/arc-rogue/trapsmith)||||||||||||||||||||||||||X|X||
|[Underground Chemist](ref/arc-rogue/underground-chemist)|||X|||||X|||||||||X||||||||||||
|[Vexing Dodger](ref/arc-rogue/vexing-dodger)|||||||X|||||||||||||X|||||X|X|X||
|[Waylayer](ref/arc-rogue/waylayer)||||||||||||X||||X|||||||||X|X|X||

### Favored Class Bonuses

_The favored class options for rogue are listed on the
[separate class options page](ref/carried/advanced-race-guide/rules/core-races/alternate-racial-rules#favored-class-options)._
