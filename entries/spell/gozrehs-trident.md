+++
id = "ref/spell/gozrehs-trident"
kind = "spell"
title = "Gozreh's Trident"
aon = "SpellDisplay.aspx?ItemName=Gozreh%27s%20Trident"
source_ids = ["inner-sea-gods", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "gozrehs_trident", path = "json/spells5.json" },
]
access = [
  { who = "ref/faith/gozreh", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "235"
[[sources]]
publication = "gods-and-magic"
page = "19"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["electricity"]
levels = [
  { class = "Bloodrager", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "0 ft."
effects = [
  { label = "Effect", value = "trident-like bolt of electricity" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Electric trident: touch for 1d8 + CL/2 (max +10). No Str to damage; it can set fires.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 2: Bloodrager, Cleric, Druid, Hunter, Oracle, Warpriest, Witch
Casting time: 1 standard action
Components: V, S, DF
Range: 0 ft.
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: yes
Effect: trident-like bolt of electricity
Descriptors: electricity
:::

A 4-foot-long, blazing, forked bolt of electricity springs forth from your hand. You wield this
spear-like bolt as if it were a trident (you are considered proficient with the bolt). Attacks with
Gozreh's trident are melee touch attacks. The bolt deals 1d8 points of electricity damage + 1 point
per 2 caster levels (maximum +10). Since the bolt is immaterial, your Strength modifier does not
apply to the damage. The bolt can ignite combustible materials such as parchment, straw, dry sticks,
and cloth.

> _This spell is associated with [Gozreh](ref/faith/gozreh)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
