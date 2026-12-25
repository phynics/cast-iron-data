+++
id = "ref/arc-magus/eldritch-scion"
kind = "archetype"
title = "Eldritch Scion"
aon = "ArchetypeDisplay.aspx?FixedName=Magus%20Eldritch%20Scion"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "eldritch_scion", path = "json/archetypes_magus.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/magus" },
]
[[sources]]
publication = "advanced-class-guide"
page = "104"

[fields]
kind = "archetype"
features = [
  { anchor = "spells" },
  { anchor = "bloodline" },
  { anchor = "eldritch-pool", level = 1 },
  { anchor = "spell-combat", level = 1 },
  { anchor = "improved-spell-combat", level = 14 },
  { anchor = "greater-spell-combat", level = 18 },
]
trades = [
  { replaces = "Spells", feature = "spells", by = ["spells"] },
  { replaces = "Spell recall", feature = "spell-recall", by = ["bloodline"] },
  { replaces = "Arcane pool", feature = "arcane-pool", by = ["eldritch-pool"] },
  { replaces = "Knowledge pool", feature = "knowledge-pool" },
  { alters = "Spell combat", feature = "spell-combat", by = ["spell-combat"] },
  { alters = "Improved spell combat", feature = "improved-spell-combat", by = ["improved-spell-combat"] },
  { alters = "Greater spell combat", feature = "greater-spell-combat", by = ["greater-spell-combat"] },
]
+++

Unlike typical magi, eldritch scions do not study tomes of magic or spend time learning to combine
martial and magical skills. Rather, eldritch scions find that their spells and abilities come to
them instinctively.

## Spells {#spells}

An eldritch scion casts arcane spells drawn from the magus spell list. He can cast any spell he
knows without preparing it ahead of time. To learn or cast a spell, an eldritch scion must have a
Charisma score equal to at least 10 + the spell's level. The DC for a saving throw against an
eldritch scion's spell is 10 + the spell's level + the eldritch scion's Charisma modifier. An
eldritch scion can cast only a certain number of spells of each spell level per day. His base daily
spell allotment is the same as a [bard](ref/class/bard) of the same level. In addition, he receives
[bonus spells per day](ref/rule/determine-bonuses) if he has a high Charisma score.

An eldritch scion's selection of spells is limited. He has the same number of spells known as a bard
of the same level, and can choose new spells to replace old ones at 5th level and every 3 class
levels after that, just as a bard does. See the bard (_Core Rulebook_ 35) for more information on
swapping spells known. This replaces the magus's spells class feature.

## Bloodline {#bloodline}

An eldritch scion gains a [bloodrager bloodline](ref/ability/bloodrager-bloodlines). The bloodline
is selected at 1st level, and this choice cannot be changed. An eldritch scion's effective
bloodrager level for his bloodline abilities is equal to his eldritch scion level. He does not gain
any bonus feats, and he gains bonus spells from his bloodline at different levels (see the bonus
spell class feature below). To use any ability that normally functions when in a bloodrage, an
eldritch scion must spend a point from his eldritch pool (see below).

If an eldritch scion takes levels in another class that grant a bloodline, the bloodlines must be
the same type, even if that means that the bloodline of one of the classes must change. Subject to
GM discretion, an eldritch scion can change his former bloodline to make them conform.

This ability replaces spell recall.

## Eldritch Pool (Su) {#eldritch-pool}

An eldritch scion gains an eldritch pool of personal magical energy, equal to 1/2 his magus level
(minimum 1) + his Charisma modifier. As a swift action, he can spend a point of eldritch energy to
enter a state of mystical focus for 2 rounds. This allows him to use abilities from his bloodrager
bloodline as though he were in a bloodrage, though he gains none of the other benefits or drawbacks
of bloodraging. At 4th level, an eldritch scion can also use his eldritch pool as an arcane pool,
gaining all the benefits listed with the magus's arcane pool class feature.

Additionally, any magus's class feature or spell from the magus spell list that normally uses a
calculation based on Intelligence is instead based on Charisma for an eldritch scion. For example,
an eldritch scion with the [arcane accuracy](ref/arcana/arcane-accuracy) magus arcana grants himself
an insight bonus on attacks equal to his Charisma bonus, not his Intelligence bonus. This has no
effect on the eldritch scion's skills or skill points. This ability replaces arcane pool, and
abilities that modify arcane pool also modify eldritch pool.

## Spell Combat (Ex) {#spell-combat}

An eldritch scion can only use spell combat while in a state of mystic focus (see eldritch pool,
above). At 8th level, an eldritch scion can use spell combat at any time. This ability alters spell
combat.

## Bonus Spells {#bonus-spells}

At 7th level, an eldritch scion gains the bonus spell from his bloodrager bloodline that is normally
gained at 10th level. He gains the next three bonus spells from his bloodline at 9th, 11th, and 13th
levels, respectively. This ability replaces knowledge pool.

## Improved Spell Combat (Ex) {#improved-spell-combat}

At 14th level, an eldritch scion gains the improved spell combat class feature. This ability alters
improved spell combat.

## Greater Spell Combat (Ex) {#greater-spell-combat}

At 18th level, an eldritch scion gains the greater spell combat class feature. This ability alters
greater spell combat.
