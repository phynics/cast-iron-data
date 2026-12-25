+++
id = "ref/spell/paladins-sacrifice"
kind = "spell"
title = "Paladin's Sacrifice"
aon = "SpellDisplay.aspx?ItemName=Paladin%27s%20Sacrifice"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "paladins_sacrifice", path = "json/spells7.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "234"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Paladin", level = 2 },
]
casting_time = "1 immediate action"
components = "V, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "instantaneous"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Take the damage and effects for another creature.", publication = "advanced-players-guide", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 2: Paladin
Casting time: 1 immediate action
Components: V, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: one creature
:::

You open up a brief but powerful divine conduit between you and another creature, taking on the
damage and any other effects that creature suffers. When a creature in range is hit by an attack or
fails a saving throw, you can cast this spell and the wounds and/or effects are magically
transmitted to you instead of the target. You are affected as if you were hit by the attack or
failed the saving throw, taking all the damage and suffering all of the adverse effects. Any
resistances or immunities you have are applied normally, but you cannot otherwise reduce or negate
the damage or effects in any way.

If you use this spell against an effect that also targets you or includes you in its area, you
suffer the effects for both yourself and the target you spared, potentially taking damage or
suffering other consequences twice.
