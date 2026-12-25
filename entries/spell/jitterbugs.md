+++
id = "ref/spell/jitterbugs"
kind = "spell"
title = "Jitterbugs"
aon = "SpellDisplay.aspx?ItemName=Jitterbugs"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "jitterbugs", path = "json/spells6.json" },
]
access = [
  { who = "ref/race/gnome", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "39"

[fields]
kind = "spell"
school = "illusion"
subschools = ["figment"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target feels bugs: -4 on Dex checks, can't ready. Total defense is barred too.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Bard, Mesmerist, Skald\
2: Arcanist, Psychic, Red Mantis Assassin, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: figment
Descriptors: mind-affecting
:::

> _[Gnomes](ref/race/gnome) have access to the following spell._

You cause the target to perceive itself as being covered in creeping, crawling, stinging bugs. This
causes the target to become jittery and unable to stay still, forcing it to constantly move and
twitch. The target takes a -4 penalty on all Dexterity checks and Dexterity-based skill checks, and
cannot take the delay, ready, or total defense actions.
