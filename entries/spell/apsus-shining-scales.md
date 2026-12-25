+++
id = "ref/spell/apsus-shining-scales"
kind = "spell"
title = "Apsu's Shining Scales"
aon = "SpellDisplay.aspx?ItemName=Apsu%27s%20Shining%20Scales"
source_ids = ["legacy-of-dragons"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "apsus_shining_scales", path = "json/spells.json" },
]
access = [
  { name = "Dragons", strength = "common" },
  { name = "Dragon worshipers", strength = "common" },
]
[[sources]]
publication = "legacy-of-dragons"
page = "28"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["draconic", "good"]
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Medium", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a drop of mercury)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "no"
summary = { text = "+5 armor; natural attacks count as good and silver. Can infuse your breath weapon.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Alchemist, Arcanist, Bloodrager, Medium, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a drop of mercury)
Range: personal
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: no
Target: you
Descriptors: draconic, good
:::

You envelop your body with silver radiance that manifests as scales surrounding your body, granting
you a +5 armor bonus to your AC and causing your natural attacks and unarmed strikes to bypass
[damage reduction](ref/rule/damage-reduction) as if they were good and silver weapons.

Whenever you attack with a breath weapon (including effects that are similar to a dragon's breath
weapon, such as an elixir of dragon breath or the dragon's breath spell), you can discharge the
Apsu's shining scales spell as a swift action in order to infuse your breath with silver light,
causing any evil creature caught within the area of the breath to take a -4 penalty on its Reflex
save and to lose the benefits of the evasion ability against that breath weapon attack. Evil
creatures with improved evasion are instead treated as if they had only evasion when attempting to
save against this breath weapon attack.

Clerics, inquisitors, oracles, paladins, and warpriests who worship Apsu add Apsu's shining scales
to their class spell lists as a 3rd-level spell.
