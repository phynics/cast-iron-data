+++
id = "ref/spell/command-undead"
kind = "spell"
title = "Command Undead"
aon = "SpellDisplay.aspx?ItemName=Command%20Undead"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "command_undead", path = "json/spells12.json" },
]
[[sources]]
publication = "core-rulebook"
page = "257"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a shred of raw meat and a splinter of bone)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one undead creature" },
]
duration = "1 day/level"
saving_throw = "Will negates; see text"
spell_resistance = "yes"
summary = { text = "Undead creature obeys your commands.", publication = "core-rulebook", page = "234" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 2: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a shred of raw meat and a splinter of bone)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 day/level
Saving throw: Will negates; see text
Spell resistance: yes
Targets: one undead creature
:::

This spell allows you a degree of control over an undead creature. If the subject is intelligent, it
perceives your words and actions favorably (treat its attitude as friendly). It will not attack you
while the spell lasts. You can give the subject orders, but you must win an opposed Charisma check
to convince it to do anything it wouldn't ordinarily do. Retries are not allowed. An intelligent
commanded undead never obeys suicidal or obviously harmful orders, but it might be convinced that
something very dangerous is worth doing.

A nonintelligent undead creature gets no saving throw against this spell. When you control a
mindless being, you can communicate only basic commands, such as "come here," "go there," "fight,"
"stand still," and so on. Nonintelligent undead won't resist suicidal or obviously harmful orders.

Any act by you or your apparent allies that threatens the commanded undead (regardless of its
Intelligence) breaks the spell.

Your commands are not telepathic. The undead creature must be able to hear you.
