+++
id = "ref/spell/plant-voice"
kind = "spell"
title = "Plant Voice"
aon = "SpellDisplay.aspx?ItemName=Plant%20Voice"
source_ids = ["cohorts-and-companions"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "plant_voice", path = "json/spells7.json" },
]
[[sources]]
publication = "cohorts-and-companions"
page = "21"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Oracle", level = 3 },
  { class = "Shaman", level = 2 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a small root cutting)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one plant creature" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Plant creature can speak languages that you know. Ordinary plants are unaffected.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Druid, Hunter, Shaman\
3: Cleric, Oracle, Warpriest, Witch
Casting time: 1 standard action
Components: V, S, M (a small root cutting)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one plant creature
:::

You grant one plant creature the ability to speak, hear, and understand any of the languages you
know. If you know more than one language, you may grant the plant creature up to one language per 2
caster levels and you decide which languages to grant when the spell is cast. This spell does not
cause the plant creature to be predisposed toward you in any way, but allows you to interact with
them with Charisma-based skills normally. Plant creatures with an Intelligence score of 2 or lower
can communicate and understand only the simplest of concepts, such as "friend," "food," and
"danger." This spell has no effect on ordinary plants and fungus.
