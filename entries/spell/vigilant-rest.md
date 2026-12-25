+++
id = "ref/spell/vigilant-rest"
kind = "spell"
title = "Vigilant Rest"
aon = "SpellDisplay.aspx?ItemName=Vigilant%20Rest"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vigilant_rest", path = "json/spells11.json" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "237"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Antipaladin", level = 3 },
  { class = "Bard", level = 4 },
  { class = "Hunter", level = 3 },
  { class = "Medium", level = 3 },
  { class = "Mesmerist", level = 4 },
  { class = "Occultist", level = 3 },
  { class = "Paladin", level = 3 },
  { class = "Psychic", level = 4 },
  { class = "Ranger", level = 3 },
  { class = "Shaman", level = 4 },
  { class = "Skald", level = 4 },
  { class = "Spiritualist", level = 4 },
  { class = "Witch", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a handful of crushed glass)"
range = "touch"
effects = [
  { label = "Target", value = "1 living creature touched" },
]
duration = "8 hours (D)"
saving_throw = "Will (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Cause a sleeping creature to retain some perception of its surroundings.", publication = "ultimate-wilderness", page = "222" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Antipaladin, Hunter, Medium, Occultist, Paladin, Ranger\
4: Bard, Mesmerist, Psychic, Shaman, Skald, Spiritualist, Witch
Casting time: 1 standard action
Components: V, S, M (a handful of crushed glass)
Range: touch
Duration: 8 hours (D)
Saving throw: Will (harmless)
Spell resistance: yes (harmless)
Target: 1 living creature touched
:::

While the target of this spell is asleep, she retains some of her normal powers of perception. While
she tunes out harmless sounds such as the crackling of the campfire, crickets, or light breezes, she
does not take the normal +10 modifier to the DC of Perception checks she attempts while asleep.

If the target detects a threat or unexplained noise while sleeping, she can wake immediately and
stand up from her sleeping position as a free action.

If the target is roused but returns to sleep during the spell's duration, she falls asleep
immediately and does not count as having her sleep interrupted, even if she engaged in combat while
she was awake.
