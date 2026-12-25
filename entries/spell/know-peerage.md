+++
id = "ref/spell/know-peerage"
kind = "spell"
title = "Know Peerage"
aon = "SpellDisplay.aspx?ItemName=Know%20Peerage"
source_ids = ["ultimate-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "know_peerage", path = "json/spells6.json" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "218"

[fields]
kind = "spell"
school = "divination"
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Medium", level = 1 },
  { class = "Mesmerist", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 1 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (thread from a tabard of livery)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Target uses your Knowledge (nobility) ranks.", publication = "ultimate-intrigue", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Bard, Medium, Paladin, Skald\
2: Arcanist, Cleric, Inquisitor, Mesmerist, Occultist, Oracle, Psychic, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M (thread from a tabard of livery)
Range: touch
Duration: 10 minutes/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Descriptors: mind-affecting
:::

You impart your knowledge of nobility and peerage to the target, allowing her to recognize members
of noble households, differentiate one set of heraldry from another, and otherwise identify who's
who at a royal gala or other noteworthy social event. The target is able to identify noble
individuals, noble family names, and noble crests, signets, heraldry, and other symbols. The target
treats her number of ranks in Knowledge (nobility) as though it were equal to your number of ranks
in Knowledge (nobility), to a maximum of 5 ranks and a minimum of 0. If the target's number of ranks
is greater than yours, she uses her own number of ranks instead. In addition, if the target's new
total skill bonus on Knowledge (nobility) checks is at least +0, she automatically succeeds on all
Knowledge (nobility) checks with a DC of 10 or lower.
