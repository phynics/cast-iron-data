+++
id = "ref/class/paladin"
kind = "class"
title = "Paladin"
aon = "ClassDisplay.aspx?ItemName=Paladin"
source_ids = ["core-rulebook", "advanced-players-guide", "healers-handbook", "chronicle-of-legends"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "paladin", path = "json/classes3.json" },
]
[[sources]]
publication = "core-rulebook"
page = "60"
[[sources]]
publication = "advanced-players-guide"
page = "72"
[[sources]]
publication = "healers-handbook"
page = "25"
[[sources]]
publication = "chronicle-of-legends"
page = "28-29"

[fields]
kind = "class"
class_type = "core"
hit_die = "d10"
skill_ranks = "2 + Int modifier"
features = [
  { anchor = "aura-of-good", level = 1 },
  { anchor = "detect-evil", level = 1 },
  { anchor = "smite-evil", level = 1 },
  { anchor = "divine-grace", level = 2 },
  { anchor = "lay-on-hands", level = 2 },
  { anchor = "aura-of-courage", level = 3 },
  { anchor = "divine-health", level = 3 },
  { anchor = "mercy", level = 3 },
  { anchor = "channel-positive-energy", level = 4 },
  { anchor = "spells", level = 4 },
  { anchor = "divine-bond", level = 5 },
  { anchor = "aura-of-resolve", level = 8 },
  { anchor = "aura-of-justice", level = 11 },
  { anchor = "aura-of-faith", level = 14 },
  { anchor = "aura-of-righteousness", level = 17 },
  { anchor = "holy-champion", level = 20 },
]
+++

Through a select, worthy few shines the power of the divine. Called paladins, these noble souls
dedicate their swords and lives to the battle against evil. Knights, crusaders, and law-bringers,
paladins seek not just to spread divine justice but to embody the teachings of the virtuous deities
they serve. In pursuit of their lofty goals, they adhere to ironclad laws of morality and
discipline. As reward for their righteousness, these holy champions are blessed with boons to aid
them in their quests: powers to banish evil, heal the innocent, and inspire the faithful. Although
their convictions might lead them into conflict with the very souls they would save, paladins
weather endless challenges of faith and dark temptations, risking their lives to do right and
fighting to bring about a brighter future.

**Role:** Paladins serve as beacons for their allies within the chaos of battle. While deadly
opponents of evil, they can also empower goodly souls to aid in their crusades. Their magic and
martial skills also make them well suited to defending others and blessing the fallen with the
strength to continue fighting.

**Alignment:** Lawful good

**Hit Die:** d10

**Starting Wealth:** 5d6 × 10 gp (average 175 gp)

**Skill Points per Level:** 2 + Int modifier

**Class Skills (Dex):** Ride

**Class Skills (Int):** Craft (any), Knowledge (nobility), Knowledge (religion), Spellcraft

**Class Skills (Wis):** Heal, Profession (any), Sense Motive

**Class Skills (Cha):** Diplomacy, Handle Animal

### Class Features and Spells Per Day

|Level|Base Attack Bonus|Fort Save|Ref Save|Will Save|Special|1st|2nd|3rd|4th|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|1st|+1|+2|+0|+2|Aura of good, detect evil, smite evil 1/day|-|-|-|-|
|2nd|+2|+3|+0|+3|Divine grace, lay on hands|-|-|-|-|
|3rd|+3|+3|+1|+3|Aura of courage, divine health, mercy|-|-|-|-|
|4th|+4|+4|+1|+4|Channel positive energy, smite evil 2/day|0|-|-|-|
|5th|+5|+4|+1|+4|Divine bond|1|-|-|-|
|6th|+6/+1|+5|+2|+5|Mercy|1|-|-|-|
|7th|+7/+2|+5|+2|+5|Smite evil 3/day|1|0|-|-|
|8th|+8/+3|+6|+2|+6|Aura of resolve|1|1|-|-|
|9th|+9/+4|+6|+3|+6|Mercy|2|1|-|-|
|10th|+10/+5|+7|+3|+7|Smite evil 4/day|2|1|0|-|
|11th|+11/+6/+1|+7|+3|+7|Aura of justice|2|1|1|-|
|12th|+12/+7/+2|+8|+4|+8|Mercy|2|2|1|-|
|13th|+13/+8/+3|+8|+4|+8|Smite evil 5/day|3|2|1|0|
|14th|+14/+9/+4|+9|+4|+9|Aura of faith|3|2|1|1|
|15th|+15/+10/+5|+9|+5|+9|Mercy|3|2|2|1|
|16th|+16/+11/+6/+1|+10|+5|+10|Smite evil 6/day|3|3|2|1|
|17th|+17/+12/+7/+2|+10|+5|+10|Aura of righteousness|4|3|2|1|
|18th|+18/+13/+8/+3|+11|+6|+11|Mercy|4|3|2|2|
|19th|+19/+14/+9/+4|+11|+6|+11|Smite evil 7/day|4|3|3|2|
|20th|+20/+15/+10/+5|+12|+6|+12|Holy champion|4|4|3|3|

### Class Features {#class-features}

All of the following are class features of the paladin.

#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}

Paladins are proficient with all simple and martial weapons, with all types of armor (heavy, medium,
and light), and with shields (except tower shields).

#### Aura of Good (Ex) {#aura-of-good}

The power of a paladin's aura of good (see the _[detect good](ref/spell/detect-good)_ spell) is
equal to her paladin level.

#### Detect Evil (Sp) {#detect-evil}

At will, a paladin can use _[detect evil](ref/spell/detect-evil),_ as the spell. A paladin can, as a
move action, concentrate on a single item or individual within 60 feet and determine if it is evil,
learning the strength of its aura as if having studied it for 3 rounds. While focusing on one
individual or object, the paladin does not [detect evil](ref/spell/detect-evil) in any other object
or individual within range.

#### Smite Evil (Su) {#smite-evil}

Once per day, a paladin can call out to the powers of good to aid her in her struggle against evil.
As a swift action, the paladin chooses one target within sight to smite. If this target is evil, the
paladin adds her Charisma bonus (if any) to her attack rolls and adds her paladin level to all
damage rolls made against the target of her smite. If the target of smite evil is an
[outsider](ref/type/outsider) with the evil subtype, an evil-aligned [dragon](ref/type/dragon), or
an [undead](ref/type/undead) creature, the bonus to damage on the first successful attack increases
to 2 points of damage per level the paladin possesses. Regardless of the target, smite evil attacks
automatically bypass any DR the creature might possess.

In addition, while smite evil is in effect, the paladin gains a deflection bonus equal to her
Charisma modifier (if any) to her AC against attacks made by the target of the smite. If the paladin
targets a creature that is not evil, the smite is wasted with no effect.

The smite evil effect remains until the target of the smite is dead or the next time the paladin
rests and regains her uses of this ability. At 4th level, and at every three levels thereafter, the
paladin may smite evil one additional time per day, as indicated on Table 3–11, to a maximum of
seven times per day at 19th level.

#### Divine Grace (Su) {#divine-grace}

At 2nd level, a paladin gains a bonus equal to her Charisma bonus (if any) on all saving throws.

#### Lay On Hands (Su) {#lay-on-hands}

Beginning at 2nd level, a paladin can heal wounds (her own or those of others) by touch. Each day
she can use this ability a number of times equal to 1/2 her paladin level plus her Charisma
modifier. With one use of this ability, a paladin can heal 1d6 hit points of damage for every two
paladin levels she possesses. Using this ability is a standard action, unless the paladin targets
herself, in which case it is a swift action. Despite the name of this ability, a paladin only needs
one free hand to use this ability.

Alternatively, a paladin can use this healing power to deal damage to undead creatures, dealing 1d6
points of damage for every two levels the paladin possesses. Using lay on hands in this way requires
a successful melee touch attack and doesn't provoke an attack of opportunity. Undead do not receive
a saving throw against this damage.

#### Aura of Courage (Su) {#aura-of-courage}

At 3rd level, a paladin is immune to fear (magical or otherwise). Each ally within 10 feet of her
gains a +4 morale bonus on saving throws against fear effects. This ability functions only while the
paladin is conscious, not if she is unconscious or dead.

#### Divine Health (Ex) {#divine-health}

At 3rd level, a paladin is immune to all diseases, including supernatural and magical diseases,
including [mummy rot](ref/carried/core-rulebook/rules/glossary/special-abilities/curses/mummy-rot).

#### Mercy (Su) {#mercy}

At 3rd level, and every three levels thereafter, a paladin can select one mercy. Each mercy adds an
effect to the paladin's lay on hands ability. Whenever the paladin uses lay on hands to heal damage
to one target, the target also receives the additional effects from all of the mercies possessed by
the paladin. A mercy can remove a condition caused by a curse, disease, or poison without curing the
affliction. Such conditions return after 1 hour unless the mercy actually removes the affliction
that causes the condition.

At 3rd level, the paladin can select from the following initial mercies.

- Fatigued: The target is no longer fatigued.
- Shaken: The target is no longer shaken.
- Sickened: The target is no longer sickened.

At 6th level, a paladin adds the following mercies to the list of those that can be selected.

- Dazed: The target is no longer dazed.
- Diseased: The paladin's lay on hands ability also acts as _remove disease_, using the paladin's
  level as the caster level.
- Staggered: The target is no longer staggered, unless the target is at exactly 0 hit points.

At 9th level, a paladin adds the following mercies to the list of those that can be selected.

- Cursed: The paladin's lay on hands ability also acts as _remove curse,_ using the paladin's level
  as the caster level.
- Exhausted: The target is no longer exhausted. The paladin must have the fatigue mercy before
  selecting this mercy.
- Frightened: The target is no longer frightened. The paladin must have the shaken mercy before
  selecting this mercy.
- Nauseated: The target is no longer nauseated. The paladin must have the sickened mercy before
  selecting this mercy.
- Poisoned: The paladin's lay on hands ability also acts as _neutralize poison_, using the paladin's
  level as the caster level.

At 12th level, a paladin adds the following mercies to the list of those that can be selected.

- Blinded: The target is no longer blinded.
- Deafened: The target is no longer deafened.
- Paralyzed: The target is no longer paralyzed.
- Stunned: The target is no longer stunned.

These abilities are cumulative. For example, a 12th-level paladin's lay on hands ability heals 6d6
points of damage and might also cure fatigued and exhausted conditions as well as removing diseases
and neutralizing poisons. Once a condition or spell effect is chosen, it can't be changed.

#### Channel Positive Energy (Su) {#channel-positive-energy}

When a paladin reaches 4th level, she gains the supernatural ability to
[channel positive energy](ref/ability/channel-energy) like a cleric. Using this ability consumes two
uses of her lay on hands ability. A paladin uses her level as her effective cleric level when
channeling positive energy. This is a Charisma-based ability.

#### Spells {#spells}

Beginning at 4th level, a paladin gains the ability to cast a small number of divine spells which
are drawn from the paladin spell list presented in Chapter 10. A paladin must choose and prepare her
spells in advance.

To prepare or cast a spell, a paladin must have a Charisma score equal to at least 10 + the spell
level. The Difficulty Class for a saving throw against a paladin's spell is 10 + the spell level +
the paladin's Charisma modifier.

Like other spellcasters, a paladin can cast only a certain number of spells of each spell level per
day. Her base daily spell allotment is given on Table 3–11. In addition, she receives
[bonus spells per day](ref/rule/determine-bonuses) if she has a high Charisma score (see Table 1–3).
When Table 3–11 indicates that the paladin gets 0 spells per day of a given spell level, she gains
only the bonus spells she would be entitled to based on her Charisma score for that spell level.

A paladin must spend 1 hour each day in quiet prayer and meditation to regain her daily allotment of
spells. A paladin may prepare and cast any spell on the paladin spell list, provided that she can
cast spells of that level, but she must choose which spells to prepare during her daily meditation.

Through 3rd level, a paladin has no caster level. At 4th level and higher, her caster level is equal
to her paladin level - 3.

#### Divine Bond (Sp) {#divine-bond}

Upon reaching 5th level, a paladin forms a divine bond with her god. This bond can take one of two
forms. Once the form is chosen, it cannot be changed.

The first type of bond allows the paladin to enhance her weapon as a standard action by calling upon
the aid of a celestial spirit for 1 minute per paladin level. When called, the spirit causes a held
weapon to shed light as a torch. At 5th level, this spirit grants the weapon a +1 enhancement bonus.
For every three levels beyond 5th, the weapon gains another +1 enhancement bonus, to a maximum of +6
at 20th level. These bonuses can be added to the weapon, stacking with existing weapon bonuses to a
maximum of +5, or they can be used to add any of the following weapon properties: _axiomatic_,
_brilliant energy, defending, disruption, flaming, flaming burst, holy, keen, merciful_, and
_speed_. Adding these properties consumes an amount of bonus equal to the property's cost (see Table
15–9). These bonuses are added to any properties the weapon already has, but duplicate abilities do
not stack. If the weapon is not magical, at least a +1 enhancement bonus must be added before any
other properties can be added. The bonus and properties granted by the spirit are determined when
the spirit is called and cannot be changed until the spirit is called again. The celestial spirit
imparts no bonuses if the weapon is held by anyone other than the paladin but resumes giving bonuses
if returned to the paladin. These bonuses apply to only one end of a double weapon. A paladin can
use this ability once per day at 5th level, and one additional time per day for every four levels
beyond 5th, to a total of four times per day at 17th level.

If a weapon bonded with a celestial spirit is destroyed, the paladin loses the use of this ability
for 30 days, or until she gains a level, whichever comes first. During this 30- day period, the
paladin takes a -1 penalty on attack and weapon damage rolls.

The second type of bond allows a paladin to gain the service of an unusually intelligent, strong,
and loyal steed to serve her in her crusade against evil. This mount is usually a horse (for a
Medium paladin) or a pony (for a Small paladin), although more exotic mounts, such as a boar, camel,
or dog are also suitable. This mount functions as a druid's animal companion, using the paladin's
level as her effective druid level. Bonded mounts have an Intelligence of at least 6.

Once per day, as a full-round action, a paladin may magically call her mount to her side. This
ability is the equivalent of a spell of a level equal to one-third the paladin's level. The mount
immediately appears adjacent to the paladin. A paladin can use this ability once per day at 5th
level, and one additional time per day for every 4 levels thereafter, for a total of four times per
day at 17th level.

At 11th level, the mount gains the celestial template (see the _Pathfinder RPG Bestiary_) and
becomes a magical beast for the purposes of determining which spells affect it. At 15th level, a
paladin's mount gains spell resistance equal to the paladin's level + 11.

Should the paladin's mount die, the paladin may not summon another mount for 30 days or until she
gains a paladin level, whichever comes first. During this 30- day period, the paladin takes a -1
penalty on attack and weapon damage rolls.

The _Healer's Handbook_ offers [variant divine bonds](ref/ability/variant-divine-bonds) that a
paladin can choose instead of these two.

#### Aura of Resolve (Su) {#aura-of-resolve}

At 8th level, a paladin is immune to charm spells and
[spell-like abilities](ref/umr/spell-like-abilities). Each ally within 10 feet of her gains a +4
morale bonus on saving throws against charm effects.

This ability functions only while the paladin is conscious, not if she is unconscious or dead.

#### Aura of Justice (Su) {#aura-of-justice}

At 11th level, a paladin can expend two uses of her smite evil ability to grant the ability to smite
evil to all allies within 10 feet, using her bonuses. Allies must use this smite evil ability by the
start of the paladin's next turn and the bonuses last for 1 minute. Using this ability is a free
action. Evil creatures gain no benefit from this ability.

#### Aura of Faith (Su) {#aura-of-faith}

At 14th level, a paladin's weapons are treated as good-aligned for the purposes of overcoming
[damage reduction](ref/rule/damage-reduction). Any attack made against an enemy within 10 feet of
her is treated as good-aligned for the purposes of overcoming damage reduction.

This ability functions only while the paladin is conscious, not if she is unconscious or dead.

#### Aura of Righteousness (Su) {#aura-of-righteousness}

At 17th level, a paladin gains DR 5/evil and immunity to compulsion spells and
[spell-like abilities](ref/umr/spell-like-abilities). Each ally within 10 feet of her gains a +4
morale bonus on saving throws against compulsion effects.

This ability functions only while the paladin is conscious, not if she is unconscious or dead.

#### Holy Champion (Su) {#holy-champion}

At 20th level, a paladin becomes a conduit for the power of her god. Her DR increases to 10/evil.
Whenever she uses smite evil and successfully strikes an evil outsider, the outsider is also subject
to a _[banishment](ref/spell/banishment),_ using her paladin level as the caster level (her weapon
and holy symbol automatically count as objects that the subject hates). After the
_[banishment](ref/spell/banishment)_ effect and the damage from the attack is resolved, the smite
immediately ends. In addition, whenever she channels positive energy or uses lay on hands to heal a
creature, she heals the maximum possible amount.

#### Code of Conduct {#code-of-conduct}

A paladin must be of lawful good alignment and loses all class features except proficiencies if she
ever willingly commits an evil act.

Additionally, a paladin's code requires that she respect legitimate authority, act with honor (not
lying, not cheating, not using poison, and so forth), help those in need (provided they do not use
the help for evil or chaotic ends), and punish those who harm or threaten innocents.

#### Associates {#associates}

While she may adventure with good or neutral allies, a paladin avoids working with evil characters
or with anyone who consistently offends her moral code. Under exceptional circumstances, a paladin
can ally with evil associates, but only to defeat what she believes to be a greater evil. A paladin
should seek an _[atonement](ref/spell/atonement)_ spell periodically during such an unusual
alliance, and should end the alliance immediately should she feel it is doing more harm than good. A
paladin may accept only [henchmen, followers, or cohorts](ref/feat/leadership) who are lawful good.

### Ex-Paladins

A paladin who ceases to be lawful good, who willfully commits an evil act, or who violates the code
of conduct loses all paladin spells and class features (including the service of the paladin's
mount, but not weapon, armor, and shield proficiencies). She may not progress any further in levels
as a paladin. She regains her abilities and advancement potential if she
[atones](ref/spell/atonement) for her violations (see the _atonement_ spell description in Chapter
10), as appropriate.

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

**Crusader Champion (Su)**

At 20th level, the paladin's zeal is so inspiring that it affects all around her. The ranges of all
of the paladin's auras increase by 30 feet.

**Also available:** Great Beast, Soul Channel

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

**Banishing Warden**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Smite Evil; 3rd-level Mercy; Aura of Justice

**Description:** The banishing warden is an expert at fighting all types of evil outsiders and
sending them back to their native planes.

**Champion of the Cascade**

**Class:** paladin

**Modifies or Replaces:** Armor Proficiency; Class Skills; Divine Health; Mercy; Divine Bond

**Description:** Champions of the cascade are paladins who defend the freedom and purity of
waterways, protecting the very existence of the civilizations they belong to.

**Chaos Knight**

**Class:** paladin

**Modifies or Replaces:** Lay on Hands; Mercy; Aura of Faith

**Description:** (Ganzi only) Despite the entropic forces inherent in ganzis, some forgo a life of
chaos, instead harnessing their heritage to enforce the power of law

**Chosen One**

**Class:** paladin

**Modifies or Replaces:** Divine Bond; Class Skills; Divine Grace; Smite Evil; Lay on Hands; Channel
Positive Energy

**Description:** Most paladins train for years at a temple to attain a holy status, but rarely, an
emissary of the divine appears to one of humble origins and calls her directly to the charge.

**Combat Healer Squire**

**Class:** paladin

**Modifies or Replaces:** Detect Evil; Divine Grace; Divine Health

**Description:** The combat healer squire is always ready with bandages and potions.

**Divine Defender**

**Class:** paladin

**Modifies or Replaces:** Mercy; Divine Bond

**Description:** Some paladins see themselves as the last line of defense between the teeming hordes
of evil and the innocent folk trying to make a living in a harsh, unforgiving world.

**Divine Guardian**

**Class:** paladin

**Modifies or Replaces:** Spellcasting; Detect Evil; Lay on Hands; Aura of Courage

**Description:** The divine guardian devotes herself to the protection and guardianship of one
creature at a time, be that her liege lord, an allied cleric, or an innocent facing overwhelming
danger at the hands of evil.

**Divine Hunter**

**Class:** paladin

**Modifies or Replaces:** Heavy Armor Proficiency; Aura of Courage; Divine Bond; 6th-level Mercy;
Aura of Resolve; Aura of Justice; Aura of Faith

**Description:** The divine hunter prefers to engage evil from afar, striking down her foes before
they can threaten her allies.

**Dusk Knight**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Smite Evil; Channel Positive Energy; Divine Bond; Aura of
Resolve; Aura of Justice

**Description:** Some paladins focus their training to combat the shadows and use darkness to their
advantage.

**Empyreal Knight**

**Class:** paladin

**Modifies or Replaces:** Divine Grace; Mercy; Lay on Hands; Channel Positive Energy; Divine Bond;
Holy Champion

**Description:** The empyreal knight dedicates her life to serving the celestial beings that guide
mortals in their struggle toward the light.

**Faithful Wanderer**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Skill Ranks; Detect Evil; Aura of Good; Aura of Justice;
Aura of Courage; Aura of Resolve; Aura of Faith; Aura of Righteousness; Smite Evil; Divine Bond;
Holy Champion

**Description:** A faithful wanderer is self-sufficient and unobtrusive and learns to pick her
battles carefully, lest her mission end abruptly in a blaze of glory

**Forest Preserver**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Aura of Courage; Divine Health; Channel Positive Energy;
Aura of Resolve; Aura of Justice; Aura of Faith

**Description:** Forest preservers are sacred defenders of the woodlands and of the wild creatures
and natural beauty within them.

**Forgefather's Seeker**

**Class:** paladin

**Modifies or Replaces:** Deity; Detect Evil; Smite Evil; Aura of Justice; Aura of Faith; Holy
Champion

**Description:** Torag sends his seekers to locate constructs that are used for evil or that become
uncontrollable

**Ghost Hunter**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; 6th and 9th-level Mercy

**Description:** Ghost hunters devote their lives to eliminating malevolent spirits and putting them
to rest.

**Gray Paladin**

**Class:** paladin

**Modifies or Replaces:** Alignment Restriction; Code of Conduct; Aura of Good; Class Skills; Smite
Evil; Divine Grace; Aura of Courage; Aura of Resolve; Aura of Righteousness; Divine Health; Channel
Positive Energy; Aura of Justice

**Description:** Gray paladins have discovered that in a world of intrigue, a strict code of honor
hinders their options

**Holy Guide**

**Class:** paladin

**Modifies or Replaces:** Class Skills; 3rd and 6th-level Mercies

**Description:** A holy guide believes that it's his sacred calling to clear the roads of bandits
between towns as well as to escort travelers to safety.

**Holy Gun**

**Class:** paladin

**Modifies or Replaces:** Weapon/Armor Proficiency; Detect Evil; Smite Evil; Divine Bond; Holy
Champion

**Description:** Not all paladins are knights in shining armor. Holy guns roam the world searching
for evil. And where they find it, they put it down.

**Holy Tactician**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Divine Health; Divine Bond; Aura of Courage; Aura of Resolve;
Aura of Justice; Holy Champion

**Description:** The holy tactician inspires her allies on the field of battle.

**Hospitaler**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Channel Positive Energy; Aura of Justice

**Description:** Paladins are known for their charity and for tending to the sick. The hospitaler
takes to this calling above all others, spending much of her time healing the poor, and giving aid
and succor to those in need.

**Hunting Paladin**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Armor Proficiencies; Smite Evil; Detect Evil; Spells; Aura
of Resolve

**Description:** Hunting paladins are tenacious trackers and stealthy stalkers in pursuit of
evildoers.

**Invigorator**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Aura of Justice; Holy Champion

**Description:** Invigorators devote themselves to keeping their allies bodily whole by bolstering
their health and spirits.

**Iomedaean Enforcer**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Detect Evil; Smite Evil; Aura of Faith; Aura of
Righteousness; Holy Champion

**Description:** Iomedaean enforcers have altered abilities that allow them to stand against the
forces of chaos.

**Iroran Paladin**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Weapon/Armor Proficiency; Aura of Good; Detect Evil; Smite
Evil; Aura of Courage; Channel Positive Energy; Divine Bond; Aura of Justice

**Description:** Iroran paladins meditate on self-perfection and train relentlessly, knowing that
their example can inspire others to excel.

**Knight of Coins**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Skill Ranks; Detect Evil; 3rd, 9th, 15th-level Mercy

**Description:** Knights of coins promote fair trade and stable commerce between cities and between
nations.

**Kraken Slayer**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Divine Health; Divine Bond; Aura of Faith

**Description:** Triton kraken slayers oppose all underwater threats, but they especially target the
tentacled monstrosities called krakens.

**Legate**

**Class:** paladin

**Modifies or Replaces:** Mercy

**Description:** Though they hold to the same strict paladin code, legates present themselves not as
armed crusaders, but as peaceful envoys and advisors, bringing wisdom garnered from the long, stable
history of their nation.

**Martyr**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Divine Grace; Aura of Courage; Aura of Resolve; Aura of
Righteousness; Divine Health; Lay on Hands; Mercy

**Description:** Martyrs shoulder the blackest suffering of the world onto themselves in order to
help others and inspiring their allies to achieve heights of valor rather than seeking the glory for
themselves.

**Mind Sword**

**Class:** paladin

**Modifies or Replaces:** Lay on Hands; Mercy; Channel Positive Energy; Spellcasting

**Description:** Veterans of mystical battles against demons of the Worldwound, mind swords merge
psychic and divine power, probing and cleansing minds while their telekinetic blades cleave demonic
flesh.

**Pearl Seeker**

**Class:** paladin

**Modifies or Replaces:** Armor Proficiency; Class Skills; Detect Evil; Aura of Courage; Aura of
Resolve; Spells; Divine Bond; Channel Energy

**Description:** Some paladins are called to their faith by strange empathic visions and dreams that
beckon them to the oceans and beyond.

**Redeemer**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Detect Evil; Aura of Resolve; Aura of Justice

**Description:** (Half-Orc Only) As most half-orcs are outcasts, a half-orc paladin recognizes that
often those who are monstrous are not necessarily evil and that sometimes even those who are evil
became that way because of circumstances and misfortune.

**Sacred Servant**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Spellcasting; Divine Bond; Aura of Resolve

**Description:** Paladins as a general rule, venerate the gods of good and purity, but some take
this a step further, dedicating themselves to a specific deity and furthering the cause of the
faith.

**Sacred Shield**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Channel Positive Energy; Divine Bond; Aura of Justice; Holy
Champion

**Description:** When faced by evil, the sacred shield reaches first not for a weapon, but for her
trusty shield. With her faith, she can ward others from harm.

**Scion of Talmandor**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Divine Grace; Divine Bond; Aura of Resolve; Aura of Justice

**Description:** A scion of Talmandor serve by offering assistance to the oppressed and facilitating
the peaceful transfer of power from the few to the many.

**Shining Knight**

**Class:** paladin

**Modifies or Replaces:** Divine Health; Divine Bond; Aura of Justice

**Description:** While paladins often are seen mounted atop a loyal steed, the shining knight is the
true symbol of mounted bravery.

**Silver Champion**

**Class:** paladin

**Modifies or Replaces:** Divine Bond; Channel Energy; Aura of Justice; Aura of Righteousness;
Spells; Mercy; Smite Evil; Deity

**Description:** Drake-riding paladins who serve as priests of Apsu.

**Soul Sentinel**

**Class:** paladin

**Modifies or Replaces:** 6th, 12th-level Mercy; Aura of Justice

**Description:** Soul sentinels use the strength of their resolve to stem the tide of corruption and
insanity, as they believe that the greatest tragedy is a soul lost to evil when it was within their
power to save it.

**Stonelord**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Divine Grace; Divine Health; 3rd, 9th, 12th, 15th, 18th-level
Mercies; Spells; Channel Positive Energy; Divine Bond; Aura of Justice; Holy Champion

**Description:** (Dwarf Only) A stonelord is a devoted sentinel of dwarven enclaves, drawing the
power of the earth and ancient stone to protect her people.

**Sword of Valor**

**Class:** paladin

**Modifies or Replaces:** Divine Grace; 6th-level Mercy; Aura of Justice

**Description:** A paladin who chooses to follow in Iomedae's footsteps can become a sword of valor.

**Tempered Champion**

**Class:** paladin

**Modifies or Replaces:** Spellcasting; Divine Bond

**Description:** Tempered champions are trained in the Tempering Hall in Absalom to master their
deities' favored weapons.

**Temple Champion**

**Class:** paladin

**Modifies or Replaces:** Spells; Divine Bond; Aura of Justice

**Description:** A temple champion is a powerful warrior dedicated to a good or lawful deity. She
thinks of herself primarily as a servant of her deity and secondarily as an agent of her deity's
church.

**Tortured Crusader**

**Class:** paladin

**Modifies or Replaces:** Key Ability Score; Skills; Skill Ranks; Detect Evil; Divine Grace; Smite
Evil; Lay on Hands; Channel Energy; Mercy; Spellcasting; Divine Bond; Aura of Courage; Aura of
Resolve; Aura of Faith; Aura of Righteousness; Aura of Justice

**Description:** Though tortured crusaders may be beaten and battered, body, mind, and soul, they
still somehow continue through torment and hardship. Despite setbacks and impossible odds, they
shine like candles even in the darkest times

**Tranquil Guardian**

**Class:** paladin

**Modifies or Replaces:** Smite Evil; Aura of Courage; Divine Bond; Aura of Resolve; Aura of
Justice; Holy Champion

**Description:** (Aasimar Only) A tranquil guardian is a missionary of peace and tranquility, a
soothing voice of succor in a violent and dangerous world.

**Undead Scourge**

**Class:** paladin

**Modifies or Replaces:** Aura of Resolve; Aura of Justice; Smite Evil

**Description:** Undead are an abomination in the eyes of the just and righteous. It is no surprise
then that there are some paladins that dedicate themselves to wiping these unholy terrors from the
world.

**Vindictive Bastard**

**Class:** paladin

**Modifies or Replaces:** Aura; Detect Evil; Smite Evil; Divine Grace; Lay on Hands; Divine Health;
Mercy; Channel Energy; Divine Bond; Aura of Justice; Aura of Faith; Aura of Righteousness; Holy
Champion

**Description:** (Ex-paladin archetype) A vindictive bastard is a paladin that strikes out for
retribution and revenge, far more interested in tearing down those who have harmed her or her
companions than furthering a distant deity's cause.

**Virtuous Bravo**

**Class:** paladin

**Modifies or Replaces:** Armor Proficiency; Smite Evil; Mercy; Spellcasting; Aura of Justice; Holy
Champion

**Description:** Virtuous bravos rely on their wit and grace rather than might and strong armor.

**Warrior of the Holy Light**

**Class:** paladin

**Modifies or Replaces:** Spellcasting; Aura of Faith; Lay on Hands

**Description:** Some paladins use their gifts to focus on the holy light that shines within their
souls.

**Wilderness Warden**

**Class:** paladin

**Modifies or Replaces:** Class Skills; Divine Grace; Smite Evil; Aura of Courage; 3rd, 9th,
15th-level Mercy; Spells; Aura of Resolve; Aura of Justice

**Description:** Wilderness wardens are vigilant guardians of natural places of all kinds, from
mountain peaks to tangled thickets.

### Archetypes by Feature

|Archetype|Alignment Restriction|Armor Proficiency|Aura of Courage|Aura of Faith|Aura of Good|Aura of Justice|Aura of Resolve|Aura of Righteousness|Channel Positive Energy|Class Skills|Code of Conduct|Deity|Detect Evil|Divine Bond|Divine Grace|Divine Health|Holy Champion|Key Ability Score|Lay on Hands|Mercy|3rd-level Mercy|6th-level Mercy|9th-level Mercy|12th-level Mercy|15th-level Mercy|18th-level Mercy|Skill Ranks|Smite Evil|Spellcasting|Weapon Proficiency|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|[Banishing Warden](ref/arc-paladin/banishing-warden)||||||X||||X|||||||||||X|||||||X|||
|[Champion of the Cascade](ref/arc-paladin/champion-of-the-cascade)||X||||||||X||||X||X||||X|||||||||||
|[Chaos Knight](ref/arc-paladin/chaos-knight)||||X|||||||||||||||X|X|||||||||||
|[Chosen One](ref/arc-paladin/chosen-one)|||||||||X|X||||X|X||||X|||||||||X|||
|[Combat Healer Squire](ref/arc-paladin/combat-healer-squire)|||||||||||||X||X|X|||||||||||||||
|[Divine Defender](ref/arc-paladin/divine-defender)||||||||||||||X||||||X|||||||||||
|[Divine Guardian](ref/arc-paladin/divine-guardian)|||X||||||||||X||||||X||||||||||X||
|[Divine Hunter](ref/arc-paladin/divine-hunter)||X|X|X||X|X|||||||X||||||||X|||||||||
|[Dusk Knight](ref/arc-paladin/dusk-knight)||||||X|X||X|X||||X||||||||||||||X|||
|[Empyreal Knight](ref/arc-paladin/empyreal-knight)|||||||||X|||||X|X||X||X|X|||||||||||
|[Faithful Wanderer](ref/arc-paladin/faithful-wanderer)|||X|X|X|X|X|X||X|||X|X|||X||||||||||X|X|||
|[Forest Preserver](ref/arc-paladin/forest-preserver)|||X|X||X|X||X|X||||||X|||||||||||||||
|[Forgefather's Seeker](ref/arc-paladin/forgefathers-seeker)||||X||X||||||X|X||||X|||||||||||X|||
|[Ghost Hunter](ref/arc-paladin/ghost-hunter)||||||||||||||||||||||X|X|||||X|||
|[Gray Paladin](ref/arc-paladin/gray-paladin)|X||X||X|X|X|X|X|X|X||||X|X||||||||||||X|||
|[Holy Guide](ref/arc-paladin/holy-guide)||||||||||X|||||||||||X|X|||||||||
|[Holy Gun](ref/arc-paladin/holy-gun)||X|||||||||||X|X|||X|||||||||||X||X|
|[Holy Tactician](ref/arc-paladin/holy-tactician)|||X|||X|X|||||||X||X|X|||||||||||X|||
|[Hospitaler](ref/arc-paladin/hospitaler)||||||X|||X|||||||||||||||||||X|||
|[Hunting Paladin](ref/arc-paladin/hunting-paladin)||X|||||X|||X|||X|||||||||||||||X|X||
|[Invigorator](ref/arc-paladin/invigorator)||||||X|||||||||||X|||||||||||X|||
|[Iomedaean Enforcer](ref/arc-paladin/iomedaen-enforcer)||||X||||X||X|||X||||X|||||||||||X|||
|[Iroran Paladin](ref/arc-paladin/iroran-paladin)||X|X||X|X|||X|X|||X|X||||||||||||||X||X|
|[Knight of Coins](ref/arc-paladin/knight-of-coins)||||||||||X|||X||||||||X||X||X||X||||
|[Kraken Slayer](ref/arc-paladin/kraken-slayer)||||X||||||||||X||X||||||||||||X|||
|[Legate](ref/arc-paladin/legate)||||||||||||||||||||X|||||||||||
|[Martyr](ref/arc-paladin/martyr)|||X||||X|X|||||||X|X|||X|X||||||||X|||
|[Mind Sword](ref/arc-paladin/mind-sword)|||||||||X||||||||||X|X|||||||||X||
|[Pearl Seeker](ref/arc-paladin/pearl-seeker)||X|X||||X||X|X|||X|X|||||||||||||||X||
|[Redeemer](ref/arc-paladin/redeemer)||||||X|X||||||X|||||||||||||||X|||
|[Sacred Servant](ref/arc-paladin/sacred-servant)|||||||X|||||||X||||||||||||||X|X||
|[Sacred Shield](ref/arc-paladin/sacred-shield)||||||X|||X|||||X|||X|||||||||||X|||
|[Scion of Talmandor](ref/arc-paladin/scion-of-talmandor)||||||X|X|||X||||X|X||||||||||||||||
|[Shining Knight](ref/arc-paladin/shining-knight)||||||X||||||||X||X|||||||||||||||
|[Silver Champion](ref/arc-paladin/silver-champion)||||||X||X|X|||X||X||||||||X||X||X||X|X||
|[Soul Sentinel](ref/arc-paladin/soul-sentinel)||||||X||||||||||||||||X||X|||||||
|[Stonelord](ref/arc-paladin/stonelord)||||||X|||X|||||X|X|X|X||||X||X|X|X|X||X|X||
|[Sword of Valor](ref/arc-paladin/sword-of-valor)||||||X|||||||||X|||||||X|||||||||
|[Tempered Champion](ref/arc-paladin/tempered-champion)||||||||||||||X|||||||||||||||X||
|[Temple Champion](ref/arc-paladin/temple-champion)||||||X||||||||X|||||||||||||||X||
|[Tortured Crusader](ref/arc-paladin/tortured-crusader)|||X|X||X|X|X|X|X|||X|X|X|||X|X|X|||||||X|X|X||
|[Tranquil Guardian](ref/arc-paladin/tranquil-guardian)|||X|||X|X|||||||X|||X|||||||||||X|||
|[Undead Scourge](ref/arc-paladin/undead-scourge)||||||X|X|||||||||||||||||||||X|||
|[Vindictive Bastard](ref/arc-paladin/vindictive-bastard)||||X|X|X||X|X||||X|X|X|X|X||X|X||||||||X|||
|[Virtuous Bravo](ref/arc-paladin/virtuous-bravo)||X||||X|||||||||||X|||X||||||||X|X||
|[Warrior of the Holy Light](ref/arc-paladin/warrior-of-the-holy-light)||||X|||||||||||||||X||||||||||X||
|[Wilderness Warden](ref/arc-paladin/wilderness-warden)|||X|||X|X|||X|||||X||||||X||X||X|||X|X||

### Favored Class Bonuses

_The favored class options for paladin are listed on the
[separate class options page](ref/carried/advanced-race-guide/rules/core-races/alternate-racial-rules#favored-class-options)._
