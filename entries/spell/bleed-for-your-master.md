+++
id = "ref/spell/bleed-for-your-master"
kind = "spell"
title = "Bleed for your Master"
aon = "SpellDisplay.aspx?ItemName=Bleed%20for%20your%20Master"
source_ids = ["ultimate-wilderness", "animal-archive"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bleed_for_your_master", path = "json/spells12.json" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "227"
[[sources]]
publication = "animal-archive"
page = "24"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Ranger", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 immediate action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "your animal companion, familiar, or fiendish servant" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Compel a companion to take damage for you.", publication = "ultimate-wilderness", page = "222" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Antipaladin\
3: Arcanist, Druid, Hunter, Ranger, Sorcerer, Witch, Wizard
Casting time: 1 immediate action
Components: V, S
Range: touch
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: your animal companion, familiar, or fiendish servant
Subschool: compulsion
Descriptors: mind-affecting
:::

When you would be hit by an attack that requires an attack roll, or when you are within an area of
effect that allows you to attempt a Reflex saving throw, with a single touch you compel the target
to throw itself in front of the blow or shield you from the effect.

If an attack roll triggered this spell's casting, the target takes the damage instead of you, even
if the attack roll would not normally hit the target's Armor Class.

If an area of effect that allows you to attempt a Reflex save triggered this spell's casting, the
target instead grants you cover against the effect (+2 bonus on Reflex saves) if it is your size or
smaller, or improved cover (+4 bonus on Reflex saves and improved evasion against the effect) if it
is larger than you. The target automatically fails its Reflex save against the effect but can still
benefit from improved evasion and similar mitigating effects.

After taking damage, the target is shaken for 1 minute. If the target was already shaken, it becomes
frightened instead.
