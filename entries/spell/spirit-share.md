+++
id = "ref/spell/spirit-share"
kind = "spell"
title = "Spirit Share"
aon = "SpellDisplay.aspx?ItemName=Spirit%20Share"
source_ids = ["inner-sea-temples"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "spirit_share", path = "json/spells9.json" },
]
access = [
  { who = "ref/faith/cayden-cailean", strength = "common" },
]
[[sources]]
publication = "inner-sea-temples"
page = "23"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Investigator", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, F (liquid to be shared)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Touch to deliver a drink or potion into an ally. Not poisons or harmful liquids.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Alchemist, Arcanist, Bard, Cleric, Druid, Hunter, Investigator, Occultist, Oracle, Shaman, Skald, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, F (liquid to be shared)
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

This spell was first created as a minor parlor trick, but adventuring Caydenites have repurposed and
improved on it for use on their travels. For the duration of the spell, as a standard action you can
touch a willing target to deliver 1 dose of a potable liquid (including alcoholic drinks and potions
and elixirs, but not poisons or other liquids that are primarily harmful when drunk) in your
possession (though not necessarily held in hand) into her.
