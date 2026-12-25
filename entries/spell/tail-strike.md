+++
id = "ref/spell/tail-strike"
kind = "spell"
title = "Tail Strike"
aon = "SpellDisplay.aspx?ItemName=Tail%20Strike"
source_ids = ["legacy-of-dragons"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tail_strike", path = "json/spells10.json" },
]
access = [
  { name = "Dragons", strength = "common" },
  { name = "Dragon worshipers", strength = "common" },
]
[[sources]]
publication = "legacy-of-dragons"
page = "31"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["draconic"]
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Antipaladin", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Investigator", level = 4 },
  { class = "Medium", level = 3 },
  { class = "Paladin", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, M (a dragon scale)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (see text)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Grow a dragon tail that makes a slam attack. A roar can end it to demoralize.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Antipaladin, Arcanist, Bloodrager, Medium, Paladin, Sorcerer, Wizard\
4: Alchemist, Investigator
Casting time: 1 standard action
Components: V, M (a dragon scale)
Range: personal
Duration: 1 minute/level (see text)
Saving throw: none
Spell resistance: no
Target: you
Descriptors: draconic
:::

You grow a draconic tail (clothing and armor adjust as necessary), or if you already have a tail, it
takes on a draconic appearance. If you have a draconic bloodline, the tail matches the appearance of
that dragon type; otherwise, it matches the appearance of a dragon type whose alignment matches your
own. You gain a tail slam attack that deals 1d6 points of damage (1d4 if Small, 1d8 if Large) + your
Strength modifier. If you already have a tail attack, you instead extend the reach of your tail
attack by 5 feet. If you have a tail sweep attack, this spell increases its radius by 10 feet.

If used as part of a full-attack action, the tail slam is considered a secondary attack, is made at
your full base attack bonus - 5, and adds half your Strength modifier to its damage. You can end
this spell before its normal duration by uttering a bestial roar as a swift action. When you do, you
can attempt an Intimidate check to demoralize all foes within a 30-foot radius that can hear the
roar.

Clerics, inquisitors, oracles, and warpriests who worship dragon deities add tail strike to their
class spell lists as a 4th-level spell.
