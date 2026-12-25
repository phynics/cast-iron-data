+++
id = "ref/spell/qlippoth-appearance"
kind = "spell"
title = "Qlippoth Appearance"
aon = "SpellDisplay.aspx?ItemName=Qlippoth%20Appearance"
source_ids = ["pathfinder-135-runeplague"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "qlippoth_appearance", path = "json/spells8.json" },
]
access = [
  { who = "ref/faith/yamasoth", strength = "typical" },
]
[[sources]]
publication = "pathfinder-135-runeplague"
page = "74"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Antipaladin", level = 2 },
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Shaman", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level (see text)"
saving_throw = "Will negates (see text)"
spell_resistance = "yes"
summary = { text = "+4 Intimidate, -4 Diplomacy; unveil a harmful face. Each use costs 10 minutes.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Antipaladin\
3: Alchemist, Cleric, Oracle, Shaman, Warpriest, Witch
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 10 minutes/level (see text)
Saving throw: Will negates (see text)
Spell resistance: yes
Target: you
Subschool: polymorph
Descriptors: mind-affecting
:::

When under the effects of this spell, your face and body appear subtly wrong, though you are still
recognizable as yourself. You gain a +4 circumstance bonus on Intimidate checks but take a -4
penalty on Diplomacy checks. As long as this spell's effects persist, you can reveal the face under
your face as a standard action, assaulting the senses of a single living creature within 30 feet
that can see you. A targeted creature must succeed at a Will save against the DC of this spell or be
subject to one of the following effects (your choice). Every time you use this ability, you reduce
the remaining duration of this spell by 10 minutes.

- The affected creature takes 1 point of Wisdom damage.
- The affected creature is paralyzed with revulsion for 1 round.
- The affected creature is sickened with disgust for 1d6 rounds.
- The affected creature takes 1d6 points of nonlethal damage as its senses are overwhelmed.
