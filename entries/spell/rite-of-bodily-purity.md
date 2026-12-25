+++
id = "ref/spell/rite-of-bodily-purity"
kind = "spell"
title = "Rite of Bodily Purity"
aon = "SpellDisplay.aspx?ItemName=Rite%20of%20Bodily%20Purity"
source_ids = ["divine-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rite_of_bodily_purity", path = "json/spells8.json" },
]
[[sources]]
publication = "divine-anthology"
page = "13"

[fields]
kind = "spell"
school = "abjuration"
descriptors = ["meditative"]
levels = [
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 hour"
components = "V, M (soothing incense worth 100 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "24 hours or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+2 vs. disease, drugs, and poison; one reroll. Using the reroll ends the spell.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 1: Cleric, Druid, Hunter, Oracle, Paladin, Ranger, Shaman, Warpriest
Casting time: 1 hour
Components: V, M (soothing incense worth 100 gp)
Range: personal
Duration: 24 hours or until discharged
Saving throw: none
Spell resistance: no
Target: you
Descriptors: meditative
:::

You energize your body's immune system, improving your ability to resist toxins and ailments. You
gain a +2 resistance bonus on saving throws to resist diseases, drugs, and poisons. Additionally, at
any time during the spell's duration, whenever you fail a saving throw to resist a disease, drug, or
poison, you can expend the spell's remaining duration as an immediate action in order to reroll that
saving throw. You must take the second result, even if it's worse. The +2 resistance bonus granted
by the spell applies to the reroll, but after you make this reroll, the spell ends.
