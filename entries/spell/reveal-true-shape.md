+++
id = "ref/spell/reveal-true-shape"
kind = "spell"
title = "Reveal True Shape"
aon = "SpellDisplay.aspx?ItemName=Reveal%20True%20Shape"
source_ids = ["pathfinder-19-howl-of-the-carrion-king"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "reveal_true_shape", path = "json/spells8.json" },
]
[[sources]]
publication = "pathfinder-19-howl-of-the-carrion-king"
page = "75"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a pinch of rare herbs worth 50 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Reveal a magically disguised creature's true form. It does not reveal the invisible.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Arcanist, Bard, Cleric, Druid, Hunter, Oracle, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M (a pinch of rare herbs worth 50 gp)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
:::

You reveal the true form of a magically disguised or transformed creature, whether the target's
transformation is physical (such as polymorph) or illusory (such as disguise self). The spell does
not force the creature into its true form, but rather creates a perfect illusion of the creature's
true form that overlaps it and hides the disguised form completely, making the true form visible to
all observers. For the duration of the spell, if the target changes shape or uses illusion to
disguise its appearance, observers can still see its true form, though once the spell runs out any
illusions or shape changes made by the target in the meantime immediately take effect. This spell
does not reveal invisible creatures, overcome effects such as blur and displacement, or penetrate
mundane disguises.
