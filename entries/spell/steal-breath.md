+++
id = "ref/spell/steal-breath"
kind = "spell"
title = "Steal Breath"
aon = "SpellDisplay.aspx?ItemName=Steal%20Breath"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "steal_breath", path = "json/spells9.json" },
]
access = [
  { who = "ref/race/catfolk", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "95"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["air"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 round (see text)"
saving_throw = "Fortitude negates, see text"
spell_resistance = "yes"
summary = { text = "2d6 damage, and the target can't breathe or speak. Ends if it leaves your range.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Arcanist, Bloodrager, Bard, Druid, Hunter, Mesmerist, Psychic, Red Mantis Assassin, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round (see text)
Saving throw: Fortitude negates, see text
Spell resistance: yes
Target: one living creature
Descriptors: air
:::

> _[Catfolk](ref/race/catfolk) have access to the following spell._

You pull the breath from a creature's lungs, dealing damage and leaving it unable to speak, use
breath weapons, or cast spells with verbal components. If the target fails its saving throw, it
takes 2d6 points of damage, and it cannot speak, use breath weapons, or anything else requiring
breathing, and a visible line of swirling air leaves the target's mouth and enters your mouth.

If, during the duration, the target moves out of range or line of effect to you, the spell
immediately ends. This spell has no effect on creatures that do not need to breathe air.
