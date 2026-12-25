+++
id = "ref/spell/frozen-note"
kind = "spell"
title = "Frozen Note"
aon = "SpellDisplay.aspx?ItemName=Frozen%20Note"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "frozen_note", path = "json/spells13.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "224"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting", "sonic"]
levels = [
  { class = "Bard", level = 5 },
  { class = "Skald", level = 5 },
]
casting_time = "1 standard action"
components = "V"
range = "personal"
effects = [
  { label = "Target", value = "any number of creatures within area" },
  { label = "Area", value = "30-ft.-radius emanation centered on you" },
]
duration = "concentration (up to 1 round/level); see text"
saving_throw = "Will partial, see text"
spell_resistance = "yes"
summary = { text = "Paralyzes creatures listening to your song.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 5: Bard, Skald
Casting time: 1 standard action
Components: V
Range: personal
Duration: concentration (up to 1 round/level); see text
Saving throw: Will partial, see text
Spell resistance: yes
Target: any number of creatures within area
Area: 30-ft.-radius emanation centered on you
Subschool: compulsion
Descriptors: mind-affecting, sonic
:::

You produce and sustain a single perfect musical note that holds nearby creatures, friend as well as
foe, utterly spellbound until you stop singing. Affected creatures are both paralyzed and oblivious
to their surroundings so long as you maintain the note. Maintaining this note requires your absolute
attention; if you take damage or take any other action, including moving from your current square,
the spell instantly ends. Creatures that succeed in their initial saving throw must make a new one
for each round they spend within the area of the spell until they fail and become captivated.
Creatures with 4 or more Hit Dice greater than your caster level are not affected by this spell.
However, those with 4 or more Hit Dice less than your caster level do not receive a saving throw to
resist it. The note is so clear and flawless that less than extraordinary attempts to avoid hearing
it merely grant targets a bonus on their saving throws. Targets get a +2 circumstance bonus on their
saving throw for each barrier between your voice and their ears. This includes such things as a
creature stopping up its ears with wax, closing all windows and doors in a nearby building, or even
crawling into a barrel and pulling down the top. If a target that had previously made its saving
throw loses the benefit of one or more of its barriers it must immediately make a new saving throw.
Similarly, any target that had previously failed its saving throw gets a new save each time it gains
the protection of a barrier.
