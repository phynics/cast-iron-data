+++
id = "ref/race/reborn-samsaran"
kind = "race"
title = "Reborn Samsaran"
aon = "RacesDisplay.aspx?ItemName=Reborn%20Samsaran"
source_ids = ["occult-bestiary"]
race_group = "other_race"
provenance = [
  { dataset = "pathfinder-data-1-e", record = "reborn_samsaran", path = "json/races4.json" },
]
[[sources]]
publication = "occult-bestiary"
page = "50"

[fields]
kind = "race"
ability_modifiers = { constitution = -2, intelligence = 2, wisdom = 2 }
size = "medium"
speeds = { land = 30 }
creature_type = "humanoid"
subtypes = ["samsaran"]
senses = [{ sense = "low-light vision" }]
languages = ["Common", "Samsaran"]
bonus_languages = ["any human language", "Abyssal", "Aquan", "Auran", "Celestial", "Draconic", "Giant", "Ignan", "Infernal", "Terran"]
traits = [
  { key = "ability-scores" },
  { key = "medium", title = "Medium" },
  { key = "normal-speed", title = "Normal Speed" },
  { key = "low-light-vision", title = "Low-Light Vision" },
  { key = "psychic-attunement", title = "Psychic Attunement" },
  { key = "reborn-magic", title = "Reborn Magic" },
  { key = "aura-transparency", title = "Aura Transparency" },
  { key = "psychic-learning", title = "Psychic Learning" },
  { key = "languages", title = "Languages" },
]
relations_checked = true
+++

Sometimes a [samsaran](ref/race/samsaran) perishes under especially dramatic emotional
circumstances, causing its soul to wander the Ethereal Plane before finally reincarnating. This
spirit journey frays the samsaran's connection to his past lives but strengthens his ability to read
others' pasts and present.

### Reborn Samsaran Racial Traits

Reborn samsarans are defined by their class levels - they don't have racial Hit Dice. All reborn
samsarans have the following racial traits.

**+2 Intelligence, +2 Wisdom, -2 Constitution:** Reborn samsarans are insightful and learn quickly,
but their bodies tend to be frail.

**Medium:** Reborn Samsarans are Medium creatures and have no bonuses or penalties due to their
size.

**Normal Speed:** Reborn Samsarans have a base speed of 30 feet.

**Low-Light Vision:** Reborn Samsarans can see twice as far as humans in conditions of dim light.

**Psychic Attunement:** Reborn samsarans receive [Psychic Virtuoso](ref/feat/psychic-virtuoso) as a
bonus feat at 1st level. Those who can't use occult skill unlocks at 1st level instead gain the
[Psychic Sensitivity](ref/feat/psychic-sensitivity) feat as a bonus feat.

**Reborn Magic:** A reborn samsaran with a Charisma score of 11 or higher can cast the following
spells (as per the [psychic magic](ref/umr/psychic-magic) universal monster rule, using his Charisma
modifier to determine the DCs): [burst of insight](ref/spell/burst-of-insight) (1 PE),
[detect psychic significance](ref/spell/detect-psychic-significance) (0 PE),
[object reading](ref/spell/object-reading) (2 PE), and [psychic reading](ref/spell/psychic-reading)
(1 PE). The caster level is equal to the reborn samsaran's level. The reborn samsaran has a
reservoir of 5 PE per day.

**Aura Transparency:** A reborn samsaran has difficulty hiding his psychic signatures. The DC of any
skill check made to read his aura decreases by 5, and the check takes one-tenth as long as normal to
perform.

**Psychic Learning:** When a reborn samsaran expends psychic energy to cast psychic reading to
identify a humanoid's class, he temporarily treats two of the target's class skills as if they were
class skills for him. He can use these skills untrained and gains a +2 insight bonus on such checks.
These benefits last for 24 hours or until the reborn samsaran spends psychic energy to cast psychic
reading again.

**Languages:** Reborn Samsarans begin play speaking Common and Samsaran. Reborn Samsarans with high
Intelligence scores can choose from the following bonus languages: any human language, Abyssal,
Aquan, Auran, Celestial, Draconic, Giant, Ignan, Infernal, and Terran.
