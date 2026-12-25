+++
id = "ref/spell/village-veil"
kind = "spell"
title = "Village Veil"
aon = "SpellDisplay.aspx?ItemName=Village%20Veil"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "village_veil", path = "json/spells11.json" },
]
access = [
  { who = "ref/race/halfling", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "68"

[fields]
kind = "spell"
school = "illusion"
subschools = ["figment"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 5 },
  { class = "Cleric", level = 5 },
  { class = "Mesmerist", level = 5 },
  { class = "Oracle", level = 5 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Area", value = "one 10-ft. cube per level" },
]
duration = "1 day/level"
saving_throw = "Will disbelief"
spell_resistance = "no"
summary = { text = "Area looks ruined by disaster and worthless. Exempt creatures by race or trait.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 5: Arcanist, Bard, Cleric, Mesmerist, Oracle, Psychic, Skald, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: long (400 ft. + 40 ft./level)
Duration: 1 day/level
Saving throw: Will disbelief
Spell resistance: no
Area: one 10-ft. cube per level
Subschool: figment
Descriptors: mind-affecting
:::

> _[Halflings](ref/race/halfling) have access to the following spell._

You throw an illusion over an area to make creatures that view or interact with it believe it has
suffered some great catastrophe or calamity that renders it utterly worthless for their needs. You
must set a few general guidelines when casting the spell as to the nature of this disaster (fire,
tornado, bandit raid, plague, etc.), after which the illusion fills in the remaining details to make
it seem realistic. When casting the spell, you can grant creatures with particular, clearly
identifiable physical traits (race, gender, age category, etc.) immunity to this spell. This allows
all such eligible creatures to perceive the true nature of the affected area instead of its illusory
appearance. Creatures without this immunity that fail their saving throws always perceive the
affected area as having absolutely nothing of interest or worth to them. Unless they have reason for
suspicion, they always move on without closely investigating the area. Creatures with sufficient
reasons for suspicion who do choose to investigate the area gain another saving throw, this one with
a +2 bonus, as they enter the village and directly interact with the illusion.

You can expand the area of this spell by casting it multiple times. Each time you do, you must
effectively "attach" the spell to the existing area by using the same disaster and granting the same
sorts of creatures immunity to its effects. If you fail to do this, the entire illusion, no matter
how large, disappears.
