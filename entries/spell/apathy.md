+++
id = "ref/spell/apathy"
kind = "spell"
title = "Apathy"
aon = "SpellDisplay.aspx?ItemName=Apathy"
source_ids = ["inner-sea-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "apathy", path = "json/spells.json" },
]
[[sources]]
publication = "inner-sea-intrigue"
page = "58"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "mind-affecting"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 4 },
  { class = "Mesmerist", level = 4 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M (a shiny bead)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 hour/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target stops caring about a goal; -5 to pursue it. Ends if you engage the target.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 4: Bard, Mesmerist, Skald\
5: Arcanist, Psychic, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a shiny bead)
Range: long (400 ft. + 40 ft./level)
Duration: 1 hour/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: emotion, mind-affecting
:::

You cause a creature to temporarily lose interest in a passion or pursuit, taking the heat off your
trail to facilitate a getaway, the finalization of a scheme, or the elimination of incriminating
evidence. When casting the spell, you designate a subject or activity about which the target becomes
indifferent. While under the effects of apathy, the target takes a -5 penalty on all skill checks
and ability checks to investigate, pursue, or otherwise advance its goals in relation to the
designated subject. In most cases, however, the target does not attempt such checks if they can be
avoided, as it simply has no interest in putting effort into the endeavor.

If the chosen activity is something that would be harmful for the target to refrain from doing (such
as eating, sleeping, or holding its breath underwater), the target receives a +5 bonus on the saving
throw or other check required by its inaction, and receives a new saving throw to negate the effects
of this spell with the same +5 bonus immediately after. The bonus on these saving throws and checks
increases by 1 for each subsequent check required by the same condition. If you directly interact
with the target of this spell (such as engaging it in combat or targeting it with another spell or
effect), the spell immediately ends.
