+++
id = "ref/spell/slave-to-sin"
kind = "spell"
title = "Slave to Sin"
aon = "SpellDisplay.aspx?ItemName=Slave%20to%20Sin"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "slave_to_sin", path = "json/spells9.json" },
]
access = [
  { who = "ref/rule/aff-i-tradition", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "61"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "mind-affecting"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Mesmerist", level = 2 },
  { class = "Oracle", level = 3 },
  { class = "Paladin", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a scrap of paper inscribed with the Sihedron rune)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 round/level"
saving_throw = "Will negates (see below)"
spell_resistance = "yes"
summary = { text = "An evil creature's sin sickens or staggers it. A new save is made each round.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Bard, Mesmerist, Paladin, Skald\
3: Arcanist, Cleric, Inquisitor, Oracle, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a scrap of paper inscribed with the Sihedron rune)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates (see below)
Spell resistance: yes
Target: one living creature
Subschool: compulsion
Descriptors: emotion, mind-affecting
:::

This spell allows you to reach into an evil creature's mind to expose and exploit its susceptibility
to whichever of the seven so-called "deadly sins" it is most susceptible to. The targeted creature
must succeed at a Will save or it is overwhelmed with an inability to repress urges to indulge in
whatever sin most closely mirrors its personality, and a glowing rune appears upon the creature's
body (usually the brow), identifying the sin. (The GM adjudicates which rune manifests on the
creature's body, as appropriate.)

Each round, at the start of its turn, the target must attempt a new Will saving throw against the
spell's DC to resist the sin's enslavement. If the target succeeds at this saving throw, it is
sickened for that round by the distractions of its sin. If it fails, it is sickened and staggered as
it spends part of its action wallowing in its targeted sin (a wrathful victim might waste time
spouting threats and profanity, while a slothful victim might merely be slow and hesitant, and a
lustful victim could well spend precious moments ogling or fawning over something of beauty).
