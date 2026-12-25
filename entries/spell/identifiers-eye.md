+++
id = "ref/spell/identifiers-eye"
kind = "spell"
title = "Identifier's Eye"
aon = "SpellDisplay.aspx?ItemName=Identifier%27s%20Eye"
source_ids = ["core-rulebook", "potions-and-poisons"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "identifiers_eye", path = "json/spells3.json" },
]
[[sources]]
publication = "potions-and-poisons"
page = "17"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Summoner", level = 2 },
  { class = "Unchained Summoner", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a wine-stained pearl)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "3 rounds + 1 round/level (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Detect magic; +5 to identify items, even untrained. It can't identify artifacts.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Alchemist, Arcanist, Bard, Investigator, Skald, Sorcerer, Summoner, Unchained Summoner, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a wine-stained pearl)
Range: touch
Duration: 3 rounds + 1 round/level (D)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
:::

### Identifier's Eye

This spell infuses a spark of magical energy into the veins of the target, allowing it to feel the
presence of magic the way one might feel the thrum of vibrations in the air. For the spell's
duration, the target gains the benefits of the spell _[detect magic](ref/spell/detect-magic)_ and
also gains a +5 enhancement bonus on Spellcraft checks to identify the properties and command words
of magic items. Further, the target can attempt such checks untrained while under the effects of
this spell. This ability does not allow the target to identify artifacts.
