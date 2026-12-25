+++
id = "ref/spell/transplant-visage"
kind = "spell"
title = "Transplant Visage"
aon = "SpellDisplay.aspx?ItemName=Transplant%20Visage"
source_ids = ["inner-sea-gods"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "transplant_visage", path = "json/spells10.json" },
]
[[sources]]
publication = "inner-sea-gods"
page = "244"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["evil"]
levels = [
  { class = "Alchemist", level = 5 },
  { class = "Antipaladin", level = 4 },
  { class = "Arcanist", level = 5 },
  { class = "Cleric", level = 4 },
  { class = "Inquisitor", level = 4 },
  { class = "Investigator", level = 5 },
  { class = "Magus", level = 5 },
  { class = "Oracle", level = 4 },
  { class = "Shaman", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Warpriest", level = 4 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 round"
components = "V, S, M (one corpse)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "permanent"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Wear a dead creature's face for +10 on Disguise. Permanent and leaves no magic aura.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Antipaladin, Cleric, Inquisitor, Oracle, Shaman, Warpriest\
5: Alchemist, Arcanist, Investigator, Magus, Sorcerer, Witch, Wizard
Casting time: 1 round
Components: V, S, M (one corpse)
Range: personal
Duration: permanent
Saving throw: none
Spell resistance: no
Target: you
Descriptors: evil
:::

This spell allows you to add a creature's stolen face to or remove such a face that you've already
applied from your own. Before casting this spell, you must remove the face and eyes of a creature
that has been dead no longer than 1 minute per caster level and place it over your own. Once you
cast transplant visage, the creature's stolen skin magically melds with your own, making the
expressions and eye color on your new face seem perfectly natural. Your new appearance grants you a
+10 bonus on Disguise checks. Because the alteration made by transplant visage is permanent, there
is no residual magical aura, and your new appearance is not recognized by detect spells. Transplant
visage may be cast innumerable times, allowing a single caster to wear layers upon layers of stolen
faces. However, only the topmost face is visible at any one time.

Transplant visage may also be used to remove a previously stolen face. This is the only way to
remove a face short of using [greater polymorph](ref/spell/polymorph-greater),
[miracle](ref/spell/miracle), or [wish](ref/spell/wish). When used in this way, transplant visage
causes the topmost face to flake off and crumble into dust. A face so removed may not be reused. If
the caster is wearing several stolen faces when the topmost face is removed, the next face down is
revealed, and may be used as normal.
