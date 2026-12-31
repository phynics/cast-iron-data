+++
id = "ref/spell/shifted-steps"
kind = "spell"
title = "Shifted Steps"
aon = "SpellDisplay.aspx?ItemName=Shifted%20Steps"
source_ids = ["ultimate-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shifted_steps", path = "json/spells9.json" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "225"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
descriptors = ["sonic"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Spiritualist", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature or object up to 10 feet across" },
]
duration = "concentration + 1 round/level (D)"
saving_throw = "Will negates (harmless) and Will disbelief (if interacted with); see text"
spell_resistance = "no"
summary = { text = "Make a target sound as if elsewhere.", publication = "ultimate-intrigue", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Alchemist, Antipaladin, Arcanist, Bard, Inquisitor, Investigator, Magus, Medium, Mesmerist, Occultist, Psychic, Skald, Sorcerer, Spiritualist, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: concentration + 1 round/level (D)
Saving throw: Will negates (harmless) and Will disbelief (if interacted with); see text
Spell resistance: no
Target: one creature or object up to 10 feet across
Subschool: glamer
Descriptors: sonic
:::

You cause the target to sound as if it is elsewhere within range, including its movements, speech,
and all other sounds. As long as you concentrate, you can cause the sound's apparent location to
change as you see fit within range from your current location. Once you cease concentrating, the
sound moves so that it remains the same relative distance and direction from the target. This spell
can fool any sound-based [blindsense](ref/rule/blindsight-and-blindsense) or blindsight (including
echolocation), but it can't fool other forms of detection such as other forms of blindsense or
blindsight, lifesense, normal vision, and [tremorsense](ref/umr/tremorsense). The target receives a
saving throw against the effect if it doesn't wish for you to shift its sound, and any creature that
interacts with the illusion receives a Will save to disbelieve the glamer.
