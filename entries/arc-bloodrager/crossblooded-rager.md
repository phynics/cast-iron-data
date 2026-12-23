+++
id = "ref/arc-bloodrager/crossblooded-rager"
kind = "archetype"
title = "Crossblooded Rager"
aon = "ArchetypeDisplay.aspx?FixedName=Bloodrager%20Crossblooded%20Rager"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "crossblooded_rager", path = "json/archetypes_bloodrager.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/bloodrager" },
]
[[sources]]
publication = "advanced-class-guide"
page = "83"

[fields]
kind = "archetype"
features = [
  { anchor = "bloodline-powers", level = 1 },
  { anchor = "drawbacks" },
]
trades = [
  { alters = "Bonus feats", feature = "bloodline", power = "bloodline feat" },
  { alters = "Bonus spells", feature = "bloodline", power = "bloodline spell" },
  { alters = "Bloodline powers", feature = "bloodline", power = "bloodline power", by = ["bloodline-powers"] },
  { alters = "Bloodrage", feature = "bloodrage", by = ["drawbacks"] },
  { alters = "Greater bloodrage", feature = "greater-bloodrage", by = ["drawbacks"] },
  { alters = "Mighty bloodrage", feature = "mighty-bloodrage", by = ["drawbacks"] },
]
+++

While most bloodragers manifest only one bloodline, there are some that, through some quirk of
heredity or the conjunction of other powers, manifest two. This combination of two distinct
bloodlines can create a versatile and powerful rager who stands out among the horde.

A crossblooded rager selects two different bloodlines. He gains access to the feats, bonus spells,
and some of the powers of both bloodlines he is descended from, but at the cost of reducing mental
clarity (see Drawbacks below). If the crossblooded rager already has a bloodline from another class,
one of the chosen bloodlines must be that bloodline.

## Bonus Feats {#bonus-feats}

A crossblooded rager combines the bonus feat lists from both of his bloodlines and can select his
bloodline bonus feats from this combined list.

## Bonus Spells {#bonus-spells}

A crossblooded rager can select his bonus spells from either of his bloodlines. He can also learn a
lower-level bonus spell he did not choose in place of the higher-level bonus spell he would normally
gain. Lower-level bonus spells learned in this manner are always the spell level that they would be
if the crossblooded rager had learned them with the appropriate bonus spell.

For example: A 7th-level [aberrant](ref/blrgbloodline/aberrant)/[abyssal](ref/blrgbloodline/abyssal)
crossblooded rager has the choice of learning _[enlarge person](ref/spell/enlarge-person)_ or
_[ray of enfeeblement](ref/spell/ray-of-enfeeblement)_ as his bloodline bonus spell. If he selected
_ray of enfeeblement_ as his 7th-level bonus spell, at 10th level he could use his new bonus spell
to learn _enlarge person_ instead of _[bull's strength](ref/spell/bulls-strength)_ or
_[see invisibility](ref/spell/see-invisibility)_, and he would add it to his list of 1st-level
spells known (just as if he had learned it as his 7th-level bonus spell).

## Bloodline Powers {#bloodline-powers}

At 1st, 4th, 8th, 12th, 16th, and 20th levels, a crossblooded rager gains one of the two new
bloodline powers available to him at that level. He can instead select a lower-level bloodline power
he did not choose in place of one of these high-level powers.

## Drawbacks {#drawbacks}

The furious mix of arcane power inside a crossblooded rager forces him to constantly expend mental
effort to remain focused on his current situation and needs. This leaves him with less mental
resolve available to deal with external threats. A crossblooded rager takes a -2 penalty to all Will
saving throws at all times, and does not gain the +2 morale bonus on Will saving throws while
bloodraging—though he does gain a +1 morale bonus Will saving throws when he gains the greater
bloodrage class feature, which increases to a +2 morale bonus on saving throws upon gaining the
mighty bloodrage class feature.
