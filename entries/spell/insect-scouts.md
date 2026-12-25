+++
id = "ref/spell/insect-scouts"
kind = "spell"
title = "Insect Scouts"
aon = "SpellDisplay.aspx?ItemName=Insect%20Scouts"
source_ids = ["spymasters-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "insect_scouts", path = "json/spells14.json" },
]
access = [
  { name = "Ustalav", strength = "common" },
]
[[sources]]
publication = "spymasters-handbook"
page = "29"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Antipaladin", level = 4 },
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 4 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Inquisitor", level = 3 },
  { class = "Psychic", level = 4 },
  { class = "Ranger", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 3 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 round"
components = "S, M (a drop of honey)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "one insect scout/4 levels" },
]
duration = "1d6 hours, plus 1 hour/level; see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Insect scouts grant skill rerolls at one site. Rerolls fade after 1 hour/level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Druid, Hunter, Ranger, Shaman\
3: Arcanist, Inquisitor, Sorcerer, Summoner, Unchained Summoner, Witch, Wizard\
4: Antipaladin, Bard, Psychic, Skald
Casting time: 1 round
Components: S, M (a drop of honey)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1d6 hours, plus 1 hour/level; see text
Saving throw: none
Spell resistance: no
Effect: one insect scout/4 levels
:::

A favorite in the creaking courts of Ustalav, insect scouts summons one or more vermin to
investigate a single location or building you can see. Your scouts must spend 1d6 hours
investigating the target location, but need no oversight. When done, they return unerringly to you
with their findings, traveling up to 1 mile per caster level you have to rejoin their master. Each
insect's size is Fine. Each insect has 1 hit point, AC 20 (+2 Dexterity, +8 size), a movement speed
of 5 feet, a climb speed of 5 feet, and a fly speed of 20 feet (perfect maneuverability). The
insects use your saving throw bonuses, have a total Perception skill bonus equal to 5 + 1/2 your
caster level, and can't attack. Because of their incredibly small size and magical nature, they can
attempt Stealth checks to avoid being noticed even if they lack a source of cover or concealment,
and they have a total Stealth skill bonus equal to 18 + 1/2 your caster level.

Each scout that returns passes along memories of specific structural flaws, defenses, and alarms,
granting you the ability to reroll one failed skill check per scout, as long as the skill check
involves that specific location's layout, such as a Stealth check to sneak in, a Disable Device
check to silence an alarm, or a Perception check to notice a trap. If even one scout returns, you
also gain a rough understanding of the building's layout (at least, any portions your scouts could
access). All insight (and the associated rerolls) fades 1 hour per caster level you have after the
scouts return. Your insects remember nothing about creatures, and so provide no information about
guardians or any conversations they may overhear.
