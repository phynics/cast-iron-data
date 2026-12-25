+++
id = "ref/spell/psychonaut-manifestation"
kind = "spell"
title = "Psychonaut Manifestation"
aon = "SpellDisplay.aspx?ItemName=Psychonaut%20Manifestation"
source_ids = ["occult-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "psychonaut_manifestation", path = "json/spells15.json" },
]
access = [
  { name = "Nex", strength = "typical" },
  { name = "Niswan", strength = "typical" },
]
[[sources]]
publication = "occult-origins"
page = "31"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "mind-affecting"]
levels = [
  { class = "Psychic", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a small piece of psychoactive cactus)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level (D)"
saving_throw = "see text"
spell_resistance = "no"
summary = { text = "+4 to a random ability score, -2 to its paired one. You can try to reroll it each round.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Psychic
Casting time: 1 standard action
Components: V, S, M (a small piece of psychoactive cactus)
Range: personal
Duration: 1 round/level (D)
Saving throw: see text
Spell resistance: no
Target: you
Subschool: compulsion
Descriptors: emotion, mind-affecting
:::

You take a mental journey through the doors of perception to enter an altered state of
consciousness. Despite this hallucinatory transmigration being entirely unreal, your mind and body
fully react to it. You gain a +4 alchemical bonus to a random ability score, as well as a
corresponding -2 penalty. If the bonus applies to Strength, the penalty applies to Intelligence, and
vice versa. If the bonus applies to Dexterity, the penalty applies to Wisdom, and vice versa. If the
bonus applies to Constitution, the penalty applies to Charisma, and vice versa. Each round as a
standard action, you can explore the nooks and crannies of your imagination to further alter your
corporal self. If you do so, attempt a Will save against the spell's save DC. If you succeed,
randomly select another ability score and change the alchemical bonus and associated penalty
accordingly. If you fail, you are dazed for 1 round instead as your mind reels from learning
unexpected truths about yourself.
