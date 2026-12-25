+++
id = "ref/spell/unadulterated-loathing"
kind = "spell"
title = "Unadulterated Loathing"
aon = "SpellDisplay.aspx?ItemName=Unadulterated%20Loathing"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unadulterated_loathing", path = "json/spells11.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "244"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "mind-affecting"]
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 3 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 day/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target is compelled to avoid another creature.", publication = "ultimate-magic", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Antipaladin, Bard, Mesmerist, Skald\
3: Arcanist, Psychic, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 day/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: emotion, mind-affecting
:::

You fill the target with a terrible loathing aimed at a specific creature. At the time of the
casting, you designate a single creature as the object of the target's revulsion. Thereafter, the
target does all it can to remain at least 60 feet away from the object of its loathing. As soon as
the target moves within this range, it becomes nauseated until it can again get away from the object
of its revulsion. If traveling beyond 60 feet of the object of its loathing would place the target
in obvious physical danger, the target can attempt a second save to break the spell's effect.

Unadulterated loathing counters [reckless infatuation](ref/spell/reckless-infatuation).
