+++
id = "ref/spell/ignoble-form"
kind = "spell"
title = "Ignoble Form"
aon = "SpellDisplay.aspx?ItemName=Ignoble%20Form"
source_ids = ["blood-of-shadows"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ignoble_form", path = "json/spells14.json" },
]
access = [
  { who = "ref/race/drow", strength = "common" },
]
[[sources]]
publication = "blood-of-shadows"
page = "16"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 2 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Medium", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a half-elf ear)"
range = "touch"
effects = [
  { label = "Target", value = "one drow" },
]
duration = "24 hours"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "no"
summary = { text = "A drow takes half-elf form, losing light blindness. Gains low-light, loses darkvision.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Antipaladin, Bard, Hunter, Investigator, Medium, Ranger, Skald\
3: Druid\
4: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a half-elf ear)
Range: touch
Duration: 24 hours
Saving throw: Fortitude negates (harmless)
Spell resistance: no
Target: one drow
Subschool: polymorph
:::

The target takes on the form of a half-elf from the surface world. Its skin, hair, and eyes change
to match a specific human ethnicity. You can even change the target's facial features or produce
light facial hair or stubble. The target loses its [darkvision](ref/rule/darkvision), light
blindness, and light sensitivity traits, if it normally has them. The target gains
[low-light vision](ref/rule/low-light-vision); a +3 racial bonus on a single Craft, Knowledge,
Perform, or Profession skill of its choice; and both a +4 bonus on Bluff checks and a +10 bonus on
Disguise checks to pass itself off as a half-elf.
