+++
id = "ref/spell/batrachian-surge"
kind = "spell"
title = "Batrachian Surge"
aon = "SpellDisplay.aspx?ItemName=Batrachian%20Surge"
source_ids = ["blood-of-the-beast"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "batrachian_surge", path = "json/spells12.json" },
]
access = [
  { who = "ref/race/grippli", strength = "common" },
]
[[sources]]
publication = "blood-of-the-beast"
page = "11"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bloodrager", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Summoner", level = 1 },
  { class = "Unchained Summoner", level = 1 },
]
casting_time = "1 swift action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round + 1 round/3 levels (D)"
saving_throw = "none"
spell_resistance = "yes (harmless)"
summary = { text = "Gain gills, leaping, a swim speed, or a long tongue. Only one of these at a time.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Bloodrager, Druid, Hunter, Inquisitor, Ranger, Summoner, Unchained Summoner
Casting time: 1 swift action
Components: V, S
Range: personal
Duration: 1 round + 1 round/3 levels (D)
Saving throw: none
Spell resistance: yes (harmless)
Target: you
:::

> _Drawing on aspects of their amphibious animal counterparts, the following spell is more common
> among [grippli](ref/race/grippli) spellcasters than among those of other races._

You tap into your latent amphibian strengths, unlocking a short-lived physical talent. Armor or gear
you are wearing adjusts to your new shape for the duration of the spell. When you cast batrachian
surge, choose one of the following features to gain its associated benefits. You can have only one
batrachian surge spell active on you at a time.

_Gills:_ Your throat expands, and gill slits appear along your neck. You can breathe underwater.

_Leaping:_ Your legs elongate and become especially muscular. You are always treated as having a
running start when attempting Acrobatics checks to jump, and you gain a competence bonus on
Acrobatics checks to jump equal to your caster level.

_Swimming:_ You grow a large tadpole tail, and your other limbs shrink slightly. You gain a swim
speed equal to your base land speed.

_Tongue:_ Your tongue extends to the length of your body. Increase your reach by 5 feet when
delivering touch spells. This increased reach doesn't stack with any other spells or abilities that
affect your reach.
