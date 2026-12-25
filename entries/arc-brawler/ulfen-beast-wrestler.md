+++
id = "ref/arc-brawler/ulfen-beast-wrestler"
kind = "archetype"
title = "Ulfen Beast-Wrestler"
aon = "ArchetypeDisplay.aspx?FixedName=Brawler%20Ulfen%20Beast-Wrestler"
source_ids = ["advanced-class-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ulfen_beast_wrestler", path = "json/archetypes_brawler.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/brawler" },
]
access = [
  { name = "Ulfen", strength = "common" },
]
[[sources]]
publication = "advanced-class-origins"
page = "10"

[fields]
kind = "archetype"
features = [
  { anchor = "beast-training", level = 3 },
  { anchor = "beast-defenses", level = 4 },
]
trades = [
  { replaces = "Maneuver training", feature = "maneuver-training", by = ["beast-training"] },
  { replaces = "AC bonus", feature = "ac-bonus", by = ["beast-defenses"] },
]
+++

For these mighty grapplers, wrestling normal opponents has lost its challenge—they seek greater
targets for glory. Ulfen beast-wrestlers challenge trolls to unarmed combat, and the greatest seek
out the great linnorm their lands are known for and wrestle these primeval dragons into submission.

## Beast Training (Ex) {#beast-training}

At 3rd level, an Ulfen beast-wrestler selects a creature type from the Ranger
[Favored Enemies](ref/ability/favored-enemy) table. The only humanoid subtype the beast-wrestler can
select is giant. She gains a +2 bonus on combat maneuver checks and to her CMD against creatures of
the type she selected.

At 7th, 11th, 15th, and 19th levels, the Ulfen beast-wrestler can select an additional type of
creature. In addition, at each such interval the bonuses against any one type of creature she's
chosen (including the one just selected, if so desired) increase by 2. If a specific creature falls
into more than one category, the beast-wrestler's bonuses don't stack; she simply uses whichever
bonus is higher. This ability replaces maneuver training.

## Beast Defenses (Ex) {#beast-defenses}

At 4th level, when facing enemies she selected with beast training, the beast-wrestler gains a bonus
to AC equal to 1/2 her beast training bonus against that creature. This ability replaces AC bonus.
