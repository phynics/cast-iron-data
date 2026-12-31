+++
id = "ref/spell/whip-of-spiders"
kind = "spell"
title = "Whip of Spiders"
aon = "SpellDisplay.aspx?ItemName=Whip%20of%20Spiders"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "whip_of_spiders", path = "json/spells11.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "199"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Summoner", level = 2 },
  { class = "Unchained Summoner", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a square of red cloth)"
range = "0 ft."
effects = [
  { label = "Effect", value = "whip-like swarm" },
]
duration = "1 round/level (D) (see text)"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Create a whip made of poisonous spiders.", publication = "advanced-class-guide", page = "163" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Arcanist, Bard, Druid, Hunter, Skald, Sorcerer, Summoner, Unchained Summoner, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a square of red cloth)
Range: 0 ft.
Duration: 1 round/level (D) (see text)
Saving throw: none
Spell resistance: yes
Effect: whip-like swarm
Subschool: summoning
:::

You summon hundreds of Diminutive spiders, which cling together in the form of a whip made for a
creature of your size. You can wield this object as if it were an actual whip, except you make a
melee touch attack with it instead of a regular attack. Any creature you strike with the whip takes
swarm damage as if it were attacked by a [spider swarm](ref/monster/spider-spider-swarm) (1d6 points
of damage plus poison and distraction). The swarm whip is able to damage creatures with armor or
natural armor, even if a normal whip could not. It cannot be used to make bull rush, grapple, or
trip attacks, and (unlike a swarm) is subject to a miss chance for concealment and cover.

The whip is immune to all weapon damage, is never staggered or reduced to a dying state by damage,
and is immune to any spell or effect that targets a specific number of creatures (including
single-target spells such as disintegrate). The whip takes half again as much damage from spells or
effects that affect an area, but since it is considered part of your gear, it takes damage only if
you fail a saving throw on a 1 or if it is specifically targeted by an opponent. The whip does not
have a swarm's susceptibility to high winds.

As a standard action, you can transform the whip into a spider swarm (all squares of the swarm must
be within 15 feet of you); thereafter it functions as [summon swarm](ref/spell/summon-swarm). The
spider swarm has 3 hit points and persists in that form for 2 rounds or until the end of this
spell's duration, whichever comes first.
