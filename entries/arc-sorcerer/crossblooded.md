+++
id = "ref/arc-sorcerer/crossblooded"
kind = "archetype"
title = "Crossblooded"
aon = "ArchetypeDisplay.aspx?FixedName=Sorcerer%20Crossblooded"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "crossblooded", path = "json/archetypes_sorcerer.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/sorcerer" },
]
[[sources]]
publication = "ultimate-magic"
page = "69"

[fields]
kind = "archetype"
features = [
  { anchor = "class-skill" },
  { anchor = "bonus-feat" },
  { anchor = "bloodline-arcana" },
  { anchor = "bloodline-powers", level = 1 },
  { anchor = "drawbacks" },
]
trades = [
  { alters = "Class skill", feature = "bloodline", power = "class skill", by = ["class-skill"] },
  { alters = "Bonus spells", feature = "bloodline", power = "bloodline spell" },
  { alters = "Bonus feat", feature = "bloodline", power = "bloodline feat", by = ["bonus-feat"] },
  { alters = "Bloodline arcana", feature = "bloodline", power = "bloodline arcana", by = ["bloodline-arcana"] },
  { alters = "Bloodline powers", feature = "bloodline", power = "bloodline power", by = ["bloodline-powers"] },
  { alters = "Spells known", feature = "spells", by = ["drawbacks"] },
]
+++

A crossblooded bloodline combines the powers of two distinct heritages. In most cases, sorcerers
with this bloodline are the offspring of two sorcerers from different ancestries, but occasionally a
crossblooded sorcerer arises from the conjunction of other powers. A draconic sorcerer who is also
the culmination of a great destiny, an abyssal sorcerer from a family that dealt with devils, and an
arcane sorcerer raised from birth by fey are all possible sources for crossblooded bloodlines.

A crossblooded sorcerer selects two different bloodlines. The sorcerer may gain access to the
skills, feats, and some of the powers of both bloodlines she is descended from, but at the cost of
reduced mental clarity and choice (see Drawbacks).

## Class Skill {#class-skill}

A crossblooded sorcerer receives the bonus class skill from both of her bloodlines. If these are the
same skill, this does not grant any additional benefit.

## Bonus Spells {#bonus-spells}

A crossblooded sorcerer may select her bonus spells from either of her bloodlines. The sorcerer also
has the choice to learn a lower-level bonus spell she did not choose in place of the higher-level
bonus spell she would normally gain. Lower-level bonus spells learned this way always use the spell
level that they would be if the sorcerer had learned them with the appropriate bonus spell.

_Example_: A 3rd-level [aberrant](ref/sorcbloodline/aberrant)/[abyssal](ref/sorcbloodline/abyssal)
crossblooded sorcerer has the choice of learning _[cause fear](ref/spell/cause-fear)_ or
_[enlarge person](ref/spell/enlarge-person)_ as her bloodline bonus spell. If she selected
_[cause fear](ref/spell/cause-fear)_ as her 3rd-level bonus spell, at 5th level she could use her
new bonus spell to learn _[enlarge person](ref/spell/enlarge-person)_ instead of
_[bull's strength](ref/spell/bulls-strength)_ or _[see invisibility](ref/spell/see-invisibility)_,
and she would add it to her list of 1st-level spells known (just as if she had learned it as her
3rd-level bonus spell).

## Bonus Feat {#bonus-feat}

A crossblooded sorcerer combines the bonus feat lists from both of her bloodlines and may select her
bloodline bonus feats from this combined list.

## Bloodline Arcana {#bloodline-arcana}

A crossblooded sorcerer gains the bloodline arcana of both her bloodlines.

## Bloodline Powers {#bloodline-powers}

At 1st, 3rd, 9th, 15th, and 20th levels, a crossblooded sorcerer gains one of the two new bloodline
powers available to her at that level. She may instead select a lower-level bloodline power she did
not choose in place of one of these higher-level powers.

## Drawbacks {#drawbacks}

A crossblooded sorcerer has one fewer spell known at each spell level (including cantrips) than is
presented on Table 3-15: Sorcerer Spells Known on page 73 of the _Core Rulebook_. Furthermore, the
conflicting urges created by the divergent nature of the crossblooded sorcerer's dual heritage
forces her to constantly take some mental effort just to remain focused on her current situation and
needs. This leaves her with less mental resolve to deal with external threats. A crossblooded
sorcerer always takes a -2 penalty on Will saves.
