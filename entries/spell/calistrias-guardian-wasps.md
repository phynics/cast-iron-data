+++
id = "ref/spell/calistrias-guardian-wasps"
kind = "spell"
title = "Calistria's Guardian Wasps"
aon = "SpellDisplay.aspx?ItemName=Calistria%27s%20Guardian%20Wasps"
source_ids = ["inner-sea-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "calistrias_guardian_wasps", path = "json/spells2.json" },
]
access = [
  { who = "ref/faith/calistria", strength = "common" },
]
[[sources]]
publication = "inner-sea-intrigue"
page = "58"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Ranger", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "10 minutes; see text"
components = "V, S, M (a glob of spiced honey)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "Swarm of wasps that builds a nest; see text" },
]
duration = "1 day/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Summoned wasp swarm nests and attacks intruders. A password keeps friends safe.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Arcanist, Druid, Hunter, Psychic, Ranger, Sorcerer, Wizard
Casting time: 10 minutes; see text
Components: V, S, M (a glob of spiced honey)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 day/level
Saving throw: none
Spell resistance: no
Effect: Swarm of wasps that builds a nest; see text
Subschool: summoning
:::

You summon a [wasp swarm](ref/monster/wasp-wasp-swarm) that builds a 10-foot-by-10-foot nest in the
place you designate - typically under the eaves of a house, amid the rafters of a tavern, or in
another obscured place. The wasp swarm takes the spell's casting time to build its nest; if the
swarm is disrupted in any way (such as by being attacked) before you finish casting this spell, the
wasps disappear and the spell fizzles.

Once the wasp swarm has built its nest, this spell also wards the area. As per alarm, when intruders
that do not speak the password pass within 20 feet, the swarm is alerted and immediately leaves its
nest and attacks the nearest intruder. The swarm pursues that intruder as best it can. Once the
swarm attacks an intruder, you have no control over its target or direction of travel. When the
spell ends, if the wasps have not left their nest, they and their nest disappear.
