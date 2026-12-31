+++
id = "ref/arc-fighter/molthuni-defender"
kind = "archetype"
title = "Molthuni Defender"
aon = "ArchetypeDisplay.aspx?FixedName=Fighter%20Molthuni%20Defender"
source_ids = ["armor-masters-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "molthuni_defender", path = "json/archetypes_fighter.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/fighter" },
]
access = [
  { name = "Molthune", strength = "common" },
]
[[sources]]
publication = "armor-masters-handbook"
page = "6"

[fields]
kind = "archetype"
features = [
  { anchor = "armored-defense", level = 3 },
]
trades = [
  { replaces = "Armor training 1 through 4", feature = "armor-training", levels = [3, 7, 11, 15], by = ["armored-defense"] },
]
+++

The following archetypes represent members of seven such armor traditions that originate with
specific groups, but have since become common enough that characters can take them without being
members of the associated organizations.

Molthuni defenders occupy and protect contested territory in their war against Nirmathas. These
heavily armored soldiers don't train for maneuverability, but rather for immovability. Taking
advantage of their weighty armor, Molthuni defenders can hold back an onslaught of enemies intent on
breaking through their line. The majority of Molthuni defenders were laborers who joined the
military to gain citizenship, though a noteworthy minority are from stouter non-human races.

## Armored Defense (Ex) {#armored-defense}

At 3rd level, a Molthuni defender gains a bonus to his CMD against bull rush, dirty trick, drag,
grapple, overrun, reposition, and trip combat maneuver checks. This bonus also applies to the DC of
foes' Acrobatics checks to move through squares he threatens. This bonus is +1 when the Molthuni
defender is wearing medium armor, and +3 when he is wearing heavy armor. At 7th, 11th, and 15th
levels, these bonuses increase by 1.

In addition to this, the Molthuni defender is able to choose one of the following combat maneuvers:
bull rush, dirty trick, drag, grapple, overrun, reposition, or trip. When he is wearing medium or
heavy armor, the Molthuni defender adds [half](ref/misc/fractions-and-rounding) his armor training
bonus on combat maneuver checks for the selected maneuver. He can choose an additional combat
maneuver at 7th, 11th, and 15th levels.

This ability replaces armor training 1 through 4, but counts as armor training for the purposes of
qualifying for feats and prestige classes. It does not count as advanced armor training (see page
14).
