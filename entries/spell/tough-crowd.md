+++
id = "ref/spell/tough-crowd"
kind = "spell"
title = "Tough Crowd"
aon = "SpellDisplay.aspx?ItemName=Tough%20Crowd"
source_ids = ["arcane-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tough_crowd", path = "json/spells10.json" },
]
[[sources]]
publication = "arcane-anthology"
page = "27"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 4 },
  { class = "Inquisitor", level = 4 },
  { class = "Mesmerist", level = 4 },
  { class = "Psychic", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "1 creature/level" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Allies get +4 vs. the next enchantment or illusion. Social checks on them get +4 DC.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Psychic, Witch\
4: Arcanist, Bard, Inquisitor, Mesmerist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 10 minutes/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: 1 creature/level
:::

You fortify your allies against attempts to control or mislead them. Each ally in the spell's range
gains a +4 insight bonus on the saving throw to resist the next enchantment or illusion spell cast
on it. In addition, the DC of any Bluff, Diplomacy, Disguise, or Intimidate check to influence an
affected character increases by 4 for the duration of the spell.
