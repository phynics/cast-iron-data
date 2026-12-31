+++
id = "ref/spell/positive-pulse-greater"
kind = "spell"
title = "Greater Positive Pulse"
aon = "SpellDisplay.aspx?ItemName=Positive%20Pulse%2C%20Greater"
source_ids = ["planar-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "positive_pulse_greater", path = "json/spells14.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/positive-pulse" },
]
[[sources]]
publication = "planar-adventures"
page = "43"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Inquisitor", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Paladin", level = 3 },
  { class = "Shaman", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Spiritualist", level = 4 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Warpriest", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Area", value = "15-ft.-radius burst" },
]
duration = "instantaneous plus 1 round (see text)"
saving_throw = "Will negates or Will negates (harmless); see text"
spell_resistance = "yes"
summary = { text = "A large pulse of positive energy damages undead and bolsters living creatures.", publication = "planar-adventures", page = "34" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 3: Paladin, Summoner, Unchained Summoner\
4: Arcanist, Cleric, Inquisitor, Oracle, Shaman, Sorcerer, Spiritualist, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Area: 15-ft.-radius burst
Duration: instantaneous plus 1 round (see text)
Saving throw: Will negates or Will negates (harmless); see text
Spell resistance: yes
:::

Sources differ on the level: the book prints paladin 3 and summoner 3, the Archives of Nethys 4 for
both.

### Greater Positive Pulse

This spell functions like [positive pulse](ref/spell/positive-pulse), except that the damage dealt
increases to 3d6 plus your caster level, and the bonus on saving throws increases to +8.
