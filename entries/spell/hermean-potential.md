+++
id = "ref/spell/hermean-potential"
kind = "spell"
title = "Hermean Potential"
aon = "SpellDisplay.aspx?ItemName=Hermean%20Potential"
source_ids = ["legacy-of-dragons"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hermean_potential", path = "json/spells5.json" },
]
access = [
  { name = "Dragons", strength = "common" },
  { name = "Dragon worshipers", strength = "common" },
]
[[sources]]
publication = "legacy-of-dragons"
page = "31"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Medium", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, F (a gold dragon scale)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "no"
summary = { text = "Target rolls its next d20 twice and takes the best. Covers 1 more roll per 5 levels.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Medium, Mesmerist, Psychic, Witch
Casting time: 1 standard action
Components: V, S, F (a gold dragon scale)
Range: touch
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: no
Target: creature touched
Subschool: compulsion
Descriptors: mind-affecting
:::

You gift the target with the ability to perfect its actions via mental clarity. On the next attack
roll, saving throw, ability check, or skill check the target attempts, it rolls twice and takes the
more favorable result. For every 5 caster levels you have, the target can roll twice on an
additional attack roll, saving throw, ability check, or skill check (to a maximum of 5 rolls at 20th
level).

Hermean potential is countered and dispelled by ill omen, but does not itself counter or dispel ill
omen.
