+++
id = "ref/spell/unravel-destiny"
kind = "spell"
title = "Unravel Destiny"
aon = "SpellDisplay.aspx?ItemName=Unravel%20Destiny"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unravel_destiny", path = "json/spells11.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "325"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target takes -2 on rolls per hero point it has. Spending one costs it 2d6 damage.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 3: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
:::

You utter a dire portent, causing destiny and fate to unravel around the target. This profoundly
disturbing effect causes the target to suffer a cumulative -2 penalty on all ability checks, attack
rolls, saving throws, and skill checks for every hero point it possesses. The target can reduce this
penalty by spending hero points normally, but it takes 2d6 points of damage for each hero point
spent while this spell is in effect.
