+++
id = "ref/spell/death-ward"
kind = "spell"
title = "Death Ward"
aon = "SpellDisplay.aspx?ItemName=Death%20Ward"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "death_ward", path = "json/spells3.json" },
]
[[sources]]
publication = "core-rulebook"
page = "264"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 5 },
  { class = "Inquisitor", level = 4 },
  { class = "Investigator", level = 4 },
  { class = "Medium", level = 4 },
  { class = "Occultist", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Paladin", level = 4 },
  { class = "Spiritualist", level = 4 },
  { class = "Warpriest", level = 4 },
  { class = "Witch", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "living creature touched" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Grants bonuses against death spells and negative energy.", publication = "core-rulebook", page = "227" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 4: Alchemist, Cleric, Inquisitor, Investigator, Medium, Occultist, Oracle, Paladin, Spiritualist, Warpriest, Witch\
5: Druid, Hunter
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: living creature touched
:::

The subject gains a +4 morale bonus on saves against all death spells and magical death effects. The
subject is granted a save to negate such effects even if one is not normally allowed. The subject is
immune to energy drain and any negative energy effects, including channeled negative energy.

This spell does not remove negative levels that the subject has already gained, but it does remove
the penalties from negative levels for the duration of its effect.

Death ward does not protect against other sorts of attacks, even if those attacks might be lethal.
