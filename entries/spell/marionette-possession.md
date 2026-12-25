+++
id = "ref/spell/marionette-possession"
kind = "spell"
title = "Marionette Possession"
aon = "SpellDisplay.aspx?ItemName=Marionette%20Possession"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "marionette_possession", path = "json/spells6.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "228"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, F (a piece of paper with the target's name)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one willing creature" },
]
duration = "10 minutes/level or until you return to your body"
saving_throw = "Will negates (see text)"
spell_resistance = "yes"
summary = { text = "As magic jar, but limited to line of sight.", publication = "ultimate-magic", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 3: Alchemist, Arcanist, Investigator, Mesmerist, Psychic, Sorcerer, Summoner, Unchained Summoner, Witch, Wizard
Casting time: 1 standard action
Components: V, S, F (a piece of paper with the target's name)
Range: medium (100 ft. + 10 ft./level)
Duration: 10 minutes/level or until you return to your body
Saving throw: Will negates (see text)
Spell resistance: yes
Target: one willing creature
:::

You project your soul out of your body and into the body of a willing creature. This possession is
blocked by [protection from evil](ref/spell/protection-from-evil) or a similar ward. The target's
soul shares its body with you; it is helpless but can still use its senses. You and the target's
soul can communicate telepathically as if using a common language.

You keep your Intelligence, Wisdom, Charisma, level, class, base attack bonus, base save bonuses,
alignment, and mental abilities. The body retains its Strength, Dexterity, Constitution, hit points,
natural abilities, and natural attacks (such as a bite or sting). A body with extra limbs does not
allow you to make more attacks (or more advantageous two-weapon attacks) than normal. You can't
choose to activate the body's extraordinary, spell-like, or supernatural abilities.

As a standard action, you can return to your own body, ending the spell. While your soul is
possessing the target, your body is helpless. If the host body is slain, you return to your own body
if it is within range, and the life force of the host departs (it is slain). If the host body is
slain beyond the range of the spell, both you and the host die. Any life force with nowhere to go is
treated as slain.
