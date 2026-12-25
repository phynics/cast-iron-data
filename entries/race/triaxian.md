+++
id = "ref/race/triaxian"
kind = "race"
title = "Triaxian"
aon = "RacesDisplay.aspx?ItemName=Triaxian"
source_ids = ["inner-sea-races", "pathfinder-70-the-frozen-stars", "people-of-the-stars"]
race_group = "other_race"
provenance = [
  { dataset = "pathfinder-data-1-e", record = "triaxian", path = "json/races4.json" },
]
[[sources]]
publication = "inner-sea-races"
page = "252"
[[sources]]
publication = "pathfinder-70-the-frozen-stars"
page = "86"
[[sources]]
publication = "people-of-the-stars"
page = "12"

[fields]
kind = "race"
ability_modifiers = { strength = -2, constitution = 2, wisdom = 2 }
size = "medium"
speeds = { land = 30 }
creature_type = "humanoid"
subtypes = ["triaxian"]
senses = [{ sense = "low-light vision" }]
languages = ["Triaxian"]
bonus_languages_any = true
traits = [
  { key = "ability-scores" },
  { key = "medium", title = "Medium" },
  { key = "normal-speed", title = "Normal Speed" },
  { key = "low-light-vision", title = "Low-Light Vision" },
  { key = "keen-senses", title = "Keen Senses" },
  { key = "bonus-feat", title = "Bonus Feat" },
  { key = "seasoned", title = "Seasoned" },
  { key = "languages", title = "Languages" },
]
alternates = [
  { title = "Transitional Lore", replaces = ["seasoned"] },
]
relations_checked = true
+++

Triaxians, the race of humanoids native to Triaxus, have developed an amazing physiological
adaptation to their planet's centuries-long seasons. The average Triaxian lives for only 80 years,
so entire generations experience nothing but endless summer or winter throughout their lifetimes.
Those born in the lush, verdant summer season, called Summerborn, typically have dark skin, little
body hair, and wide, expressive eyes. Winterborn, on the other hand, come into being on a world
dominated by the snows of an endless winter, and sport fine, white fur coats and narrow eyes that
help protect them from frigid temperatures and [snow blindness](ref/rule/reflective-snow).

In the relatively short period between summer and winter, the birth of Transitional Triaxians
heralds the arrival of either spring or autumn, and is a cause for celebration of impending easy
living or a sign of hard times to come, respectively. No more than a single generation of such
children are born for each transition in each orbital year. Transitional Triaxians are bereft of any
of the environmentally adaptive benefits of their kin. Curiously, Triaxians born on other worlds
exhibit Summerborn, Winterborn, or Transitional traits that follow the same pattern as their home
world, indicating that their physiological adaptations to the Triaxian environment function
according to an internal biological clock rather than in response to external stimuli.

Triaxian culture also transforms with the seasons. Winterborn place a strong value on commitment,
honor, and the honesty. Friendship is not readily granted, but neither is it lightly forsaken.
Summerborn are nomadic, free-spirited people who are quick to accept outsiders and just as quick to
break with clan or tradition. Summerborn and Winterborn rarely meet under normal circumstances, so
for the most part they must understand each other through history.

### Triaxian Racial Traits

**+2 Constitution, +2 Wisdom, -2 Strength:** Triaxians are a hardy and wily, but also somewhat weak.

**Medium:** Triaxians are Medium creatures and have no bonuses or penalties due to their size.

**Normal Speed:** Triaxians have a base speed of 30 feet.

**Low-Light Vision:** Triaxians can see twice as far as humans in conditions of dim light.

**Keen Senses:** Triaxians' unique ear construction grants them a +2 bonus on Perception checks.

**Bonus Feat:** Triaxians select one extra feat at 1st level.

**Seasoned:** Summerborn Triaxians can exist comfortably in conditions between 90 and 140 degrees
Fahrenheit without having to attempt Fortitude saves. Winterborn Triaxians can exist comfortably in
conditions between 40 and -20 degrees Fahrenheit without having to attempt Fortitude saves. When in
conditions of severe cold or heat, Triaxians have to attempt Fortitude saves only once per hour
instead of once every 10 minutes. Transitional Triaxians do not have this ability.

**Languages:** Triaxians begin play speaking Triaxian. Triaxians with high Intelligence scores can
choose any languages they want (except secret languages, such as Druidic).

### Triaxian Alternate Racial Traits

#### Replaces Seasoned

**Transitional Lore**\
**Sources:** Inner Sea Races pg 217\
Transitional Triaxians are often instilled from a young age with the lore they need to prepare for
the next winter or summer; they gain a +1 racial bonus on Knowledge (nature) and Survival checks.
This racial trait replaces seasoned.
