+++
id = "ref/race/trox"
kind = "race"
title = "Trox"
aon = "RacesDisplay.aspx?ItemName=Trox"
source_ids = ["inner-sea-races", "bestiary-4"]
race_group = "other_race"
provenance = [
  { dataset = "pathfinder-data-1-e", record = "trox", path = "json/races4.json" },
]
[[sources]]
publication = "inner-sea-races"
page = "253"
[[sources]]
publication = "bestiary-4"
page = "264"

[fields]
kind = "race"
ability_modifiers = { strength = 6, intelligence = -2, wisdom = -2, charisma = -2 }
size = "large"
speeds = { land = 30, burrow = 20 }
creature_type = "monstrous humanoid"
senses = [{ sense = "darkvision", range = 60 }]
languages = ["Terran"]
bonus_languages = ["Common", "Dwarven", "Giant", "Orc", "Undercommon"]
traits = [
  { key = "ability-scores" },
  { key = "monstrous-humanoid", title = "Monstrous Humanoid" },
  { key = "normal-speed", title = "Normal Speed" },
  { key = "large", title = "Large" },
  { key = "darkvision", title = "Darkvision" },
  { key = "burrow", title = "Burrow" },
  { key = "frenzy", title = "Frenzy" },
  { key = "grabbing-appendages", title = "Grabbing Appendages" },
  { key = "languages", title = "Languages" },
]
alternates = [
  { title = "Tremorsense", replaces = ["burrow", "frenzy"], gives = { senses = [{ sense = "tremorsense", range = 30 }] } },
]
relations_checked = true
+++

Trox were once members of a much smaller and more docile race of subterranean burrowers, but were
long ago enslaved by the duergar and bred into useful brutes. Eventually, several clans of trox were
able to escape their slavers and reach the surface world, though they found the creatures above were
just as eager to enslave them. Most trox still live a life of servitude. A free trox tends to be
loyal to its true friends and inquisitive, though it can harbor deep grudges and resentments.

### Trox Racial Traits

**+6 Strength, -2 Intelligence, -2 Wisdom, -2 Charisma:** Trox are very strong, but they can be dim,
unreceptive, and inhospitable.

**Monstrous Humanoid:** Trox are monstrous humanoids.

**Normal Speed:** Trox have a base speed of 30 feet.

**Large:** Trox are Large and take a -1 size penalty to their AC, take a -4 size penalty on Stealth
checks, and gain a +1 size bonus on combat maneuver checks and to combat maneuver defense.

**Darkvision:** Trox can see in the dark up to 60 feet.

**Burrow:** Trox have a burrow speed of 20 feet.

**Frenzy:** Once per day when a trox takes damage, it flies into a frenzy for 1 minute, gaining a +2
racial bonus to Constitution and Strength, but a -2 penalty to their AC.

**Grabbing Appendages:** A trox's smaller arms are useful for little more than aiding it with
grappling. Trox gain [Improved Grapple](ref/feat/improved-grapple) as a bonus feat, and can maintain
a grapple and still make attacks with their main arms.

**Languages:** Trox begin play speaking Terran. Trox with high Intelligence scores can choose from
the following bonus languages: Common, Dwarven, Giant, Orc, and Undercommon.

This hulking juggernaut has two massively muscled arms and a group of four smaller ones that jut
from under its rib cage.

### Trox Alternate Racial Traits

#### Replaces Burrow, Frenzy

**[Tremorsense](ref/umr/tremorsense)**\
**Sources:** Inner Sea Races pg 217\
Some trox have developed a closeness to the earth that helps them thwart the invisibility of their
duergar enemies. They gain tremorsense to a range of 30 feet. This racial trait replaces frenzy and
burrow.
