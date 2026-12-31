+++
id = "ref/class/cleric"
kind = "class"
title = "Cleric"
aon = "ClassDisplay.aspx?ItemName=Cleric"
source_ids = ["core-rulebook", "chronicle-of-legends", "advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "cleric", path = "json/classes5.json" },
]
[[sources]]
publication = "core-rulebook"
page = "38"
[[sources]]
publication = "chronicle-of-legends"
page = "28"
[[sources]]
publication = "advanced-players-guide"
page = "72"

[fields]
kind = "class"
class_type = "core"
hit_die = "d8"
skill_ranks = "2 + Int modifier"
features = [
  { anchor = "bonus-languages" },
  { anchor = "aura", level = 1 },
  { anchor = "spells" },
  { anchor = "orisons", level = 1 },
  { anchor = "chaotic-evil-good-and-lawful-spells" },
  { anchor = "channel-energy", level = 1 },
  { anchor = "domains", level = 1 },
  { anchor = "spontaneous-casting", level = 1 },
]
+++

In faith and the miracles of the divine, many find a greater purpose. Called to serve powers beyond
most mortal understanding, all priests preach wonders and provide for the spiritual needs of their
people. Clerics are more than mere priests, though; these emissaries of the divine work the will of
their deities through strength of arms and the magic of their gods. Devoted to the tenets of the
religions and philosophies that inspire them, these ecclesiastics quest to spread the knowledge and
influence of their faith. Yet while they might share similar abilities, clerics prove as different
from one another as the divinities they serve, with some offering healing and redemption, others
judging law and truth, and still others spreading conflict and corruption. The ways of the cleric
are varied, yet all who tread these paths walk with the mightiest of allies and bear the arms of the
gods themselves.

**Role:** More than capable of upholding the honor of their deities in battle, clerics often prove
stalwart and capable combatants. Their true strength lies in their capability to draw upon the power
of their deities, whether to increase their own and their allies' prowess in battle, to vex their
foes with divine magic, or to lend healing to companions in need.

As their powers are influenced by their faith, all clerics must focus their worship upon a divine
source. While the vast majority of clerics revere a specific deity, a small number dedicate
themselves to a divine concept worthy of devotion - such as battle, death, justice, or knowledge -
free of a deific abstraction. (Work with your GM if you prefer this path to selecting a specific
deity.)

**Alignment:** A cleric's alignment must be within one step of her deity's, along either the
law/chaos axis or the good/evil axis.

**Hit Die:** d8

**Starting Wealth:** 4d6 × 10 gp (average 140 gp)

**Skill Points per Level:** 2 + Int modifier

**Class Skills (Int):** Appraise, Craft (any), Knowledge (arcana), Knowledge (history), Knowledge
(nobility), Knowledge (planes), Knowledge (religion), Linguistics, Spellcraft

**Class Skills (Wis):** Heal, Profession (any), Sense Motive

**Class Skills (Cha):** Diplomacy

### Class Features and Spells Per Day

|Level|Base Attack Bonus|Fort Save|Ref Save|Will Save|Special|0|1st|2nd|3rd|4th|5th|6th|7th|8th|9th|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|1st|+0|+2|+0|+2|Aura, channel energy 1d6, domains, orisons|3|1+1|-|-|-|-|-|-|-|-|
|2nd|+1|+3|+0|+3|-|4|2+1|-|-|-|-|-|-|-|-|
|3rd|+2|+3|+1|+3|Channel energy 2d6|4|2+1|1+1|-|-|-|-|-|-|-|
|4th|+3|+4|+1|+4|-|4|3+1|2+1|-|-|-|-|-|-|-|
|5th|+3|+4|+1|+4|Channel energy 3d6|4|3+1|2+1|1+1|-|-|-|-|-|-|
|6th|+4|+5|+2|+5|-|4|3+1|3+1|2+1|-|-|-|-|-|-|
|7th|+5|+5|+2|+5|Channel energy 4d6|4|4+1|3+1|2+1|1+1|-|-|-|-|-|
|8th|+6/+1|+6|+2|+6|-|4|4+1|3+1|3+1|2+1|-|-|-|-|-|
|9th|+6/+1|+6|+3|+6|Channel energy 5d6|4|4+1|4+1|3+1|2+1|1+1|-|-|-|-|
|10th|+7/+2|+7|+3|+7|-|4|4+1|4+1|3+1|3+1|2+1|-|-|-|-|
|11th|+8/+3|+7|+3|+7|Channel energy 6d6|4|4+1|4+1|4+1|3+1|2+1|1+1|-|-|-|
|12th|+9/+4|+8|+4|+8|-|4|4+1|4+1|4+1|3+1|3+1|2+1|-|-|-|
|13th|+9/+4|+8|+4|+8|Channel energy 7d6|4|4+1|4+1|4+1|4+1|3+1|2+1|1+1|-|-|
|14th|+10/+5|+9|+4|+9|-|4|4+1|4+1|4+1|4+1|3+1|3+1|2+1|-|-|
|15th|+11/+6/+1|+9|+5|+9|Channel energy 8d6|4|4+1|4+1|4+1|4+1|4+1|3+1|2+1|1+1|-|
|16th|+12/+7/+2|+10|+5|+10|-|4|4+1|4+1|4+1|4+1|4+1|3+1|3+1|2+1|-|
|17th|+12/+7/+2|+10|+5|+10|Channel energy 9d6|4|4+1|4+1|4+1|4+1|4+1|4+1|3+1|2+1|1+1|
|18th|+13/+8/+3|+11|+6|+11|-|4|4+1|4+1|4+1|4+1|4+1|4+1|3+1|3+1|2+1|
|19th|+14/+9/+4|+11|+6|+11|Channel energy 10d6|4|4+1|4+1|4+1|4+1|4+1|4+1|4+1|3+1|3+1|
|20th|+15/+10/+5|+12|+6|+12|-|4|4+1|4+1|4+1|4+1|4+1|4+1|4+1|4+1|4+1|

**Note:** "+1" represents the domain spell slot.

### Class Features {#class-features}

The following are class features of the cleric.

#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}

Clerics are proficient with all simple weapons, light armor, medium armor, and shields (except tower
shields). Clerics are also proficient with the favored weapon of their deity.

#### Bonus Languages {#bonus-languages}

A cleric's bonus language options include Celestial, Abyssal, and Infernal (the languages of good,
chaotic evil, and lawful evil outsiders, respectively). These choices are in addition to the bonus
languages available to the character because of her race.

#### Aura (Ex) {#aura}

A cleric of a chaotic, evil, good, or lawful deity has a particularly powerful aura corresponding to
the deity's alignment (see the _[detect evil](ref/spell/detect-evil)_ spell for details).

#### Spells {#spells}

A cleric casts divine spells which are drawn from the cleric spell list presented in Chapter 10. Her
alignment, however, may restrict her from casting certain spells opposed to her moral or ethical
beliefs; see chaotic, evil, good, and lawful spells on page 41. A cleric must choose and prepare her
spells in advance.

To prepare or cast a spell, a cleric must have a Wisdom score equal to at least 10 + the spell
level. The Difficulty Class for a saving throw against a cleric's spell is 10 + the spell level +
the cleric's Wisdom modifier.

Like other spellcasters, a cleric can cast only a certain number of spells of each spell level per
day. Her base daily spell allotment is given on Table 3–5. In addition, she receives
[bonus spells per day](ref/rule/determine-bonuses) if she has a high Wisdom score (see Table 1–3).

Clerics meditate or pray for their spells. Each cleric must choose a time when she must spend 1 hour
each day in quiet contemplation or supplication to regain her daily allotment of spells. A cleric
may prepare and cast any spell on the cleric spell list, provided that she can cast spells of that
level, but she must choose which spells to prepare during her daily meditation.

#### Orisons {#orisons}

Clerics can prepare a number of orisons, or 0-level spells, each day, as noted on Table 3–5 under
"Spells per Day." These spells are cast like any other spell, but they are not expended when cast
and may be used again.

#### Chaotic, Evil, Good, and Lawful Spells {#chaotic-evil-good-and-lawful-spells}

A cleric can't cast spells of an alignment opposed to her own or her deity's (if she has one).
Spells associated with particular alignments are indicated by the chaotic, evil, good, and lawful
descriptors in their spell descriptions.

#### Channel Energy (Su) {#channel-energy}

Regardless of alignment, any cleric can release a wave of energy by channeling the power of her
faith through her holy (or unholy) symbol. This energy can be used to cause or heal damage,
depending on the type of energy channeled and the creatures targeted.

A good cleric (or one who worships a good deity) channels positive energy and can choose to deal
damage to undead creatures or to heal living creatures. An evil cleric (or one who worships an evil
deity) channels negative energy and can choose to deal damage to living creatures or to heal undead
creatures. A neutral cleric who worships a neutral deity (or one who is not devoted to a particular
deity) must choose whether she channels positive or negative energy. Once this choice is made, it
cannot be reversed. This decision also determines whether the cleric casts spontaneous cure or
inflict spells (see spontaneous casting).

Channeling energy causes a [burst](ref/misc/burst) that affects all creatures of one type (either
undead or living) in a 30-foot radius centered on the cleric. The amount of damage dealt or healed
is equal to 1d6 points of damage plus 1d6 points of damage for every two cleric levels beyond 1st
(2d6 at 3rd, 3d6 at 5th, and so on). Creatures that take damage from channeled energy receive a Will
save to halve the damage. The DC of this save is equal to 10 + 1/2 the cleric's level + the cleric's
Charisma modifier. Creatures healed by channeled energy cannot exceed their maximum hit point
total—all excess healing is lost. A cleric may channel energy a number of times per day equal to 3 +
her Charisma modifier. This is a standard action that does not provoke an attack of opportunity. A
cleric can choose whether or not to include herself in this effect. A cleric must be able to present
her holy symbol to use this ability.

#### Domains {#domains}

A cleric's deity influences her alignment, what magic she can perform, her values, and how others
see her. A cleric chooses two [domains](ref/ability/domains) from among those belonging to her
deity. A cleric can select an alignment domain (Chaos, Evil, Good, or Law) only if her alignment
matches that domain. If a cleric is not devoted to a particular deity, she still selects two domains
to represent her spiritual inclinations and abilities (subject to GM approval). The restriction on
alignment domains still applies.

Each domain grants a number of domain powers, dependent upon the level of the cleric, as well as a
number of bonus spells. A cleric gains one domain spell slot for each level of cleric spell she can
cast, from 1st on up. Each day, a cleric can prepare one of the spells from her two domains in that
slot. If a domain spell is not on the cleric spell list, a cleric can prepare it only in her domain
spell slot. Domain spells cannot be used to cast spells spontaneously.

In addition, a cleric gains the listed powers from both of her domains, if she is of a high enough
level. Unless otherwise noted, using a domain power is a standard action. Cleric domains are listed
at the end of this class entry.

#### Spontaneous Casting {#spontaneous-casting}

A good cleric (or a neutral cleric of a good deity) can channel stored spell energy into healing
spells that she did not prepare ahead of time. The cleric can "lose" any prepared spell that is not
an orison or domain spell in order to cast any cure spell of the same spell level or lower (a cure
spell is any spell with "cure" in its name).

An evil cleric (or a neutral cleric who worships an evil deity) can't convert prepared spells to
cure spells but can convert them to inflict spells (an inflict spell is one with "inflict" in its
name).

A cleric who is neither good nor evil and whose deity is neither good nor evil can convert spells to
either cure spells or inflict spells (player's choice). Once the player makes this choice, it cannot
be reversed. This choice also determines whether the cleric channels positive or negative energy
(see Channel Energy).

### Ex-Clerics

A cleric who grossly violates the code of conduct required by her god loses all spells and class
features, except for armor and shield proficiencies and proficiency with simple weapons. She cannot
thereafter gain levels as a cleric of that god until she [atones](ref/spell/atonement) for her deeds
(see the _atonement_ spell description).

### Domains {#domain-list}

Clerics may select any two of the domains granted by their deity. Clerics without a deity may select
any two domains (choice are subject to GM approval).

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

**Proxy (Su)**

At 20th level, the cleric forges a direct, personal connection to her deity. She knows instinctively
whether her deity would approve or disapprove of a given course of action or idea (though deities
rarely bother to form opinions about overly mundane or trivial events). In addition, she can select
an additional domain from the list offered by her deity.

**Also available:** Soul Channel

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

**Angelfire Apostle**

**Class:** cleric

**Modifies or Replaces:** Armor Proficiency; Spellcasting; Alignment; Channel Energy

**Description:** Angelfire apostles use the powers of good to avoid violence when possible and
cleanse both maladies and evil creatures with blinding flames.

**Appeaser**

**Class:** cleric

**Modifies or Replaces:** Aura; Channel Energy; Alignment; Spells; Domains

**Description:** A rare few seek the power of dark forces for brighter ends by focusing on the
utilitarian aspects of a god's portfolio, appeasing their deities through high praise and glorifying
their chosen gods' unaligned aspects.

**Asmodean Advocate**

**Class:** cleric

**Modifies or Replaces:** Domains

**Description:** For the faithful of Asmodeus, the words used in a negotiation or contract matter
more than their intent.

**Blossoming Light**

**Class:** cleric

**Modifies or Replaces:** Armor Proficiency; Alignment; Channel Energy; Domains

**Description:** Blossoming lights are clerics who take their pursuit of purity and light to
extremes.

**Cardinal**

**Class:** cleric

**Modifies or Replaces:** Armor Proficiency; Spontaneous Casting; Domain; Class Skills; Skill Ranks;
Base Attack Bonus

**Description:** Cardinals wield significant political power, engaging in the game of intrigue on
behalf of their churches

**Channeler of the Unknown**

**Class:** cleric

**Modifies or Replaces:** Weapon and Armor Proficiency; Spells; Aura; Channel Energy; Domains;
Spontaneous Casting

**Description:** (Ex-cleric archetype) Channelers of the unknown are those faithless clerics who
channel the power of an unknown entity or force of the universe

**Cloistered Cleric**

**Class:** cleric

**Modifies or Replaces:** Class Skills; Skill Ranks; Weapon/Armor Proficiencies; Domains; Spells

**Description:** Cloistered clerics typically live in a temple and rarely interact with the outside
world. They are bookish and well learned in the lore of the faith, paying less attention to its
magical and martial aspects.

**Crashing Wave**

**Class:** cleric

**Modifies or Replaces:** Deity; Bonus Languages; Channel Energy; Spontaneous Casting

**Description:** Clerics who live in or near the sea sometimes embrace the watery aspect of Gozreh
over the deity's other dimensions and take the title of crashing wave; such clerics understand the
tempestuousness and cruelty of the sea, but also its generosity and bounty

**Crusader**

**Class:** cleric

**Modifies or Replaces:** Domains; Spells

**Description:** Crusaders serve the militant arm of a church, ready to stand guard over the
religion's holy places and to be its swift, avenging arm against those who resist its truth.

**Demonic Apostle**

**Class:** cleric

**Modifies or Replaces:** Domains; Channel Energy

**Description:** (Drow Only) Demon worship is common among the drow, and so are ranks of demonic
apostles, who gain magical insight from their dark lords and crush their chaotic masters' enemies by
channeling demonic energy.

**Divine Paragon**

**Class:** cleric

**Modifies or Replaces:** Alignment; Domain; Aura

**Description:** Divine paragons strive to emulate their god's ideals as closely as possible.

**Divine Scourge**

**Class:** cleric

**Modifies or Replaces:** Domains; Channel Energy

**Description:** Divine scourges take on the role of dealing out unique punishments on behalf of
their deities, taking pleasure in carrying out their sacrosanct duties.

**Divine Strategist**

**Class:** cleric

**Modifies or Replaces:** Domains; Channel Energy

**Description:** The divine strategist leads the armies of the faithful, not from the front lines
but through her clever strategy and tactical acumen.

**Ecclesitheurge**

**Class:** cleric

**Modifies or Replaces:** Weapon/Armor Proficiencies; Domain; Channel Energy

**Description:** Eschewing physical armor for protection via the strength of his faith, an
ecclesitheurge focuses on the miracles his deity bestows and the breadth of that deity's dominion.

**Elder Mythos Cultist**

**Class:** cleric

**Modifies or Replaces:** Alignment; Domains; Channel Energy; Spontaneous Casting; 5th, 11th, and
19th-level Channel Energy increase

**Description:** Typically grasping, secretive, and thoroughly mad, Elder Mythos cultists open their
bodies and minds to horrifying realities not meant for the sane as they strive to prepare the world
for the eventual return of their alien masters.

**Evangelist**

**Class:** cleric

**Modifies or Replaces:** Class Skills; Weapon and Armor Proficiency; Domains; Channel Energy;
Spontaneous Casting

**Description:** The evangelist is the voice of her religion in the world.

**Fiendish Vessel**

**Class:** cleric

**Modifies or Replaces:** Alignment; Domains; Channel Energy

**Description:** (Tiefling Only) Fiendish vessels, through their fiendish heritage, share an innate
connection with their patron, and that connection grants them understanding and power.

**Forgemaster**

**Class:** cleric

**Modifies or Replaces:** Domains; Channel Energy

**Description:** (Dwarf Only) Forgemasters are priestly dwarves who are ritual casters and expert
enchanters, able to produce their rune-graven armaments with astonishing speed.

**Foundation of Faith**

**Class:** cleric

**Modifies or Replaces:** Channel Energy

**Description:** Whether aiding the faithful or defending against the depredations of unbelievers, a
foundation of faith is unshakable in her convictions.

**Herald Caller**

**Class:** cleric

**Modifies or Replaces:** Class Skills; Skill Ranks; Domains; Armor Proficiencies

**Description:** Unlike warpriests or paladins, who charge headlong into battle in the name of their
patron deities, herald callers are adept at calling powerful outsiders to aid their brethren in
battle.

**Hidden Priest**

**Class:** cleric

**Modifies or Replaces:** 1st-level Domain Power, 8th-level Domain Power

**Description:** When practicing their religion is outlawed, the hidden priest learns to hide their
true nature and practice magic in secret.

**Idealist**

**Class:** cleric

**Modifies or Replaces:** Spontaneous Casting; Channel Energy

**Description:** Idealist clerics are personifications of belief, each embracing the purest ideal of
his deity's realm.

**Iron Priest**

**Class:** cleric

**Modifies or Replaces:** Class Skills; Channel Energy; Spellcasting; Spontaneous Casting

**Description:** Iron priests preach of the messengers from beyond the stars, envoys of the divine
brought to Golarion in a falling star.

**Lawspeaker**

**Class:** cleric

**Modifies or Replaces:** Alignment; Domains

**Description:** Lawspeakers spread their philosophy of certain and unwavering justice throughout
the Inner Sea region.

**Mendevian Priest**

**Class:** cleric

**Modifies or Replaces:** Weapon and Armor Proficiency; Spellcasting; Domains

**Description:** Crusade-minded clerics of Iomedae, Gorum, and other churches come to Mendev to
learn battlefield tactics and the weaknesses of demons.

**Merciful Healer**

**Class:** cleric

**Modifies or Replaces:** Domains; Channel Energy

**Description:** The merciful healer is a master of battlefield revivification, sustaining and
restoring allies to keep them in the fight.

**Roaming Exorcist**

**Class:** cleric

**Modifies or Replaces:** Skill Ranks; Weapon/Armor Proficiencies; Domains; Channel Energy

**Description:** The roaming exorcist travels far and wide to root out possessions, hauntings, and
hidden evils. The roaming exorcist extracts unruly spirits from not only victims of possession, but
also haunted sites and accursed items.

**Sacred Attendant**

**Class:** cleric

**Modifies or Replaces:** Armor Proficiency; Channel Energy; Domains

**Description:** Sacred attendants bring out the varied beauty in everyone they help, and they
typically worship deities of beauty, love, and sex.

**Scroll Scholar**

**Class:** cleric

**Modifies or Replaces:** 1st Level Domain Power; Channel Energy 5th level increase, 4th-level spell
slot; Class Skills

**Description:** Those who trade some of their potential to better understand ancient texts and
scrolls can become learned scroll scholars.

**Separatist**

**Class:** cleric

**Modifies or Replaces:** Weapon and Armor Proficiency; Domains

**Description:** A radical cleric, unsatisfied with the orthodoxy of her deity's teachings, forges
her own path of defiant divine expression.

**Stoic Caregiver**

**Class:** cleric

**Modifies or Replaces:** Channel Energy; Domains

**Description:** Stoic caregivers are champions of life in defiance of untimely death as well as
undeath.

**Theologian**

**Class:** cleric

**Modifies or Replaces:** Domains

**Description:** A theologian is an expert on one particular area of her religion

**Triadic Priest**

**Class:** cleric

**Modifies or Replaces:** Domains

**Description:** Power comes not just from communion with one's deity, but also from the formation
of divine triumvirates. At the head of these groups are triadic priests.

**Undead Lord**

**Class:** cleric

**Modifies or Replaces:** Domains

**Description:** An undead lord is a cleric focused on using necromancy to control undead.

**Varisian Pilgrim**

**Class:** cleric

**Modifies or Replaces:** Altered Domain Abilities; Medium Armor/Shield Proficiency; 8th-level
Domain Power

**Description:** While most clerics are associated with a particular temple, adventuring clerics
spend much of their time away from their favored place of worship, and there are those who worship
primarily on the road and during the journey.

### Archetypes by Feature

|Archetype|Alignment|Armor Proficiency|Aura|Base Attack Bonus|Bonus Languages|Channel Energy|5th-level Channel Energy increase|11th-level Channel Energy increase|19th-level Channel Energy increase|Class Skills|Deity|Domains|1st-level Domain Power|8th-level Domain Power|Skill Ranks|Spellcasting|4th-level spell slot|Spontaneous Casting|Weapon Proficiency|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|[Angelfire Apostle](ref/arc-cleric/angelfire-apostle)|X|X||||X||||||||||X||||
|[Appeaser](ref/arc-cleric/appeaser)|X||X|||X||||||X||||X||||
|[Asmodean Advocate](ref/arc-cleric/asmodean-advocate)||||||||||||X||||||||
|[Blossoming Light](ref/arc-cleric/blossoming-light)|X|X||||X||||||X||||||||
|[Cardinal](ref/arc-cleric/cardinal)||X||X||||||X||X|||X|||X||
|[Channeler of the Unknown](ref/arc-cleric/channeler-of-the-unknown)||X|X|||X||||||X||||X||X|X|
|[Cloistered Cleric](ref/arc-cleric/cloistered-cleric)||X||||||||X||X|||X|X|||X|
|[Crashing Wave](ref/arc-cleric/crashing-wave)|||||X|X|||||X|||||||X||
|[Crusader](ref/arc-cleric/crusader)||||||||||||X||||X||||
|[Demonic Apostle](ref/arc-cleric/demonic-apostle)||||||X||||||X||||||||
|[Divine Paragon](ref/arc-cleric/divine-paragon)|X||X|||||||||X||||||||
|[Divine Scourge](ref/arc-cleric/divine-scourge)||||||X||||||X||||||||
|[Divine Strategist](ref/arc-cleric/divine-strategist)||||||X||||||X||||||||
|[Ecclesitheurge](ref/arc-cleric/ecclesitheurge)||X||||X||||||X|||||||X|
|[Elder Mythos Cultist](ref/arc-cleric/elder-mythos-cultist)|X|||||X|X|X|X|||X||||||X||
|[Evangelist](ref/arc-cleric/evangelist)||X||||X||||X||X||||||X|X|
|[Fiendish Vessel](ref/arc-cleric/fiendish-vessel)|X|||||X||||||X||||||||
|[Forgemaster](ref/arc-cleric/forgemaster)||||||X||||||X||||||||
|[Foundation of Faith](ref/arc-cleric/foundation-of-faith)||||||X||||||||||||||
|[Herald Caller](ref/arc-cleric/herald-caller)||X||||||||X||X|||X|||||
|[Hidden Priest](ref/arc-cleric/hidden-priest)|||||||||||||X|X||||||
|[Idealist](ref/arc-cleric/idealist)||||||X||||||||||||X||
|[Iron Priest](ref/arc-cleric/iron-priest)||||||X||||X||||||X||X||
|[Lawspeaker](ref/arc-cleric/lawspeaker)|X|||||||||||X||||||||
|[Mendevian Priest](ref/arc-cleric/mendevian-priest)||X||||||||||X||||X|||X|
|[Merciful Healer](ref/arc-cleric/merciful-healer)||||||X||||||X||||||||
|[Roaming Exorcist](ref/arc-cleric/roaming-exorcist)||X||||X||||||X|||X||||X|
|[Sacred Attendant](ref/arc-cleric/sacred-attendant)||X||||X||||||X||||||||
|[Scroll Scholar](ref/arc-cleric/scroll-scholar)|||||||X|||X|||X||||X|||
|[Separatist](ref/arc-cleric/separatist)||X||||||||||X|||||||X|
|[Stoic Caregiver](ref/arc-cleric/stoic-caregiver)||||||X||||||X||||||||
|[Theologian](ref/arc-cleric/theologian)||||||||||||X||||||||
|[Triadic Priest](ref/arc-cleric/triadic-priest)||||||||||||X||||||||
|[Undead Lord](ref/arc-cleric/undead-lord)||||||||||||X||||||||
|[Varisian Pilgrim](ref/arc-cleric/varisian-pilgrim)||X||||||||||X||X||||||

### Favored Class Bonuses

_The favored class options for cleric are listed on the
[separate class options page](ref/carried/advanced-race-guide/rules/core-races/alternate-racial-rules#favored-class-options)._
