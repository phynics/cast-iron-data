+++
id = "ref/rule/siege-engine-rules"
kind = "rule"
title = "Siege Engine Rules"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "siege_engine_rules", path = "json/rules_rulesets02.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "158"

[fields]
kind = "none"
+++

All siege engines are at least size Large devices and often much larger. Unless stated otherwise in
an individual siege engine description, all siege engines use the following rules.

**Proficiency:** Siege engines are exotic weapons. A creature with the
[Siege Engineer](ref/feat/siege-engineer) feat is proficient with all siege engines, including siege
firearms. A creature that is proficient in firearms is also proficient in siege firearms, but not
other siege engines.

**Crew:** The sheer size of a siege engine often necessitates a crew for its use. One person of that
crew is the crew leader. Usually the crew leader targets or controls the movement of a siege engine;
sometimes the crew leader does both. Often the crew leader is required to take actions and make
specific checks in order for a siege engine to function. The rest of the crew members are required
to spend actions and make checks in order for a siege engine to function.

The number of members in a crew assumes Medium creatures. A ram can be crewed by Small creatures,
but it takes double the crew to do the same job. If Large or larger creatures serve as crew members,
each Large creature counts as four crew members, a Huge creature counts as eight Medium creatures, a
Gargantuan creature counts as 16 Medium creatures, and a Colossal creature counts as 20 Medium
creatures.

**Magical and Masterwork Siege Engines:** Siege engines can be masterwork, increasing their Craft DC
by 5 and costing an additional 300 gp. A masterwork siege engine can be enchanted at twice the cost
for a normal magical weapon. The enhancement bonus of a siege engine applies on attack rolls and
targeting checks (in the case of indirect ranged siege engines), and in the case of magical siege
engines, the enhancement bonus also applies on damage rolls.

**Defense and Hit Points:** All siege engines are objects. A siege engine has a Dexterity of 0 (-5
penalty) and a further penalty based on its size. Each type of siege engine has its own
[hardness](ref/rule/breaking-things#sec-smashing-an-object) and hit points. Siege engines can be
armored - treat the siege engine as a creature of its size to determine the cost of the armor.
Masterwork siege engine armor can be enchanted for twice the normal cost to enchant armor. Armored
siege engines have an armor bonus equal to that normally granted by the specific armor (shields have
no effect on a siege engine), a hardness and hit points equal to that of the armor, and bonus hit
points equal to the armor bonus × 5.

**Moving Siege Engines:** Siege engines have a speed. The speed of a siege engine is the distance it
can be moved if its full crew makes a move action to move it. Some siege engines have a speed of 0.
If this is the case, the engine must be dissembled before movement is possible, or else mounted on a
vehicle. Siege engines that are atop or mounted on vehicles move with those vehicles.

**Ranged Attacks:** Unlike normal ranged weapons, siege engines do not deal half damage when
attacking objects.

**Critical Hits:** When a direct-fire siege engine or a close assault siege engine scores a critical
hit, it confirms the critical and deals critical hit damage just like any other weapon. If an
indirect-fire ranged siege engine rolls a natural 20 on its targeting check, it can also score a
critical hit. The crew leader must reroll the targeting check to confirm the critical. If the
confirmation targeting check is successful, the attack is a critical hit, and the siege engine
multiplies its damage by its critical multiplier. Unlike normal attacks, siege engines attacks can
deal critical hit damage to objects. Siege engines do not gain the benefit of critical feats the
crew or the crew leader may have.

**Mishaps and Misfires:** Rolling a natural 1 on an attack roll or a targeting check made by an
indirect-fire ranged siege engine produces a mishap. Usually a mishap applies the broken condition.
A non-firearm siege engine with the broken condition takes a -2 penalty on attack rolls, targeting
checks, and damage rolls. It also moves at half its normal speed.

If the creature that serves as crew leader has the Siege Engineer feat, that creature does not
generate a mishap on a natural 1 when firing the siege engine.

Firearm siege weapons do not gain a mishap on a natural 1, but instead have a misfire value, like
other firearms do. An attack roll or targeting check that falls within the misfire range causes the
firearm siege engine to misfire. A misfire always misses, and applies the broken condition to the
siege engine firearm. A firearm siege weapon with the broken condition takes all of the penalties
and limitations that non-firearm siege engines do, and the misfire range of the firearm siege engine
is increased by 4. If the firearm siege engine already has the broken condition when it misfires, it
explodes. When a firearm siege engine explodes, it deals its damage to all creatures within a blast
range (those within the blast can attempt a DC 20 Reflex save for half damage). The normal misfire
range of a firearm siege engine and its blast range are given in the individual firearm siege engine
description. Crew leaders with the [Siege Engineer](ref/feat/siege-engineer) feat do not lower the
misfire value of firearm siege engines.

**Constructing and Repairing Siege Engines:** A siege engine is a complex device requiring a DC 20
Craft (siege engine) skill check to build or repair.

**Disabling Siege Engines:** A siege engine is considered a difficult device to disable, requiring
2d4 rounds of effort and a DC 20 Disable Device check to do so. When a siege engine is disabled, it
either doesn't work or is sabotaged and stops working 1d4 minutes after use. Fixing a disabled siege
engine requires a DC 20 Craft (siege engine), Disable Device, or Knowledge (engineering) check. It
takes 10 minutes to fix the device, and the check can be retried if the fix fails.

**Assembling Siege Engines:** Siege engines are broken down for transport and can be reassembled on
the battlefield, requiring the time and number of workers noted below. Each assembly worker must
make a DC 10 Craft (siege engine) check; if untrained, they may not take 10. Assembly can be
performed with at least half the required number of workers by doubling the time required. If fewer
than half are available, the weapon cannot be assembled.

### Table 3-11: Siege Engine Assembly

|Engine Size|Time Required|Workers Required|
| --- | --- | --- |
|Small|1 minute|1|
|Medium|10 minutes|2|
|Large|1 hour|4|
|Huge|2 hours|6|
|Gargantuan|4 hours|8|
|Colossal|8 hours|12|
