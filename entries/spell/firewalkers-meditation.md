+++
id = "ref/spell/firewalkers-meditation"
kind = "spell"
title = "Firewalker's Meditation"
aon = "SpellDisplay.aspx?ItemName=Firewalker%27s%20Meditation"
source_ids = ["divine-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "firewalkers_meditation", path = "json/spells4.json" },
]
[[sources]]
publication = "divine-anthology"
page = "12"

[fields]
kind = "spell"
school = "abjuration"
descriptors = ["meditative"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Paladin", level = 3 },
  { class = "Shaman", level = 4 },
  { class = "Warpriest", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 hour"
components = "V, M (soothing incense worth 400 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "24 hours or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "DR 5/magic and fire resist 10 for up to a day. Spend it: DR 10, fire 30, 3 rounds.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Paladin\
4: Arcanist, Cleric, Druid, Hunter, Oracle, Shaman, Warpriest, Wizard
Casting time: 1 hour
Components: V, M (soothing incense worth 400 gp)
Range: personal
Duration: 24 hours or until discharged
Saving throw: none
Spell resistance: no
Target: you
Descriptors: meditative
:::

You focus your mind on blocking out pain, allowing your body to endure punishments that would be
otherwise unbearable. While under the effects of this spell, you continue to register pain-you
simply don't suffer the deleterious effects such sensations bring. For example, if you were lit on
fire as you slept, you would still wake from the pain of burning even though some of the fire damage
you endured (perhaps all of it) would be negated by this spell.

You gain DR 5/magic, resist fire 10, and a +4 bonus on saving throws to resist pain effects. Once
the spell has prevented a total of 10 points of damage per caster level (maximum 100 points), it is
discharged. At any time during the spell's duration when you take damage that would be subject to
the [damage reduction](ref/rule/damage-reduction) or energy resistance granted by this spell, you
can expend the spell's remaining duration as an immediate action in order to increase the effects to
DR 10/magic, resist fire 30, and immunity to pain effects. If you do so, these enhanced effects
persist for 3 rounds. After this time, the spell ends.
