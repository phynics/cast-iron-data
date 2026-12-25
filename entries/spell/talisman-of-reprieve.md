+++
id = "ref/spell/talisman-of-reprieve"
kind = "spell"
title = "Talisman of Reprieve"
aon = "SpellDisplay.aspx?ItemName=Talisman%20of%20Reprieve"
source_ids = ["plane-hoppers-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "talisman_of_reprieve", path = "json/spells10.json" },
]
[[sources]]
publication = "plane-hoppers-handbook"
page = "12"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Cleric", level = 5 },
  { class = "Inquisitor", level = 4 },
  { class = "Occultist", level = 5 },
  { class = "Oracle", level = 5 },
  { class = "Paladin", level = 3 },
  { class = "Warpriest", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "20-ft.-radius emanation centered on an item" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Negates aligned-plane penalties; +4 to one skill. The skill uses Int, Wis or Cha.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Paladin\
4: Inquisitor\
5: Cleric, Occultist, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Target: 20-ft.-radius emanation centered on an item
:::

You imbue an item with an aura of divine amnesty, allowing all allies within the aura's area to
ignore penalties to Intelligence-, Wisdom-, and Charisma-based checks resulting from a plane's
mildly or strongly aligned traits, regardless of the allies' alignments. In addition, the item
grants a +4 circumstance bonus on checks with one Intelligence-, Wisdom-, or Charisma-based skill
determined by you at the time of casting.
