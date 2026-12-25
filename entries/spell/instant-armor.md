+++
id = "ref/spell/instant-armor"
kind = "spell"
title = "Instant Armor"
aon = "SpellDisplay.aspx?ItemName=Instant%20Armor"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "instant_armor", path = "json/spells14.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "229"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["force"]
levels = [
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Summon armor temporarily replacing your current attire.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Cleric, Oracle, Paladin, Psychic, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
Subschool: creation
Descriptors: force
:::

You instantly wrap your body in a suit of armor made from opaque force. At your option, the armor
can be decorated with your religion's holy symbol in a prominent place, such as upon the breastplate
or helm. While it exists, this armor replaces any garments or other sort of armor worn, magical as
well as mundane. You lose access to, and all benefits from, armor replaced by this spell until the
spell ends and the instant armor disappears.

Instant armor acts in all ways as armor typical of its type (armor bonus, maximum Dexterity bonus,
arcane spell failure chance, and so on). Since instant armor is made of force, incorporeal creatures
can't bypass it the way they do normal armor. The sort of armor you can create with this spell
depends on your caster level.

|Caster Level|Armor Created|
| --- | --- |
|5th or lower|chainmail|
|6th-8th|banded mail|
|9th-11th|half-plate|
|12th or higher|full plate|

If you choose to create lesser armor than your level allows you gain a +1 magical enhancement bonus
to the armor you do create for every type of armor you pass over. For instance, if you have the
capacity to create full plate instant armor you could instead choose to create +1 half-plate, +2
banded mail, or +3 chainmail. You cannot replace these bonuses with armor special properties.
