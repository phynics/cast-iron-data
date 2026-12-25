+++
id = "ref/spell/suppressing-stone"
kind = "spell"
title = "Suppressing Stone"
aon = "SpellDisplay.aspx?ItemName=Suppressing%20Stone"
source_ids = ["inner-sea-races"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "suppressing_stone", path = "json/spells10.json" },
]
access = [
  { name = "Azlanti", strength = "typical" },
]
[[sources]]
publication = "inner-sea-races"
page = "223"

[fields]
kind = "spell"
school = "evocation"
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Occultist", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, F (one ioun stone worth at least 1,000 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level or until discharged (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Gain up to +5 on saves against mind effects. Burn the stone to suppress one.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Occultist\
4: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, F (one ioun stone worth at least 1,000 gp)
Range: personal
Duration: 10 minutes/level or until discharged (D)
Saving throw: none
Spell resistance: no
Target: you
:::

> _The following spell is available to the indicated race or ethnicity: Azlanti_

You infuse arcane power into the focus ioun stone, which must be currently floating around your
head. If the ioun stone ever ceases floating around you, the spell ends immediately, and the spell
fails if the ioun stone in question is cracked, burned, flawed, or otherwise of lesser value (such
as a dull gray ioun stone). While the spell is active, you gain a +1 resistance bonus on saving
throws against mind-affecting effects for every 4 caster levels (maximum +5 at caster level 20).
Whenever you fail a saving throw against a mind-affecting spell or effect, you can burn out the
focus, transforming it irrevocably into a dull gray ioun stone and ending this spell, but
suppressing the mind-affecting effect for 1 round per 2,500 gp of value of the focus (minimum 1
round). Rounds during which the effect is suppressed still count against its duration, and the
effect can still be dispelled or disrupted during this time.
