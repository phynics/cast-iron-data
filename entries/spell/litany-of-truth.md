+++
id = "ref/spell/litany-of-truth"
kind = "spell"
title = "Litany of Truth"
aon = "SpellDisplay.aspx?ItemName=Litany%20of%20Truth"
source_ids = ["qadira-jewel-of-the-east"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "litany_of_truth", path = "json/spells6.json" },
]
access = [
  { name = "Qadira", strength = "common" },
]
[[sources]]
publication = "qadira-jewel-of-the-east"
page = "33"

[fields]
kind = "spell"
school = "divination"
descriptors = ["language-dependent"]
levels = [
  { class = "Inquisitor", level = 6 },
  { class = "Paladin", level = 4 },
]
casting_time = "1 swift action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Suppress illusions on a foe and deny it concealment. Other litanies can't target it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 4: Paladin\
6: Inquisitor
Casting time: 1 swift action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Descriptors: language-dependent
:::

With a tirade against deceit, you strip the target of any illusions cloaking it. Any illusion spells
or effects affecting the target are suppressed for the spell's duration. In addition, the target
can't benefit from concealment.

While subject to this spell, the target cannot be the target of another spell that has the word
"litany" in the title.
