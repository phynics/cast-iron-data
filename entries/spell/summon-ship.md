+++
id = "ref/spell/summon-ship"
kind = "spell"
title = "Summon Ship"
aon = "SpellDisplay.aspx?ItemName=Summon%20Ship"
source_ids = ["blood-of-the-ancients"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "summon_ship", path = "json/spells16.json" },
]
[[sources]]
publication = "blood-of-the-ancients"
page = "19"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Occultist", level = 3 },
  { class = "Oracle", level = 4 },
  { class = "Psychic", level = 4 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Warpriest", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "10 minutes"
components = "V, S, F (a miniature ship; see text)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "One conjured ship" },
]
duration = "1 day/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Conjure a ship without crew for 1 day/level. Caster level limits the ship's type.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Occultist, Summoner, Unchained Summoner\
4: Arcanist, Bard, Cleric, Oracle, Psychic, Skald, Sorcerer, Warpriest, Wizard
Casting time: 10 minutes
Components: V, S, F (a miniature ship; see text)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 day/level
Saving throw: none
Spell resistance: no
Effect: One conjured ship
Subschool: creation
:::

When you cast this spell, you must hold out a miniature model of the ship you intend to create. The
spell assembles a ship from raw materials conjured from other planes, taking a shape similar to the
miniature ship in your hand. The miniature ship must be elaborately carved and worth 10% of the
price of the type of ship it represents. The ship comes with all equipment necessary for sailing or
rowing the ship but provides no crew or cargo. If you attempt to conjure the ship into a location
where there isn't a sufficient amount of water to keep the ship afloat, the spell fails. The ship
displaces all water and Medium or smaller aquatic animals within its space when it appears, but the
location must be otherwise unoccupied at the time of casting the spell. You can cast this spell
again to extend the duration of the conjured ship, replacing the remaining duration with the new
spell's duration. When the spell's duration ends or the spell is dismissed, the ship instantly stops
moving and then falls apart over the course of a minute.

The largest type of ship that you can summon depends on your caster level, as indicated by the table
below.

|Caster Level|Ship Type|Focus Cost|
| --- | --- | --- |
|7th|Keelboat|300 gp|
|11th|Longship or sailing ship|1,000 gp|
|13th|Junk|1,500 gp|
|15th|Warship|2,500 gp|
|17th|Galley|3,000 gp|
