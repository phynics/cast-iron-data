+++
id = "ref/spell/righteous-vigor"
kind = "spell"
title = "Righteous Vigor"
aon = "SpellDisplay.aspx?ItemName=Righteous%20Vigor"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "righteous_vigor", path = "json/spells8.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "239"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Inquisitor", level = 3 },
  { class = "Paladin", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 round/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Boosts attack bonus with each hit.", publication = "advanced-players-guide", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Paladin\
3: Inquisitor
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 round/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Subschool: compulsion
Descriptors: mind-affecting
:::

Infusing the target with a surge of furious divine energy, you enhance a creature's ability to hit
an opponent based on the number of times it has already hit that opponent with a successful attack.
Each time the subject successfully strikes an opponent with a successful melee attack, the subject
gains a cumulative +1 morale bonus on attack rolls (maximum +4 bonus) and gains 1d8 temporary hit
points (to a maximum of 20 temporary hit points). If an attack misses, the attack bonus resets to +0
but any accumulated temporary hit points remain. The temporary hit points disappear at the end of
the spell's duration.
