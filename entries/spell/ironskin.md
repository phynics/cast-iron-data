+++
id = "ref/spell/ironskin"
kind = "spell"
title = "Ironskin"
aon = "SpellDisplay.aspx?ItemName=Ironskin"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ironskin", path = "json/spells6.json" },
]
access = [
  { who = "ref/race/duergar", strength = "common" },
]
[[sources]]
publication = "monster-codex"
page = "45"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["earth"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Antipaladin", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a pinch of forge soot)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (d; see text)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+4 or more natural armor; end it to negate a crit. Bonus rises to +7 at 15th level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Antipaladin, Bloodrager, Cleric, Druid, Hunter, Investigator, Oracle, Paladin, Psychic, Ranger, Warpriest, Witch
Casting time: 1 standard action
Components: V, S, M/DF (a pinch of forge soot)
Range: personal
Duration: 1 minute/level (d; see text)
Saving throw: none
Spell resistance: no
Target: you
Descriptors: earth
:::

Your skin hardens and takes on the color and texture of rough iron. You gain a +4 enhancement bonus
to your existing natural armor bonus (if you do not have a natural armor bonus, you are considered
to have an effective natural armor bonus of +0). This enhancement bonus increases by 1 for every 4
caster levels above 4th, to a maximum of +7 at 15th level.

While you're under the effects of this spell, if an opponent confirms a critical hit or sneak attack
against you with a physical weapon (not a spell or magical effect), you can dismiss this spell to
negate the critical hit or sneak attack and treat it is as a normal hit. Dismissing the spell in
this way is not an action, but you must be conscious and aware of the attack to do so.
