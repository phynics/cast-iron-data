+++
id = "ref/spell/toilsome-chant"
kind = "spell"
title = "Toilsome Chant"
aon = "SpellDisplay.aspx?ItemName=Toilsome%20Chant"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "toilsome_chant", path = "json/spells10.json" },
]
access = [
  { who = "ref/race/dwarf", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "19"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Bard", level = 1 },
  { class = "Skald", level = 1 },
]
casting_time = "see text"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "see text"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Inspire competence lasts until the next check. Lasts up to 1 hour per caster level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Bard, Skald
Casting time: see text
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: see text
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one living creature
Subschool: compulsion
Descriptors: mind-affecting
:::

> _[Dwarven](ref/race/dwarf) spellcasters are renowned for shaping the ground beneath them, molding
> metal, and using magic to aid their craft. This spell is one of several samples of such magics._

You can cast this spell as part of the action to begin an inspire competence bardic performance. The
benefit of inspire competence persists for as long as is necessary to complete the target's next
skill check using the chosen skill (up to a maximum of 1 hour per caster level), even if you cease
your bardic performance.
