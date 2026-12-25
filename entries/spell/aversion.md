+++
id = "ref/spell/aversion"
kind = "spell"
title = "Aversion"
aon = "SpellDisplay.aspx?ItemName=Aversion"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "aversion", path = "json/spells.json" },
]
[[sources]]
publication = "occult-adventures"
page = "158"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 2 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Mesmerist", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 day/level"
saving_throw = "Will partial"
spell_resistance = "yes"
summary = { text = "Cause the target to avoid an object or location.", publication = "occult-adventures", page = "145" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Bard, Mesmerist, Occultist, Psychic, Skald\
3: Arcanist, Druid, Hunter, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 day/level
Saving throw: Will partial
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: mind-affecting
:::

You plant a revulsion in the mind of the subject, causing her to avoid an object or location. You
must choose a specific object or place. A location chosen in this way can be no larger than a cube
measuring 50 feet on a side. The aversion is entirely in the target's mind, so the chosen object or
location itself isn't subject to any magical effect. If the target fails her saving throw, she can't
come within 60 feet of the chosen object or place. She makes every reasonable effort to avoid the
object of the aversion, but will not put herself in danger in order to maintain the aversion. For
example, if the object of the aversion is a bridge but a forest fire is closing in and will likely
kill the target, she ignores the aversion and crosses the bridge to save herself. If the target must
ignore the conditions of the aversion, she is nauseated until she is no longer violating the
aversion.

If the target succeeds at her saving throw, she is instead sickened while within 60 feet of the
object or place, but isn't compelled to stay away from it.
