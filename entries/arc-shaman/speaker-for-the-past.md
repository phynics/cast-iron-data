+++
id = "ref/arc-shaman/speaker-for-the-past"
kind = "archetype"
title = "Speaker for the Past"
aon = "ArchetypeDisplay.aspx?FixedName=Shaman%20Speaker%20for%20the%20Past"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "speaker_for_the_past", path = "json/archetypes_shaman.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/shaman" },
]
[[sources]]
publication = "advanced-class-guide"
page = "111"

[fields]
kind = "archetype"
features = [
  { anchor = "mysteries-of-the-past" },
  { anchor = "revelations-of-the-past", level = 4 },
]
trades = [
  { alters = "Class skills", feature = "class-skills", by = ["mysteries-of-the-past"] },
  { replaces = "Familiar", feature = "spirit-animal", by = ["mysteries-of-the-past"] },
  { replaces = "Wandering spirit", feature = "wandering-spirit", by = ["revelations-of-the-past"] },
  { replaces = "wandering hex", feature = "wandering-hex", by = ["revelations-of-the-past"] },
  { alters = "Spell list", feature = "spells", power = "spell list", by = ["mysteries-of-the-past"] },
]
+++

A speaker for the past is a shaman who specifically serves as the voice for spirits from her
people's history. A speaker for the past is often an advocate of the ancestors of a specific group,
the voice of experience, and a powerful resource that allows the past to aid the present.

## Mysteries of the Past {#mysteries-of-the-past}

A speaker for the past gains Linguistics, Knowledge (history), Knowledge (local), Perception, and
Use Magic Device as class skills. She also adds the spells from the [ancestor](ref/mystery/ancestor)
and [time](ref/mystery/time) oracle mysteries to her class spell list (as the cleric level for those
spells).

This ability replaces the shaman's familiar. The speaker for the past must choose a time when she
must spend 1 hour each day in quiet contemplation to regain her daily allotment of spells, but does
not need to commune with a familiar during this time. Because she has no familiar, she does not gain
a spirit familiar feature from any spirit she bonds with.

## Revelations of the Past {#revelations-of-the-past}

At 4th, 6th, 12th, 14th, and 20th levels, the speaker for the past can select a revelation from the
ancestor or time mysteries. She uses her shaman level as her oracle level for these revelations, and
uses her Wisdom modifier in place of her Charisma modifier for the purposes of the revelation. This
ability replaces wandering spirit and wandering hex.
