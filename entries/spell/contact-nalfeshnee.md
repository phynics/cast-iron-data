+++
id = "ref/spell/contact-nalfeshnee"
kind = "spell"
title = "Contact Nalfeshnee"
aon = "SpellDisplay.aspx?ItemName=Contact%20Nalfeshnee"
source_ids = ["demons-revisited"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "contact_nalfeshnee", path = "json/spells12.json" },
]
[[sources]]
publication = "demons-revisited"
page = "50"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Cleric", level = 6 },
  { class = "Oracle", level = 6 },
  { class = "Sorcerer", level = 6 },
  { class = "Warpriest", level = 6 },
  { class = "Witch", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 round"
components = "V, S, M (powdered sapphire worth 250 gp), F (bejeweled cold iron mirror worth at least 2,000 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "concentration"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Question a nalfeshnee at the risk of ability drain. You are helpless while you focus.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 6: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 round
Components: V, S, M (powdered sapphire worth 250 gp), F (bejeweled cold iron mirror worth at least 2,000 gp)
Range: personal
Duration: concentration
Saving throw: none
Spell resistance: no
Target: you
:::

When you cast this spell, you fall into a trance and become helpless as long as you continue
concentrating. Choose any one Knowledge skill other than arcana or planes. Your mind is placed in
telepathic contact with a nalfeshnee demon skilled at that particular Knowledge skill, in addition
to arcana and planes. Each round that you continue to concentrate, you may ask the nalfeshnee one
question and it will answer as best it can. If you ask a question about arcana or planes, the
nalfeshnee has a +23 bonus to the skill check. If you ask about the Knowledge skill you selected,
the nalfeshnee has a +20 bonus. It cannot answer questions pertaining to other Knowledge skills - to
do so, you must cast the spell again.

Contact with Abyssal minds is dangerous, and each time the nalfeshnee answers a question, you suffer
1d4 points of ability drain to Intelligence, Wisdom, or Charisma (determined randomly) unless you
make a DC 22 Will save. Each additional question you ask with this spell over the course of a single
24-hour period imparts a cumulative -1 penalty on this saving throw. Chaotic evil spellcasters
always gain a +4 bonus on this saving throw.
