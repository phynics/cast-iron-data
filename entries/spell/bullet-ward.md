+++
id = "ref/spell/bullet-ward"
kind = "spell"
title = "Bullet Ward"
aon = "SpellDisplay.aspx?ItemName=Bullet%20Ward"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bullet_ward", path = "json/spells2.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "176"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, F (one to four adamantine bullets, each worth 61 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Adamantine bullets intercept firearm attacks.", publication = "advanced-class-guide", page = "163" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 2: Antipaladin, Arcanist, Bard, Hunter, Inquisitor, Paladin, Psychic, Ranger, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, F (one to four adamantine bullets, each worth 61 gp)
Range: personal
Duration: 10 minutes/level or until discharged
Saving throw: none
Spell resistance: no
Target: you
:::

You toss several adamantine bullets into the air, which then hover protectively nearby and intercept
firearm attacks targeting you. The number of bullets protecting you is equal to half your caster
level (maximum 4). When an opponent takes a shot at you with a firearm, as an immediate action you
can designate a hovering bullet to attempt to block the attack, increasing your AC against that
attack by 10. Doing this destroys the adamantine bullet whether or not the attack hits. The spell is
discharged when all affected adamantine bullets are destroyed or taken from you. Each adamantine
bullet has AC 24, 20 hit points, and [hardness](ref/rule/breaking-things#sec-smashing-an-object) 20.
