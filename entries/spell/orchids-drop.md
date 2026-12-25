+++
id = "ref/spell/orchids-drop"
kind = "spell"
title = "Orchid's Drop"
aon = "SpellDisplay.aspx?ItemName=Orchid%27s%20Drop"
source_ids = ["inner-sea-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "orchids_drop", path = "json/spells7.json" },
]
[[sources]]
publication = "inner-sea-magic"
page = "59"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Investigator", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a much-diluted drop of sun orchid nectar worth 500 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 hour/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Mutagen heals 2d10; +2 alchemical bonus on saves. Lasts 1 hour per level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Investigator
Casting time: 1 standard action
Components: V, S, M (a much-diluted drop of sun orchid nectar worth 500 gp)
Range: personal
Duration: 1 hour/level
Saving throw: none
Spell resistance: no
Target: you
:::

Alchemists have tried for centuries to recreate Artokus Kirran's feat of genius that created the
[sun orchid elixir](ref/magic-artifact/sun-orchid-elixir). Although they have yet to unlock the
elixir's exact formula, their efforts have not been entirely wasted. One byproduct of their
experiments was the orchid's drop formula. This extract, distilled from a much-diluted drop of the
nectar of a sun orchid flower, can transform an alchemist's mutagen into a potent healing tonic.

As long as you're under the effects of orchid's drop, drinking a dose of your mutagen heals you of
2d10 points of damage. For the spell's duration, you gain a +2 alchemical bonus on all saving
throws.
