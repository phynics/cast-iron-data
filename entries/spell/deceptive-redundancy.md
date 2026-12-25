+++
id = "ref/spell/deceptive-redundancy"
kind = "spell"
title = "Deceptive Redundancy"
aon = "SpellDisplay.aspx?ItemName=Deceptive%20Redundancy"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "deceptive_redundancy", path = "json/spells3.json" },
]
access = [
  { who = "ref/rule/aff-profiteers", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "37"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 5 },
  { class = "Mesmerist", level = 5 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level or until triggered, then 1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Try to defeat a dispel and hide your spell's aura. Uses an opposed caster level check.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 5: Arcanist, Bard, Mesmerist, Psychic, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 10 minutes/level or until triggered, then 1 round/level
Saving throw: none
Spell resistance: no
Target: you
Subschool: glamer
:::

You create a contingent ward that defies those who would dispel your magic, convincing them that
their spell worked. When a spell such as [dispel magic](ref/spell/dispel-magic) would end one of
your spells that's affecting you, you can dismiss deceptive redundancy as an immediate action to
attempt an opposed caster level check against the spellcaster. If you succeed, the dispelling effect
fails to end your spell, and your spell's aura becomes difficult to detect for 1 round per caster
level. Any divination attempted during this time fails to perceive the spell's aura unless the
caster succeeds at a caster level check (DC = 15 + your caster level). Deceptive redundancy is most
effective when hiding auras for spells that don't have easily perceived effects, rather than
visually obvious spells such as enlarge person or fire shield.
