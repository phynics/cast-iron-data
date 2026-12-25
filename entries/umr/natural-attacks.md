+++
id = "ref/umr/natural-attacks"
kind = "rule"
title = "Natural Attacks"
source_ids = ["bestiary-5", "bestiary-6", "bestiary", "bestiary-2", "bestiary-3", "bestiary-4"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "natural_attacks", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "296"
[[sources]]
publication = "bestiary-6"
page = "295, 297"
[[sources]]
publication = "bestiary"
page = "301, 302"
[[sources]]
publication = "bestiary-2"
page = "299"
[[sources]]
publication = "bestiary-3"
page = "297"
[[sources]]
publication = "bestiary-4"
page = "296, 297"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Primary: full BAB and Str; secondary: -5, half Str. A sole natural attack adds 1-1/2 Str.", written = true }
+++

Most creatures have natural attacks (attacks made without a weapon). These attacks can be primary or
secondary attacks. Primary attacks are made using the creature's full base attack bonus and add the
creature's full Strength bonus to damage rolls. Secondary attacks are made using the creature's base
attack bonus - 5 and add only 1/2 the creature's Strength bonus to damage rolls. If a creature has
only one natural attack, it is always made using the creature's full base attack bonus and adds
1-1/2 times the creature's Strength bonus to damage rolls. This increase does not apply if the
creature has multiple attacks but takes only one. If a creature has only one type of attack, but has
multiple attacks per round, that attack is treated as a primary attack, regardless of its type.
Table 3-1 lists some of the most common types of natural attacks and their classifications.

Some creatures treat one or more of their attacks differently, such as dragons, which always add
1-1/2 times their Strength bonus to damage rolls with their bite attack. These exceptions are noted
in the creature's description.

Creatures with natural attacks and attacks made with weapons can use both as part of a full attack
action (although a creature must forgo one natural attack, be it a claw, slam, or tentacle attack,
for each weapon clutched in a limb that would otherwise make a natural attack). Such creatures
attack with their weapons normally but treat all of their natural attacks as secondary attacks
during that attack, regardless of their type.

The Damage Type column refers to the sort of damage that the natural attack typically deals:
bludgeoning (B), slashing (S), or piercing (P). Some attacks deal damage of more than one type,
depending on the creature. In such cases, all the damage is considered to be of all listed types for
the purpose of overcoming [damage reduction](ref/rule/damage-reduction).

Some fey, humanoids, monstrous humanoids, and outsiders do not have natural attacks. These creatures
can make unarmed strikes, but treat them as weapons for the purpose of determining attack bonuses,
and they must use the two-weapon fighting rules when making attacks with both hands.

See Table 3-1 for typical damage values for natural attacks by creature size.

### Table 3-1: Base Damage of Natural Attacks by Size

_(Individual creatures vary from values below as appropriate.)_

|Natural Attack|Fine|Diminutive|Tiny|Small|Medium|Large|Huge|Gargantuan|Colossal|Damage Type|Attack Type|
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|Bite|1|1d2|1d3|1d4|1d6|1d8|2d6|2d8|4d6|B+S+P|Primary|
|Claw|-|1|1d2|1d3|1d4|1d6|1d8|2d6|2d8|B+S|Primary|
|Gore|1|1d2|1d3|1d4|1d6|1d8|2d6|2d8|4d6|P|Primary|
|Hoof, Tentacle, Wing|-|1|1d2|1d3|1d4|1d6|1d8|2d6|2d8|B|Secondary|
|Pincers, Tail Slap|1|1d2|1d3|1d4|1d6|1d8|2d6|2d8|4d6|B|Secondary|
|Slam|-|1|1d2|1d3|1d4|1d6|1d8|2d6|2d8|B|Primary|
|Sting|-|1|1d2|1d3|1d4|1d6|1d8|2d6|2d8|P|Primary|
|Talons|-|1|1d2|1d3|1d4|1d6|1d8|2d6|2d8|S|Primary|
|Other|-|1|1d2|1d3|1d4|1d6|1d8|2d6|2d8|B, P, or S|Secondary|

**Format:** bite +5 (1d6+1), 2 claws +5 (1d4+2), 4 tentacles +0 (1d4+1)

**Location:** Melee and Ranged
