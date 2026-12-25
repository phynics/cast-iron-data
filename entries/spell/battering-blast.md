+++
id = "ref/spell/battering-blast"
kind = "spell"
title = "Battering Blast"
aon = "SpellDisplay.aspx?ItemName=Battering%20Blast"
source_ids = ["dungeons-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "battering_blast", path = "json/spells12.json" },
]
[[sources]]
publication = "dungeons-of-golarion"
page = "33"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["force"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature or unattended object" },
]
duration = "instantaneous"
saving_throw = "Reflex partial (see text)"
spell_resistance = "yes"
summary = { text = "Balls of force deal damage and bull rush foes. Each ball does up to 5d6 damage.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Reflex partial (see text)
Spell resistance: yes
Target: one creature or unattended object
Descriptors: force
:::

You hurl a fist-sized ball of force resembling a sphere of spikes to ram a designated creature or
object. You must succeed on a ranged touch attack to strike your target. On a successful hit, you
deal 1d6 points of force damage per two caster levels (maximum 5d6). For every 5 caster levels you
possess beyond 5th, you gain a second ball of force. A creature struck by any of these is subject to
a bull rush attempt. The force has a Strength modifier equal to your Intelligence, Wisdom, or
Charisma modifier (whichever is highest). The CMB for the force's bull rush uses your caster level
as its base attack bonus, adding the force's Strength modifier and a +10 bonus for each additional
blast directed against the same target. Each sphere of force makes its own separate bull rush
attempt - if multiple spheres strike one target, you make multiple CMB checks but only take the
highest result to determine success. If the bull rush succeeds, the force pushes the creature away
from you in a straight line, and the creature must make a Reflex save or fall prone. This spell
pushes an unattended object struck by it 20 feet away from you, provided it weighs no more than 25
pounds per level (maximum 250 pounds). This spell cannot move creatures or objects beyond your
range. Used on a door or other obstacle, the spell attempts a Strength check to destroy it if the
sheer damage inflicted by the spell doesn't do the job.
