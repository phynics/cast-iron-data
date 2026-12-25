+++
id = "ref/race/syrinx"
kind = "race"
title = "Syrinx"
aon = "RacesDisplay.aspx?ItemName=Syrinx"
source_ids = ["inner-sea-races", "inner-sea-bestiary"]
race_group = "other_race"
provenance = [
  { dataset = "pathfinder-data-1-e", record = "syrinx", path = "json/races4.json" },
]
[[sources]]
publication = "inner-sea-races"
page = "251"
[[sources]]
publication = "inner-sea-bestiary"
page = "51"

[fields]
kind = "race"
ability_modifiers = { dexterity = -2, wisdom = 2 }
size = "medium"
speeds = { land = 30, fly = 60 }
fly_maneuverability = "average"
creature_type = "humanoid"
subtypes = ["syrinx"]
senses = [{ sense = "low-light vision" }, { sense = "darkvision", range = 60 }]
languages = ["Syrinx"]
bonus_languages = ["Auran", "Azlant", "Celestial", "Strix", "Infernal"]
traits = [
  { key = "ability-scores" },
  { key = "normal-speed", title = "Normal Speed" },
  { key = "flight", title = "Flight" },
  { key = "low-light-vision", title = "Low-Light Vision" },
  { key = "darkvision", title = "Darkvision" },
  { key = "nocturnal", title = "Nocturnal" },
  { key = "pride", title = "Pride" },
  { key = "speak-with-avians", title = "Speak with Avians" },
  { key = "languages", title = "Languages" },
]
alternates = [
  { title = "Oppressive", replaces = ["nocturnal", "pride"] },
]
relations_checked = true
+++

From lofty monastery-cities entrenched in soaring cliff sides and high mountain valleys, the syrinx
seek to bring peace to all lands that fall within sight of their marbled spires. Erudite and aloof,
the owl-like scholars embrace art, philosophy, and nebulous faiths, seeking to distance themselves
from a history of barbarism and ruin. To this end, they seek to enslave all lesser races, especially
those without wings. Their elitist culture rests upon thousands of backs in an elaborate hierarchy
of slaves. Directly below the syrinx are the strix, a race they magically modified in the distant
past to serve as warriors and slave masters.

### Syrinx Racial Traits

**+2 Wisdom, -2 Dexterity:** Syrinxes are contemplative and patient, traits that make them somewhat
slow to act.

**Normal Speed:** Syrinxes have a base speed of 30 feet.

**Flight:** Syrinxes have a fly speed of 60 feet with average maneuverability.

**Low-Light Vision:** Syrinxes can see twice as far as humans in conditions of dim light.

**Darkvision:** Syrinxes can see in the dark up to 60 feet.

**Nocturnal:** Syrinxes gain a +2 racial bonus on Perception and Stealth checks at night.

**Pride:** Syrinxes receive a +2 racial bonus on saving throws against mind-affecting effects.

**Speak with Avians:** Syrinxes can speak with all birds of the animal creature type and bird-like
magical beasts (such as phoenixes and thunderbirds).

**Languages:** Syrinxes begin play speaking Syrinx. Syrinxes with high Intelligence scores can
choose from the following bonus languages: Auran, Azlant, Celestial, Strix, and Infernal.

### Syrinx Alternate Racial Traits

#### Replaces Nocturnal, Pride

**Oppressive**\
**Sources:** Inner Sea Races pg 216\
Syrinxes often have a natural talent for sensing how to unsettle and oppress other creatures. As a
swift action, a syrinx can attempt a Sense Motive check against a DC of 10 + a creature's Hit Dice +
its Charisma modifier or a DC of 10 + the creature's Bluff modifier, whichever is higher. On a
success, syrinx gains a +4 racial bonus on Intimidate checks against that target and a +1 racial
bonus to the DC of any fear effects she uses against that target. This racial trait replaces
nocturnal and pride.
