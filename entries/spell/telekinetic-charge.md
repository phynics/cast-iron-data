+++
id = "ref/spell/telekinetic-charge"
kind = "spell"
title = "Telekinetic Charge"
aon = "SpellDisplay.aspx?ItemName=Telekinetic%20Charge"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "telekinetic_charge", path = "json/spells10.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "247"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["force"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bloodrager", level = 4 },
  { class = "Psychic", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Spiritualist", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one willing creature" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Launches an ally through the air.", publication = "ultimate-combat", page = "219" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 4: Arcanist, Bloodrager, Psychic, Sorcerer, Spiritualist, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one willing creature
Descriptors: force
:::

You telekinetically launch an ally across the battlefield to anywhere within this spell's range.
While moving, your ally is flying just above the ground unless you wish otherwise. Movement from
this spell provokes attacks of opportunity as normal, although you can lift your ally over objects
or out of enemy reach, as long as your ally remains within this spell's range. If your ally lands
adjacent to an opponent, he can spend an immediate action to make a melee attack against that
opponent with a +2 bonus on the attack roll.
