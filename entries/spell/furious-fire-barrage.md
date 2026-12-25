+++
id = "ref/spell/furious-fire-barrage"
kind = "spell"
title = "Furious Fire Barrage"
aon = "SpellDisplay.aspx?ItemName=Furious%20Fire%20Barrage"
source_ids = ["agents-of-evil"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "furious_fire_barrage", path = "json/spells13.json" },
]
[[sources]]
publication = "agents-of-evil"
page = "31"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["fire"]
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Bloodrager", level = 4 },
  { class = "Magus", level = 5 },
  { class = "Sorcerer", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 standard action"
components = "V, S, M (two balls of guano)"
range = "personal"
effects = [
  { label = "Effect", value = "see text" },
]
duration = "1 round/level; see text"
saving_throw = "Reflex half"
spell_resistance = "yes"
summary = { text = "Thrown fireballs deal 1d6/level (max 10d6). Make more balls while you're angry.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 4: Bloodrager\
5: Magus\
6: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (two balls of guano)
Range: personal
Duration: 1 round/level; see text
Saving throw: Reflex half
Spell resistance: yes
Effect: see text
Descriptors: fire
:::

Upon casting this spell, you conjure forth one or two balls of flame, each resting in a free hand.
As part of casting this spell or as a standard action, you can throw one flame ball a maximum of 300
feet, dealing 1d6 points of fire damage per caster level you have (maximum 10d6) to all creatures
within a 10-foot-radius spread.

So long as the spell's duration lasts, you can channel your anger as a full-round action to create
one new ball of flame, which can be thrown as a standard action. You cannot create additional balls
of flame while you are under the effects of a calm emotions spell or are otherwise unable to feel
anger or outrage.
