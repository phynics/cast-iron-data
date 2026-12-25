+++
id = "ref/spell/sharesister"
kind = "spell"
title = "Sharesister"
aon = "SpellDisplay.aspx?ItemName=Sharesister"
source_ids = ["pathfinder-society-field-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sharesister", path = "json/spells9.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-field-guide"
page = "58"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a drop of your own blood)"
range = "touch"
effects = [
  { label = "Target", value = "you and one creature of your gender" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Take negative levels to boost a same-gender caster. Ally gains up to +3 caster level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 3: Cleric, Oracle, Warpriest, Witch
Casting time: 1 standard action
Components: V, S, M (a drop of your own blood)
Range: touch
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: you and one creature of your gender
:::

Ithuna Vardsdottir claims to have unearthed this ancient prayer in a ruined temple of Desna, though
Pathfinders have reported the use of similar magic in Irrisen among the White Witches. While the
name of this spell is sharesister, it works equally well on male or female creatures - both targets
of the spell must simply be of the same gender.

When you deliver the spell, you receive a negative level for the duration of the spell, and the
other target receives a +1 insight bonus to her caster level and a +1 insight bonus to the save DCs
of all of her spells. At 11th level, you can opt to take four negative levels to grant a +2 insight
bonus to the other target's caster level and spell save DCs if you wish, while at 17th level you can
take 6 negative levels to increase the insight bonus to +3. Any effect that removes or prevents the
negative level immediately ends the sharesister spell. Negative levels received from the spell
vanish as soon as this spell effect ends. Negative levels from multiple castings of this spell
stack.
