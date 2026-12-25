+++
id = "ref/umr/gaze"
kind = "rule"
title = "Gaze"
source_ids = ["bestiary-5", "bestiary-6", "bestiary", "bestiary-2", "bestiary-3", "bestiary-4"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "gaze", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "294"
[[sources]]
publication = "bestiary-6"
page = "293"
[[sources]]
publication = "bestiary"
page = "300"
[[sources]]
publication = "bestiary-2"
page = "297"
[[sources]]
publication = "bestiary-3"
page = "295"
[[sources]]
publication = "bestiary-4"
page = "294"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Foes in range save each turn unless not looking. Averting: 50% no save, but it has concealment.", written = true }
+++

## Gaze (Su)

This attack takes effect when foes look at the attacking creature's eyes. The attack can have any
sort of effect; charm, death, and petrification are common. The typical range is 30 feet, but check
the creature's entry for details. The type of saving throw for a gaze attack varies, but it is
usually a Will or Fortitude save (DC = 10 + 1/2 the gazing creature's racial HD + that creature's
Charisma modifier; the exact DC is given in the creature's text). A successful saving throw negates
the effect. A monster's gaze attack is described in abbreviated form in its description. Each
opponent within range of a gaze attack must attempt a saving throw each round at the beginning of
her turn in the initiative order. Only looking directly at a creature with a gaze attack leaves an
opponent vulnerable. Opponents can avoid the need to attempt the save by not looking at the
creature, in one of two ways.

> _Averting Eyes:_ The opponent avoids looking at the creature's face, instead looking at its body,
> watching its shadow, tracking it in a reflective surface, etc. Each round, the opponent has a 50%
> chance to avoid having to attempt a saving throw against the gaze attack. The creature with the
> gaze attack, however, gains [concealment](ref/rule/concealment) against that opponent.
>
> _Wearing a Blindfold:_ The foe cannot see the creature at all (also possible to achieve by turning
> one's back on the creature or shutting one's eyes). The creature with the gaze attack gains total
> concealment against the opponent.

A creature with a gaze attack can actively gaze as an attack action by choosing a target within
range. That opponent must attempt a saving throw but can try to avoid this as described above. Thus,
it is possible for an opponent to save against a creature's gaze twice during the same round, once
before the opponent's action and once during the creature's turn.

Gaze attacks can affect ethereal opponents. A creature is immune to gaze attacks of others of its
kind unless otherwise noted. Allies with a gaze attack might be affected. The creature's allies are
considered to be averting their eyes from the creature with the gaze attack, and have a 50% chance
to not need to attempt a saving throw against the gaze attack each round. The creature can also veil
its eyes, thus negating its gaze ability.

**Format:** gaze

**Location:** Special Attacks
