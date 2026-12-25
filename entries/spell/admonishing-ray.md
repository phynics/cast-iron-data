+++
id = "ref/spell/admonishing-ray"
kind = "spell"
title = "Admonishing Ray"
aon = "SpellDisplay.aspx?ItemName=Admonishing%20Ray"
source_ids = ["taldor-echoes-of-glory"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "admonishing_ray", path = "json/spells.json" },
]
access = [
  { who = "ref/faith/sarenrae", strength = "common" },
  { name = "Taldor", strength = "common" },
]
[[sources]]
publication = "taldor-echoes-of-glory"
page = "24"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["force"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "one or more rays" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Ranged touch rays deal 4d6 nonlethal force (max 3). More rays at 7th and 11th level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 2: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: none
Spell resistance: yes
Effect: one or more rays
Descriptors: force
:::

You blast your enemies with rays of nonlethal force. You may fire one ray, plus one additional ray
for every four levels you possess beyond 3rd (to a maximum of three rays at 11th level). Each ray
requires a ranged touch attack to hit and deals 4d6 points of nonlethal damage. This is a force
effect. The rays may be fired at the same or different targets, but all rays must be fired
simultaneously and aimed at targets within 30 feet of each other. The rays hit about as hard as a
punch from a strong adult human, and can knock away unattended objects weighing up to 10 pounds if
that amount of force could normally do so.
