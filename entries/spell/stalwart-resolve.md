+++
id = "ref/spell/stalwart-resolve"
kind = "spell"
title = "Stalwart Resolve"
aon = "SpellDisplay.aspx?ItemName=Stalwart%20Resolve"
source_ids = ["pathfinder-society-field-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "stalwart_resolve", path = "json/spells9.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-field-guide"
page = "58"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 1 },
  { class = "Investigator", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 1 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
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
summary = { text = "Ignore damage and penalties to one ability score. Does not help against ability drain.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Inquisitor, Paladin\
2: Alchemist, Cleric, Investigator, Oracle, Warpriest, Witch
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

Stalwart resolve was originally created to temporarily aid those suffering from certain afflictions.
The recipient of stalwart resolve ignores the effects of ability damage and penalties to a single
ability score of your choice, except that damage equal to or greater than the ability score still
causes unconsciousness or death. This applies whether or not the ability damage or penalty happened
before or during the spell's duration, and whether or not multiple sources are involved. This spell
has no effect on ability drain.
