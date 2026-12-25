+++
id = "ref/spell/scriveners-chant"
kind = "spell"
title = "Scrivener's Chant"
aon = "SpellDisplay.aspx?ItemName=Scrivener%27s%20Chant"
source_ids = ["seekers-of-secrets"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "scriveners_chant", path = "json/spells15.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "seekers-of-secrets"
page = "17"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 0 },
  { class = "Bard", level = 0 },
  { class = "Cleric", level = 0 },
  { class = "Oracle", level = 0 },
  { class = "Skald", level = 0 },
  { class = "Sorcerer", level = 0 },
  { class = "Warpriest", level = 0 },
  { class = "Wizard", level = 0 },
]
casting_time = "1 standard action"
components = "V, S, M (fine sand and a vial of ink)"
range = "5 ft."
effects = [
  { label = "Target", value = "one or more written objects" },
]
duration = "concentration, up to 1 minute/level"
saving_throw = "Will (harmless, object)"
spell_resistance = "yes (object)"
summary = { text = "A quill copies a page a minute as you concentrate. It cannot copy magical writing.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 0: Arcanist, Bard, Cleric, Oracle, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M (fine sand and a vial of ink)
Range: 5 ft.
Duration: concentration, up to 1 minute/level
Saving throw: Will (harmless, object)
Spell resistance: yes (object)
Target: one or more written objects
:::

This spell imbues a quill with animate energy and rapidly transcribes words from one page to
another. The quill copies a written work at the rate of one normal-sized page per minute. The
Linguistics skill can be used to make a convincing copy, but otherwise the reproduction is written
in the hand of the caster. You must concentrate upon the material being duplicated for the spell's
duration and provide new blank pages as required. The scrivener's chant requires blank paper and a
quill or other writing materials, in addition to the material components.

This spell cannot duplicate magical writing (including spells and magical scrolls), though it can
duplicate non-magical writing from a magical source.
