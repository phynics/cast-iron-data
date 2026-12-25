+++
id = "ref/spell/damnation-of-memory"
kind = "spell"
title = "Damnation of Memory"
aon = "SpellDisplay.aspx?ItemName=Damnation%20of%20Memory"
source_ids = ["inner-sea-races"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "damnation_of_memory", path = "json/spells3.json" },
]
access = [
  { name = "Garundi", strength = "typical" },
]
[[sources]]
publication = "inner-sea-races"
page = "218"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Bard", level = 6 },
  { class = "Mesmerist", level = 6 },
  { class = "Psychic", level = 9 },
  { class = "Skald", level = 6 },
]
casting_time = "1 hour"
components = "V, S, F (a massive, flawless gemstone worth 5,000 gp)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Targets", value = "all living creatures within range" },
]
duration = "permanent"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Erase all memory of one creature's deeds or a topic. Breaking the focus gem undoes it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 6: Bard, Mesmerist, Skald\
9: Psychic
Casting time: 1 hour
Components: V, S, F (a massive, flawless gemstone worth 5,000 gp)
Range: long (400 ft. + 40 ft./level)
Duration: permanent
Saving throw: Will negates
Spell resistance: yes
Targets: all living creatures within range
Subschool: compulsion
Descriptors: mind-affecting
:::

> _The following spell is available to the indicated race or ethnicity: Garundi_

You name one creature and excise all memory of that creature's involvement in events the targets
remember. The targets either forget who exactly performed the named creature's deeds or assume some
other individual performed them. Alternatively, you can name either one event lasting no more than
10 minutes per caster level or a single topic (defined at the GM's discretion) such as a shameful
secret of the king that was recently revealed or a small revolt that was quelled messily, and erase
all recollection of that subject from the minds of all creatures within the area. Memory of facts
and topics that are common knowledge (information with a Knowledge check DC of 10 or less) cannot be
stolen via this spell.

The lost memories are stored in the focus gem (which grows dull inside and cannot be used as a focus
or material component for any other spell, including another casting of this spell). The targets
emanate no magic and the spell cannot be dispelled from them; only the focus retains a magic aura,
and only by targeting the gem can the spell be dispelled, disjoined, or suppressed with antimagic.
If the gem is destroyed or the spell is dispelled (which destroys the gem), all stolen memories
return to the affected creatures.
