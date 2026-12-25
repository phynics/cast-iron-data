+++
id = "ref/spell/ward-the-faithful"
kind = "spell"
title = "Ward the Faithful"
aon = "SpellDisplay.aspx?ItemName=Ward%20the%20Faithful"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ward_the_faithful", path = "json/spells11.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "256"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Inquisitor", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Area", value = "10-ft.-radius emanation from touched creature" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "no"
summary = { text = "Creatures of same faith gain bonuses to AC and on saving throws.", publication = "advanced-players-guide", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Inquisitor
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 10 minutes/level
Saving throw: Will negates (harmless)
Spell resistance: no
Area: 10-ft.-radius emanation from touched creature
:::

All creatures within the area who worship the same god as you gain a +2 deflection bonus to AC and a
+2 resistance bonus on all saves. At 12th level, these bonuses increase to +3. At 18th level, the
bonuses increase to +4.

If you do not worship a specific deity, the bonuses apply to those who share your faith. If you do
not have a specific faith or religion, the spell provides benefits only to yourself. Enemies gain
the benefits of this spell if they worship the same god or share the same faith as you, even if you
view them as heretical.
