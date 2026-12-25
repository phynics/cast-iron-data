+++
id = "ref/spell/penumbral-disguise"
kind = "spell"
title = "Penumbral Disguise"
aon = "SpellDisplay.aspx?ItemName=Penumbral%20Disguise"
source_ids = ["blood-of-shadows"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "penumbral_disguise", path = "json/spells7.json" },
]
[[sources]]
publication = "blood-of-shadows"
page = "29"

[fields]
kind = "spell"
school = "conjuration"
descriptors = ["shadow"]
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Occultist", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "10 minutes/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+level to Disguise and Stealth; hazy in dim light. Bright light reveals the face.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Alchemist, Arcanist, Bard, Inquisitor, Investigator, Mesmerist, Occultist, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 10 minutes/level (D)
Saving throw: none
Spell resistance: no
Target: creature touched
Descriptors: shadow
:::

You mask your features with shadowy illumination, gaining a competence bonus equal to your caster
level on Disguise checks and Stealth checks attempted while in normal light, dim light, or darkness.
In addition, creatures that see you while you are in dim light or darkness are unable to discern any
but the most general information about your appearance or actions. For example, they can determine
your general shape (such as humanoid), as well as the gist of your actions (such as, "She was trying
to break into the store"), but cannot determine your precise actions, your appearance, or any
identifying information about you. In bright light, your normal appearance is revealed.
