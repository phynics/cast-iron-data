+++
id = "ref/hex/cursed-wound"
kind = "class_option"
title = "Cursed Wound"
source_ids = ["blood-of-the-moon"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "cursed_wound", path = "json/class_ability_hexes.json" },
]
access = [
  { who = "ref/race/skinwalker", strength = "common" },
  { name = "Werecrocodile-kin", strength = "common" },
]
[[sources]]
publication = "blood-of-the-moon"
page = "15"

[fields]
kind = "class_option"
group = "witch-hex"
+++

The following witch hexes are available to skinwalkers, and are most commonly used by
werecrocodile-kin.

The following hexes can be selected by any character capable of using hexes.

The witch can curse a living creature, preventing it from healing completely. For a number of days
equal to 3 + the witch's Intelligence modifier (minimum 1), whenever the victim is the target of a
conjuration (healing) spell or magical healing effect, the caster of the healing effect must succeed
at a caster level check (DC = 11 + the witch's level) to end the hex. If the check fails, the
healing effect functions as normal, except it cannot remove the last 10 points of damage the victim
suffered. Similarly, natural healing, [fast healing](ref/umr/fast-healing), and
[regeneration](ref/umr/regeneration) fail to cure the victim's last 10 points of damage. Thus, the
victim's effective maximum number of hit points is 10 fewer than normal. A successful Will save
reduces the duration of this hex to 1 round. At 5th level, the victim of this hex also takes a -2
penalty on Fortitude saving throws to avoid contracting a disease or poison from an injury. This is
a curse effect and can be removed by [remove curse](ref/spell/remove-curse).
