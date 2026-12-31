+++
id = "ref/spell/last-azlantis-defending-sword-mass"
kind = "spell"
title = "Mass Last Azlanti's Defending Sword"
aon = "SpellDisplay.aspx?ItemName=Last%20Azlanti%27s%20Defending%20Sword%2C%20Mass"
source_ids = ["arcane-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "last_azlantis_defending_sword_mass", path = "json/spells6.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/last-azlantis-defending-sword" },
]
[[sources]]
publication = "arcane-anthology"
page = "9"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["force"]
levels = [
  { class = "Arcanist", level = 9 },
  { class = "Sorcerer", level = 9 },
  { class = "Wizard", level = 9 },
]
casting_time = "1 standard action"
components = "V, S, F (a miniature platinum sword worth 250 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "up to one sword per 3 levels" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "yes"
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 9: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, F (a miniature platinum sword worth 250 gp)
Range: close (25 ft. + 5 ft./2 levels)
Effect: up to one sword per 3 levels
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: yes
Descriptors: force
:::

The book contradicts itself: the effect line says one sword per 3 levels, the text one sword per 5.

### Mass Last Azlanti's Defending Sword

This spell functions as [Last Azlanti's defending sword](ref/spell/last-azlantis-defending-sword),
except you can create one sword per 5 caster levels, each of which must defend a different creature
within range.
