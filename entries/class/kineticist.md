+++
id = "ref/class/kineticist"
kind = "class"
title = "Kineticist"
aon = "ClassDisplay.aspx?ItemName=Kineticist"
source_ids = ["occult-adventures", "chronicle-of-legends"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "kineticist", path = "json/classes2.json" },
]
[[sources]]
publication = "occult-adventures"
page = "10"
[[sources]]
publication = "chronicle-of-legends"
page = "28-29"

[fields]
kind = "class"
class_type = "occult"
hit_die = "d8"
skill_ranks = "4 + Int modifier"
features = [
  { anchor = "elemental-focus", level = 1 },
  { anchor = "wild-talents" },
  { anchor = "burn", level = 1 },
  { anchor = "kinetic-blast", level = 1 },
  { anchor = "gather-power", level = 1 },
  { anchor = "infusion", level = 1 },
  { anchor = "elemental-defense", level = 2 },
  { anchor = "elemental-overflow", level = 3 },
  { anchor = "infusion-specialization", level = 5 },
  { anchor = "metakinesis", level = 5 },
  { anchor = "internal-buffer", level = 6 },
  { anchor = "expanded-element", level = 7 },
  { anchor = "supercharge", level = 11 },
  { anchor = "composite-specialization", level = 16 },
  { anchor = "metakinetic-master", level = 19 },
  { anchor = "omnikinesis", level = 20 },
]
+++

Kineticists are living channels for elemental matter and energy, manipulating the world around them
by drawing upon inner reserves from their own bodies. Kineticists often awaken to their kinetic
abilities during a violent or traumatic experience, releasing their power involuntarily. As kinetic
power is seldom inherited, kineticists are rarely able to find mentors to guide them, so they must
delve into these mysteries on their own to learn to control their gifts.

**Role:** Kineticists generally use their powers to assail their foes from range, but based on the
way their talents develop, they can channel their kinetic abilities for a variety of situations.
Kineticists are usually quite different from their families and friends, so they often strike out on
their own or alongside others with extraordinary talents.

**Alignment:** Any

**Hit Die:** d8

**Starting Wealth:** 1d6 × 10 gp (average 35 gp)

**Skill Points per Level:** 4 + Int modifier

**Class Skills (Dex):** Acrobatics, Stealth

**Class Skills (Int):** Craft (any)

**Class Skills (Wis):** Heal, Perception, Profession (any)

**Class Skills (Cha):** Intimidate, Use Magic Device

### Class Features

|Level|Base Attack Bonus|Fort Save|Ref Save|Will Save|Special|
| --- | --- | --- | --- | --- | --- |
|1st|+0|+2|+2|+0|Burn, elemental focus, gather power, infusion, kinetic blast|
|2nd|+1|+3|+3|+0|Elemental defense, utility wild talent|
|3rd|+2|+3|+3|+1|Elemental overflow +1, infusion|
|4th|+3|+4|+4|+1|Utility wild talent|
|5th|+3|+4|+4|+1|Infusion, infusion specialization 1, metakinesis (empower)|
|6th|+4|+5|+5|+2|Elemental overflow +2, internal buffer 1, utility wild talent|
|7th|+5|+5|+5|+2|Expanded element|
|8th|+6/+1|+6|+6|+2|Infusion specialization 2, utility wild talent|
|9th|+6/+1|+6|+6|+3|Elemental overflow +3, infusion, metakinesis (maximize)|
|10th|+7/+2|+7|+7|+3|Utility wild talent|
|11th|+8/+3|+7|+7|+3|Infusion, infusion specialization 3, internal buffer 2, supercharge|
|12th|+9/+4|+8|+8|+4|Elemental overflow +4, utility wild talent|
|13th|+9/+4|+8|+8|+4|Infusion, metakinesis (quicken)|
|14th|+10/+5|+9|+9|+4|Infusion specialization 4, utility wild talent|
|15th|+11/+6/+1|+9|+9|+5|Expanded element, elemental overflow +5|
|16th|+12/+7/+2|+10|+10|+5|Composite specialization, internal buffer 3, utility wild talent|
|17th|+12/+7/+2|+10|+10|+5|Infusion, infusion specialization 5, metakinesis (twice)|
|18th|+13/+8/+3|+11|+11|+6|Elemental overflow +6, utility wild talent|
|19th|+14/+9/+4|+11|+11|+6|Infusion, metakinetic master|
|20th|+15/+10/+5|+12|+12|+6|Infusion specialization 6, omnikinesis, utility wild talent|

The following are the class features of the kineticist.

#### Weapon and Armor Proficiency {#weapon-and-armor-proficiencies}

Kineticists are proficient with all simple weapons and light armor, but not shields.

#### Elemental Focus (Su) {#elemental-focus}

At 1st level, a kineticist chooses one primary [element](ref/ability/elements) on which to focus.
This element determines how she accesses the raw power of the Ethereal Plane, and grants her access
to specific wild talents (see below) and additional class skills. She can select aether
(telekinesis), air (aerokinesis), earth (geokinesis), fire (pyrokinesis), or water (hydrokinesis).
She gains her selected element's basic utility wild talent (basic telekinesis, basic aerokinesis,
basic geokinesis, basic pyrokinesis, or basic hydrokinesis; see page 23) as a bonus wild talent. See
Elements on page 14 for the specific abilities granted by each element.

#### Wild Talents {#wild-talents}

A kineticist can use wild talents—magical abilities similar to spells but drawn from the
kineticist's innate psychic talent and usable at will. Wild talents are typically
[spell-like abilities](ref/umr/spell-like-abilities) (though some are supernatural abilities), and
take a standard action to use unless otherwise noted. A wild talent always has the elemental
descriptor or descriptors (aether, air, earth, fire, or water) matching its Element entry. A wild
talent that can be used with any of several elements gains the appropriate elemental descriptor when
used with an element. For example, the [wall](ref/kinetic/wall) wild talent gains the earth
descriptor when used by a geokineticist.

Every wild talent has an effective spell level. A kineticist can always select 1st-level wild
talents, but she can select a wild talent of a higher level only if her kineticist level is at least
double the wild talent's effective spell level. Kinetic blast and defense wild talents are always
considered to have an effective spell level equal to 1/2 the kineticist's class level (to a maximum
effective spell level of 9th at kineticist level 18th).

Unless otherwise noted, the DC for a saving throw against a wild talent is equal to 10 + the wild
talent's effective spell level + the kineticist's Constitution modifier. The kineticist uses her
Constitution modifier on all [concentration](ref/rule/concentration) checks for wild talents.

In addition to the wild talents she gains from her other class features, at 2nd level and every 2
levels thereafter, a kineticist selects a new
[utility wild talent](ref/ability/wild-utility-talents) from the list of options available to her. A
kineticist can select only universal wild talents or those that match her element (see Elemental
Focus above). At 6th, 10th, and 16th levels, a kineticist can replace one of her utility wild
talents with another wild talent of the same level or lower. She can't replace a wild talent that
she used to qualify for another of her wild talents.

#### Burn (Ex) {#burn}

At 1st level, a kineticist can overexert herself to channel more power than normal, pushing past the
limit of what is safe for her body by accepting burn. Some of her wild talents allow her to accept
burn in exchange for a greater effect, while others require her to accept a certain amount of burn
to use that talent at all. For each point of burn she accepts, a kineticist takes 1 point of
nonlethal damage per character level. This damage can't be healed by any means other than getting a
full night's rest, which removes all burn and associated nonlethal damage. Nonlethal damage from
burn can't be reduced or redirected, and a kineticist incapable of taking nonlethal damage can't
accept burn. A kineticist can accept only 1 point of burn per round. This limit rises to 2 points of
burn at 6th level, and rises by 1 additional point every 3 levels thereafter. A kineticist can't
choose to accept burn if it would put her total number of points of burn higher than 3 + her
Constitution modifier (though she can be forced to accept more burn from a source outside her
control). A kineticist who has accepted burn never benefits from abilities that allow her to ignore
or alter the effects she receives from nonlethal damage.

#### Kinetic Blast (Sp) {#kinetic-blast}

At 1st level, a kineticist gains a [kinetic blast wild talent](ref/ability/simple-kinetic-blasts) of
her choice. This kinetic blast must be a simple blast that matches her element. As a standard
action, the kineticist can unleash a kinetic blast at a single target up to a range of 30 feet. She
must have at least one hand free to aim the blast (or one prehensile appendage, if she doesn't have
hands). All damage from a kinetic blast is treated as magic for the purpose of bypassing
[damage reduction](ref/rule/damage-reduction). Kinetic blasts count as a type of weapon for the
purpose of feats such as [Weapon Focus](ref/feat/weapon-focus). The kineticist is never considered
to be wielding or gripping the kinetic blast (regardless of effects from form infusions; see
Infusion on page 12), and she can't use [Vital Strike](ref/feat/vital-strike) feats with kinetic
blasts. Even the weakest kinetic blast involves a sizable mass of elemental matter or energy, so
kinetic blasts always deal full damage to swarms of any size (though only area blasts deal extra
damage to swarms). A readied kinetic blast can be used to [counterspell](ref/rule/counterspells) any
spell of equal or lower level that shares its descriptor. A kinetic blast that deals energy damage
of any type (including force) has the corresponding descriptor.

The various kinetic blasts, as well as additional rules for simple blasts, are described on pages
15–16.

#### Gather Power (Su) {#gather-power}

If she has both hands free (or all of her prehensile appendages free, for unusual kineticists), a
kineticist can gather energy or elemental matter as a move action. Gathering power creates an
extremely loud, visible display in a 20-foot radius centered on the kineticist, as the energy or
matter swirls around her. Gathering power in this way allows the kineticist to reduce the total burn
cost of a blast wild talent she uses in the same round by 1 point. The kineticist can instead gather
power for 1 full round in order to reduce the total burn cost of a blast wild talent used on her
next turn by 2 points (to a minimum of 0 points). If she does so, she can also gather power as a
move action during her next turn to reduce the burn cost by a total of 3 points. If the kineticist
takes damage during or after gathering power and before using the kinetic blast that releases it,
she must succeed at a [concentration](ref/rule/concentration) check (DC = 10 + damage taken +
effective spell level of her kinetic blast) or lose the energy in a wild surge that forces her to
accept a number of points of burn equal to the number of points by which her gathered power would
have reduced the burn cost. This ability can never reduce the burn cost of a wild talent below 0
points.

#### Infusion (Su) {#infusion}

At 1st level, a kineticist gains an [infusion wild talent](ref/ability/infusion-wild-talents) from
the list of options available based on her elemental focus. She gains additional infusions at 3rd,
5th, 9th, 11th, 13th, 17th, and 19th levels. By using infusions along with her kinetic blasts, a
kineticist can alter her kinetic blasts to suit her needs. Infusions come in two types, each of
which changes a kinetic blast differently: a substance infusion causes an additional effect, while a
form infusion causes the kinetic blast to manifest in a different way. Each infusion can alter only
certain kinds of kinetic blasts, which are listed in its Associated Blasts entry. Each time the
kineticist uses one of her kinetic blast wild talents, she can apply up to one associated form
infusion and up to one associated substance infusion. Some infusions change the action required to
activate a kinetic blast or entirely transform the kinetic blast's normal effects. The burn cost
listed in each infusion's Burn entry is added to the burn cost of the kinetic blast the infusion
modifies.

The DC for a save against an infusion is based on the associated kinetic blast's effective spell
level, not the level of the infusion. The DCs for form infusions are calculated using the
kineticist's Dexterity modifier instead of her Constitution modifier. When a kineticist modifies a
kinetic blast with a form infusion and a substance infusion that both require saving throws, each
target first attempts a saving throw against the form infusion. If a target succeeds and a
successful save negates the infusion's effects, the entire kinetic blast is negated; otherwise, the
target then attempts a saving throw against the substance infusion. If a kineticist's form and
substance infusions both alter the kinetic blast's damage, apply the substance infusion's alteration
first.

At 5th, 11th, and 17th levels, a kineticist can replace one of her infusions with another infusion
of the same effective spell level or lower. She can't replace an infusion that she used to qualify
for another of her wild talents.

The descriptions of infusions begin on page 17.

#### Elemental Defense (Su) {#elemental-defense}

At 2nd level, a kineticist gains her element's
[defense wild talent](ref/ability/defense-wild-talents) (the descriptions of defense wild talents
begin on page 16).

#### Elemental Overflow (Ex) {#elemental-overflow}

At 3rd level, a kineticist's body surges with energy from her chosen element whenever she accepts
burn, causing her to glow with a nimbus of fire, weep water from her pores, or experience some other
thematic effect. In addition, she receives a bonus on her attack rolls with kinetic blasts equal to
the total number of points of burn she currently has, to a maximum bonus of +1 for every 3
kineticist levels she possesses. She also receives a bonus on damage rolls with her kinetic blast
equal to double the bonus on attack rolls. The kineticist can suppress the visual effects of
elemental overflow by concentrating for 1 full round, but doing so suppresses all of this ability's
other benefits, as well. The next time the kineticist uses any wild talent, the visual effects and
benefits return instantly.

As a kineticist's body becomes more and more suffused with her element, she begins to gain more
powerful benefits. Starting at 6th level, whenever she has at least 3 points of burn, the kineticist
gains a +2 size bonus to two physical ability scores of her choice. She also gains a chance to
ignore the effects of a critical hit or sneak attack equal to 5% × her current number of points of
burn. At 11th level, whenever the kineticist has at least 5 points of burn, these bonuses increase
to a +4 size bonus to one physical ability score of her choice and a +2 size bonus to each of her
other two physical ability scores. At 16th level, whenever the kineticist has at least 7 points of
burn, these bonuses increase to a +6 size bonus to one physical ability score of her choice, a +4
size bonus to a second physical ability score of her choice, and a +2 size bonus to the remaining
physical ability score.

#### Infusion Specialization (Ex) {#infusion-specialization}

At 5th level, whenever a kineticist uses one or more infusions with a blast, she reduces the
combined burn cost of the infusions by 1. This can't reduce the total cost of the infusions used
below 0. She reduces the burn cost by 1 additional point at 8th, 11th, 14th, 17th, and 20th levels.

#### Metakinesis (Su) {#metakinesis}

At 5th level, a kineticist gains the ability to alter her kinetic blasts as if with metamagic feats
by accepting burn. By accepting 1 point of burn, she can empower her kinetic blast (as if using
[Empower Spell](ref/feat/empower-spell)). At 9th level, by accepting 2 points of burn, she can
maximize her kinetic blast as if using [Maximize Spell](ref/feat/maximize-spell). At 13th level, by
accepting 3 points of burn, she can quicken her kinetic blast as if using
[Quicken Spell](ref/feat/quicken-spell). At 17th level, by accepting 4 points of burn, the
kineticist can use her kinetic blast twice with the same standard action, or swift action if she
also uses metakinesis to quicken the blast. When she uses a double kinetic blast, all modifications,
such as metakinesis and infusions, apply to both of the blasts, but the kineticist needs to pay the
burn cost only once.

#### Internal Buffer (Su) {#internal-buffer}

At 6th level, a kineticist's study of her body and the elemental forces that course through it allow
her to form an internal buffer to store extra energy. The buffer starts empty and doesn't replenish
each day, but the kineticist can accept 1 point of burn to add 1 point to the buffer as a full-round
action, to a maximum of 1 point total. This maximum increases to 2 points at 11th level and to 3
points at 16th level. Once the kineticist adds points to her buffer, they remain indefinitely until
she spends them. When she would otherwise accept burn, a kineticist can spend 1 point from her
buffer to avoid accepting 1 point of burn. She cannot spend more than 1 point from her buffer in
this way for a single wild talent. Points spent from the internal buffer don't activate elemental
overflow or add to its effects. Similarly, this buffer can be used to exceed the limit on the number
of points of burn the kineticist can accept in a single turn.

#### Expanded Element (Su) {#expanded-element}

At 7th level, a kineticist learns to use another element or expands her understanding of her own
element. She can choose any element, including her primary element. She gains one of that element's
simple blast wild talents that she does not already possess, if any. She also gains all composite
blast wild talents whose prerequisites she meets, as well as the basic wild talent of her chosen
expanded element (for instance, basic aerokinesis if she chooses air). See Composite Blasts on page
15 for additional rules for and descriptions of composite blasts. She doesn't gain the defense wild
talent of the expanded element.

If the kineticist's expanded element is different from her primary element, she treats her
kineticist level as 4 levels lower for the purpose of determining which wild talents she can learn
from her expanded element.

If the kineticist chooses to expand her understanding of an element she already has, she gains an
additional utility wild talent or infusion of her choice from that element, as if from her infusion
or wild talent class feature, as appropriate.

At 15th level, the kineticist can either select a new element or expand her understanding of her
original element. She can't select the same element she selected at 7th level unless it is her
primary element. She gains all the benefits from her new expanded element as listed above. However,
if the kineticist selected her primary element as her expanded element at both 7th and 15th levels,
her mastery of that element increases. For wild talents of her element, the kineticist gains a +1
bonus on attack rolls and damage rolls, as well as to caster level and DCs.

#### Supercharge (Su) {#supercharge}

At 11th level, when using gather power as a move action, a kineticist can reduce the total burn cost
of a single wild talent by 2 points instead of 1. When using gather power for 1 full round, she can
reduce the burn cost of a single wild talent by 3 points instead of 2.

#### Composite Specialization (Su) {#composite-specialization}

At 16th level, a kineticist becomes more adept at creating composite blasts. She reduces the burn
cost of all composite blasts by 1 point. This can't reduce the cost of a composite blast below 0
points.

#### Metakinetic Master (Su) {#metakinetic-master}

At 19th level, a kineticist chooses one type of metakinesis, such as empower or quicken. She reduces
the burn cost of that metakinesis by 1 point (to a minimum of 0 points).

#### Omnikinesis (Su) {#omnikinesis}

At 20th level, a kineticist transcends the distinction between the different elements and can bend
all creation to her will. By accepting 1 point of burn (in addition to any burn requirement of the
kinetic blast she chooses), she can use any blast wild talent she doesn't know. By accepting 1 point
of burn as a standard action, she can change any of her wild talents into any other wild talent of
the same category (such as simple blasts or defense) for 24 hours, ignoring any elemental
requirements or restrictions (but not any other requirements or restrictions).

### Elements {#kineticist-elements}

A kineticist can choose from among the following elements. Infusion wild talents are marked with a
dagger (†); all other wild talents listed below are utility wild talents.

::: entry-link
target = "ref/ability/elements"
title = "Kineticist Elements"
:::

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

**Unbridled Power (Su)**

At 20th level, the kineticist wields her chosen element like a knife, cutting through all
opposition. The kineticist chooses one blast. Her damage with that blast increases by 2d6+2 (for
physical blasts) or by 2d6 (for energy blasts), and the blast ignores the first 10 points of
[damage reduction](ref/rule/damage-reduction) or energy resistance that the target has.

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

**Aquakineticist**

**Class:** kineticist

**Modifies or Replaces:** Elemental Focus; Kinetic Blast; Expanded Element; Basic Hydrokinesis; 2nd,
6th-level Utility Wild Talent; Elemental Defense

**Description:** While all hydrokineticists have the ability to control water, aquakineticists'
powers are tied to their determination to explore the world beneath the waves.

**Arakineticist**

**Class:** kineticist

**Modifies or Replaces:** 4th, 6th, 8th, and 13th-level Utility Wild Talents; Elemental Focus

**Description:** Those of strong will who live under a dark curse long enough might learn to control
and channel the corrupt energy afflicting them.

**Blightburner**

**Class:** kineticist

**Modifies or Replaces:** Elemental Focus; Basic Geokinesis; 2nd-level Utility Wild Talent;
Elemental Overflow; Flesh of Stone; Gather Power; Internal Buffer

**Description:** Darklands geokineticists sometimes exhibit supernatural powers associated with
blightburn crystals. Blightburner kineticists harness this radioactivity in pyrotechnic displays, an
unusual feat for those connected to the element of earth.

**Blighted Defiler**

**Class:** kineticist

**Modifies or Replaces:** Alignment; Gather Power; Key Ability Score; Elemental Overflow; Internal
Buffer; Elemental Defense; Omnikinesis

**Description:** A few kineticists have developed the ability to steal the life force from the
surrounding land in order to infuse themselves with unnatural strength beyond their bodies' normal
capabilities.

**Blood Kineticist**

**Class:** kineticist

**Modifies or Replaces:** Elemental Focus; 1st, 5th, 9th, and 11th-level Infusions; 6th and
8th-level Utility Wild Talent; Expanded Element; Omnikinesis

**Description:** To a blood kineticist, the water in a creature's blood is just like any other sort,
and she uses that knowledge to brutal ends.

**Cinderlands Adept**

**Class:** kineticist

**Modifies or Replaces:** Class Skills; Elemental Focus; Expanded Element; Gather Power; 1st-level
Infusion; 4th, 8th, 12th-level Utility Wild Talent

**Description:** These kineticists are skilled riders, able to wield both weapons and fire with
deadly skill.

**Dark Elementalist**

**Class:** kineticist

**Modifies or Replaces:** Alignment; Key Ability Score; Class Skills; Burn; Elemental Overflow;
Internal Buffer; Saving Throws

**Description:** Dark elementalists are loathe to suffer the consequences of channeling their power
and study the darkest esoteric energies of the planes to use souls to fuel their occult might.

**Elemental Annihilator**

**Class:** kineticist

**Modifies or Replaces:** 1st, 3rd, 5th, and 9th-level Infusions; all utility wild talents;
Omnikinesis

**Description:** For some kineticists, nothing in life is as sweet as destruction and pain.
Elemental annihilators pursue only uses of their powers that harm others.

**Elemental Ascetic**

**Class:** kineticist

**Modifies or Replaces:** Kinetic Blast; Elemental Overflow; Wild Talents; Elemental Defense; 5th,
9th, 13th-level Infusions

**Description:** Combining the elemental powers of a kineticist with the rigid physical discipline
of a monk, an elemental ascetic channels his powers through his body to enhance himself in combat.

**Elemental Purist**

**Class:** kineticist

**Modifies or Replaces:** Internal Buffer; Expanded Elements; 11th, 19th-level Infusion; Omnikinesis

**Description:** An elemental purist spurns all elements that are not her own, for utter devotion
can allow one to accomplish even seemingly impossible heroics.

**Elysiokineticist**

**Class:** kineticist

**Modifies or Replaces:** Alignment; Elemental Focus; Class Skills; Expanded Element; Basic
Phytokinesis, 1st-level Infusion; Flesh of Wood

**Description:** Similar to how phytokineticists draw their power from the First World,
elysiokineticists trace their abilities to the riotous wilderness of the plane known as Elysium

**Ioun Kineticist**

**Class:** kineticist

**Modifies or Replaces:** Elemental Focus; Basic Telekinesis; Internal Buffer; Elemental Overflow;
Expanded Element

**Description:** Some aetherkineticists dedicate themselves to unlocking ioun stones' cosmic secrets
and seemingly limitless potential.

**Kinetic Chirurgeon**

**Class:** kineticist

**Modifies or Replaces:** Elemental Focus; Infusions; Metakinesis; Infusion Specialization; Internal
Buffer

**Description:** While any hydrokineticist or telekineticist can learn the rudiments of healing,
some kineticists are virtuosos of the curative arts.

**Kinetic Knight**

**Class:** kineticist

**Modifies or Replaces:** Class Skills; Kinetic Blast; Infusions; Elemental Defense; Metakinesis;
Metakinetic Master; 3rd-level Infusion; Supercharge

**Description:** A kinetic knight dons armor and wields a blade of elemental energy.

**Leshykineticist**

**Class:** kineticist

**Modifies or Replaces:** Element; Expanded Element; 6th, 10th-level Utility Wild Talents; Maximize
Metakinesis; Basic Phytokinesis; Internal Buffer; Omnikinesis

**Description:** (Vine Leshy only) Of all those who pursue the path of a kineticist, only
leshykineticists are both made of plant matter and born of nature spirits. These curious creatures
wield ancient powers unknown to any other kineticists.

**Overwhelming Soul**

**Class:** kineticist

**Modifies or Replaces:** Class Skills; Wild Talents; Burn; Internal Buffer; Elemental Overflow

**Description:** Some kineticists have such a powerful personality that they can seize control of
their element with their minds alone, without endangering their bodies.

**Psammokinetic**

**Class:** kineticist

**Modifies or Replaces:** Alignment; Elemental Focus, Elemental Overflow; Expanded Element

**Description:** Psammokinetics are ascetic kineticists who consider the harsh nature of the burning
deserts of Osirion to be a tempering fire that can purify all their imperfections.

**Psychokineticist**

**Class:** kineticist

**Modifies or Replaces:** Key Ability Score; Class Skills; Burn; Elemental Overflow

**Description:** Psychokineticists channel elemental power through their minds rather than their
bodies and while this energy ravages their minds, it unleashes power locked in their ruptured
emotions.

**Terrakineticist**

**Class:** kineticist

**Modifies or Replaces:** Elemental Focus; Kinetic Blast; Elemental Defense; Expanded Element;
Omnikinesis

**Description:** Terrakineticists have a stunted ability that allows them to access the Elemental
Planes, but they've learned how to turn this limited talent into an incredible strength by tapping
into the ambient elemental nature of the land surrounding them.

### Archetypes by Feature

|Archetype|Alignment|Burn|Class Skills|Elemental Defense|Elemental Focus|Elemental Overflow|Expanded Element|Gather Power|Infusions|1st-level Infusion|3rd-level Infusion|5th-level Infusion|9th-level Infusion|11th-level Infusion|13th-level Infusion|19th-level Infusion|Infusion Specialization|Internal Buffer|Key Ability Score|Kinetic Blast|Metakinesis|Metakinetic Master|Omnikinesis|Saving Throws|Supercharge|Wild Talents|Utility Wild Talents|2nd-level Utility Wild Talent|4th-level Utility Wild Talent|6th-level Utility Wild Talent|8th-level Utility Wild Talent|10th-level Utility Wild Talent|12th-level Utility Wild Talent|13th-level Utility Wild Talent|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|[Aquakineticist](ref/arc-kineticist/aquakinetcist)||||X|X||X|||||||||||||X||||||||X||X|||||
|[Arakineticist](ref/arc-kineticist/arakineticist)|||||X||||||||||||||||||||||||X|X|X|||X|
|[Blightburner](ref/arc-kineticist/blightburner)||||X|X|X||X||||||||||X||||||||||X|||||||
|[Blighted Defiler](ref/arc-kineticist/blighted-defiler)|X|||X||X||X||||||||||X|X||||X||||||||||||
|[Blood Kineticist](ref/arc-kineticist/blood-kineticist)|||||X||X|||X||X|X|X|||||||||X|||||||X|X||||
|[Cinderlands Adept](ref/arc-kineticist/cinderlands-adept)|||X||X||X|X||X|||||||||||||||||||X||X||X||
|[Dark Elementalist](ref/arc-kineticist/dark-elementalist)|X|X|X|||X||||||||||||X|X|||||X|||||||||||
|[Elemental Annihilator](ref/arc-kineticist/elemental-annihilator)||||||||||X|X|X|X||||||||||X||||X||||||||
|[Elemental Ascetic](ref/arc-kineticist/elemental-ascetic)||||X||X||||||X|X||X|||||X||||||X|||||||||
|[Elemental Purist](ref/arc-kineticist/elemental-purist)|||||||X|||||||X||X||X|||||X||||||||||||
|[Elysiokineticist](ref/arc-kineticist/elysiokineticist)|X||X|X|X||X|||X|||||||||||||||||||||||||
|[Ioun Kineticist](ref/arc-kineticist/ioun-kineticist)|||||X|X|X|||||||||||X|||||||||||||||||
|[Kinetic Chirurgeon](ref/arc-kineticist/kinetic-chirurgeon)|||||X||||X||||||||X|X|||X||||||||||||||
|[Kinetic Knight](ref/arc-kineticist/kinetic-knight)|||X|X|||||X||X|||||||||X|X|X|||X||||||||||
|[Leshykineticist](ref/arc-kineticist/leshykineticist)|||||X||X|||||||||||X|||X||X|||||||X||X|||
|[Overwhelming Soul](ref/arc-kineticist/overwhelming-soul)||X|X|||X||||||||||||X||||||||X|||||||||
|[Psammokinetic](ref/arc-kineticist/psammokinetic)|X||||X|X|X||||||||||||||||||||||||||||
|[Psychokineticist](ref/arc-kineticist/psychokineticist)||X|X|||X|||||||||||||X||||||||||||||||
|[Terrakineticist](ref/arc-kineticist/terrakineticist)||||X|X||X|||||||||||||X|||X||||||||||||

### Favored Class Bonuses

_The favored class options for kineticist are listed on the
[separate class options page](ref/carried/advanced-race-guide/rules/core-races/alternate-racial-rules#favored-class-options)._
