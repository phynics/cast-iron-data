+++
id = "ref/spell/bite-the-hand"
kind = "spell"
title = "Bite the Hand"
aon = "SpellDisplay.aspx?ItemName=Bite%20the%20Hand"
source_ids = ["pathfinder-society-field-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bite_the_hand", path = "json/spells12.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-field-guide"
page = "56"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature summoned by a spell or spell-like ability" },
]
duration = "1 round/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Creature summoned by a spell attacks its summoner. Acts normally if summoner is absent.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 3: Druid, Hunter, Inquisitor, Summoner, Unchained Summoner\
4: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level (D)
Saving throw: Will negates
Spell resistance: yes
Target: one creature summoned by a spell or [spell-like ability](ref/umr/spell-like-abilities)
Subschool: compulsion
:::

With a short command and a wave of the hand, you compel the target creature to attack the being who
summoned it, to the best of its ability. If the being who summoned it is not present, the creature
acts normally according to its last task or instructions. This spell has no effect on called
creatures, summoned creatures not brought forth by spells or
[spell-like abilities](ref/umr/spell-like-abilities) (such as a summoner's eidolon), or bonded
creatures not explicitly summoned, such as a paladin's mount or wizard's familiar.
