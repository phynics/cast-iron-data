+++
id = "ref/spell/blessing-of-courage-and-life"
kind = "spell"
title = "Blessing of Courage and Life"
aon = "SpellDisplay.aspx?ItemName=Blessing%20of%20Courage%20and%20Life"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blessing_of_courage_and_life", path = "json/spells12.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "205"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
descriptors = ["emotion"]
levels = [
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 minute/level (see below)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "+2 on saves vs. fear and death.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Cleric, Oracle, Paladin, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level (see below)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one living creature
Subschool: healing
Descriptors: emotion
:::

With this prayer you provide long-lasting succor to a wounded creature. For as long as the effect
lasts, the target receives a +2 morale bonus on saving throws against fear and death effects. At any
time while the spell is in effect, the target can choose to end the spell as a swift action for a
burst of healing energy. The target loses the saving throw bonus, but is healed of 1d8 points of
damage +1 point per caster level (maximum +10).
