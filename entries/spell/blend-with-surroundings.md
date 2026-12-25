+++
id = "ref/spell/blend-with-surroundings"
kind = "spell"
title = "Blend with Surroundings"
aon = "SpellDisplay.aspx?ItemName=Blend%20with%20Surroundings"
source_ids = ["dirty-tactics-toolbox"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blend_with_surroundings", path = "json/spells12.json" },
]
[[sources]]
publication = "dirty-tactics-toolbox"
page = "30"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Summoner", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 round"
components = "V, S, M/DF (a chess piece)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one creature" },
]
duration = "10 minutes/level"
saving_throw = "Fortitude negates (harmless) or Will disbelieves (if interacted with)"
spell_resistance = "yes (harmless)"
summary = { text = "Still creature looks like an object; +20 Stealth. Ends if the creature moves.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Arcanist, Bard, Cleric, Druid, Hunter, Oracle, Shaman, Skald, Sorcerer, Summoner, Warpriest, Witch, Wizard
Casting time: 1 round
Components: V, S, M/DF (a chess piece)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level
Saving throw: Fortitude negates (harmless) or Will disbelieves (if interacted with)
Spell resistance: yes (harmless)
Targets: one creature
Subschool: glamer
:::

This spell changes the appearance of the affected creature so that it better blends in with its
surroundings. As chosen by you, the affected creature takes on the appearance of a statue,
furniture, a tree, a bush, a rock, or another object of similar size. As long as the target stays
still, it gains a +20 bonus on Stealth checks, and it can use Stealth even if it is being observed.
The target's armor blends in perfectly with the illusory shape, and the target's armor check penalty
on Stealth checks is negated for the duration of the spell. If the target moves at all while this
spell is in effect, the spell ends.
