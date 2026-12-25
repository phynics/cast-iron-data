+++
id = "ref/spell/signifers-rally"
kind = "spell"
title = "Signifer's Rally"
aon = "SpellDisplay.aspx?ItemName=Signifer%27s%20Rally"
source_ids = ["cheliax-empire-of-devils"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "signifers_rally", path = "json/spells9.json" },
]
access = [
  { name = "Cheliax", strength = "common" },
]
[[sources]]
publication = "cheliax-empire-of-devils"
page = "23"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["teleportation"]
descriptors = ["evil"]
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Cleric", level = 7 },
  { class = "Oracle", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 standard action"
components = "V, S, M (100 gp worth of bloodstone for every ally teleported)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one willing ally/5 levels" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Teleport 1 willing ally per 5 levels to your side. Each ally may accept or refuse.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 7: Arcanist, Cleric, Oracle, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (100 gp worth of bloodstone for every ally teleported)
Range: medium (100 ft. + 10 ft./level)
Duration: instantaneous
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one willing ally/5 levels
Subschool: teleportation
Descriptors: evil
:::

You teleport up to one ally per five caster levels to your location. You determine which allies you
want to teleport at the time of casting; these allies have 1 round to decide to allow or refuse your
spell, and they teleport immediately upon accepting. Allies are teleported as if you had cast
teleport on them (your current location is at least "studied carefully" for this purpose), appearing
in a puff of brimstone in a space adjacent to you. If you are in combat and your allies were not,
your allies may roll initiative upon arrival but are not considered flat-footed even though they
have not taken any actions. The spell does not function in areas warded against intrusion by evil
creatures (such as a [magic circle against evil](ref/spell/magic-circle-against-evil) effect).
