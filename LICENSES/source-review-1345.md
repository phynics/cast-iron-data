# Source review for the Golden Release

29 December 2026 · [Cast Iron #1345](https://github.com/phynics/cast-iron/issues/1345)
Baseline [data v1.2.0](https://github.com/phynics/cast-iron-data/tree/8e81ad1b860189d9b4df38daa0831ef7370b4811)
and [app v1.8.0](https://github.com/phynics/cast-iron/tree/e2cac7c5377b39985900c685cf9bd46649226f01).
Counts below describe that baseline before these corrections. Keep the ticket open for the
remaining wording checks and review of the actual packages.

## Hodgepodge from the Grand Lodge!

[Paizo published both prestige archetypes in the article](https://paizo.com/blog/hodgepodge-from-the-grand-lodge)
by Luis Loza on 20 May 2019. Only two entries cite this publication. Both already use
`legal#community-use` alone. The earlier decision retained an Open Game License basis
for other entries. The baseline contains no such entries.

Compare the two bodies under `entries/pclass/` to the article's Prestige Archetypes section.
Strip internal link destinations, keep their visible labels and compare lowercase words in
order, ignoring punctuation. The unmatched paragraph in each case is a class and progression
summary present in [Pathfinder Data 1e](https://github.com/jasontankapps/pathfinder-data-1-e/blob/08ea71f24375908d0190c822fd1fd080797667a9/json/prestige_classes.json)
but absent from the article. Remove these two summaries. Keep the typed class relationships.

| Entry | Dataset line | Matching words before | Matching words after |
|---|---:|---:|---:|
| Deadeye Devotee (Arcane Archer) | 233 | 310 of 332 | 310 of 310 |
| Thought Thief (Arcane Trickster) | 333 | 293 of 315 | 293 of 293 |

Apply the project's [blog decision](https://github.com/phynics/cast-iron/issues/36#issuecomment-6974127110)
to the remaining article text. Record Community Use alone for the publication and remove
the associated pending Section 15 title together. Retain the author credit, publication ID,
share slot 439 and both permanent entry IDs. The post supplies no Section 15 text to add.
Review the [policy](https://paizo.com/licenses/communityuse), required notices, contact
information and free access for each distribution. This comparison establishes origin only.

## Editorial notes

The [original inventory](https://github.com/phynics/cast-iron/blob/v1.8.0/docs/research/editorial-footnotes.tsv)
describes an older corpus. Match by entry ID, anchor and normalized text hash using the
[original parser](https://github.com/phynics/cast-iron/blob/v1.8.0/scripts/editorial-footnotes-nested.py).
For the [scan outside footnotes](https://github.com/phynics/cast-iron/blob/v1.8.0/docs/research/editorial-notes-outside-footnotes.tsv)
use entry ID and text hash. A moved line or changed key alone cannot prove a removal.
These scans do not detect every possible unmarked insertion.

- 693 footnote blocks in 515 entries. 667 match the old inventory, including 181 bonus
  feat legends. None match the old removal list. The 26 other blocks are 16 spell markers,
  four Combat Styles prerequisites and six faith conditions. Retain the markers and sourced
  conditions. The corresponding data commits are `1d0463e66`, `4c01da654`, `664799cec`
  and `0f251d9cf`.
- 27 matches outside footnotes in 26 entries. 26 are previously identified book prose.
  Storykin also appears in *Plane-Hopper's Handbook*, p. 31. Retain all 27.
- [Data #123](https://github.com/phynics/cast-iron-data/pull/123) removed 60 footnotes
  and 15 paragraphs after restorations. The Tavern Toolbox plug and compiled Age lists
  are gone. Age retains the aging legends. [Data #644](https://github.com/phynics/cast-iron-data/pull/644)
  removed the extra Maniac Hand statistics and their editorial assumptions.
- Four Animated Object references left unverified in [data #113](https://github.com/phynics/cast-iron-data/pull/113)
  have print support in *The Twice-Damned Prince*, pp. 68–69, and *Haunting of Harrowstone*,
  pp. 80–81. Keep the structured citations and historical exclusion record.

### Five pointers corrected here

| Entry and footnote | Evidence | Disposition |
|---|---|---|
| Making Basic Treasure Interesting, b | *GameMastery Guide*, p. 110 names the dictionary. [The dataset](https://github.com/jasontankapps/pathfinder-data-1-e/blob/08ea71f24375908d0190c822fd1fd080797667a9/json/rules_gm03.json#L815) adds a Wikipedia pointer. | Keep the book title in the paragraph. Replace the pointer with the printed source citation at the existing anchor. |
| Bone, Jade, Stone and Wood Idol, s | *What Lies in Dust*, pp. 82–85 describes Share Abilities. [The dataset](https://github.com/jasontankapps/pathfinder-data-1-e/blob/08ea71f24375908d0190c822fd1fd080797667a9/json/monsters14.json#L920) adds navigation instructions. | Retain the ability name, footnote anchors and marked spells. Remove the navigation prose. |

### Twelve paraphrases checked against print

The earlier inventory marked these footnotes for retention without a text match in the
reference sites. The following checks used the printed pages. Keep the original targets
and the printed limits on each choice. The page references identify the source of each
condition in a combined list. They do not make every book a printing of that list.

#### Improved Familiars

- **c** · *Bestiary 5*, p. 57 gives the level and feat for choosing a clockwork familiar.
  Its construction section describes how to make one. Neither the feat rule there nor
  the construction section makes crafting a prerequisite for the feat.
  Omit that extra requirement and record the omission in the ledger. Keep the explicit
  self-creation requirement for the homunculus in **h** (*Core Rulebook*, sixth printing,
  p. 127).
- **t** · *Core Rulebook*, p. 127 permits other celestial and fiendish animals from the
  standard list. *Ultimate Magic*, second printing, p. 251 includes entropic and resolute
  animals in the same provision. *Heroes from the Fringe*, p. 17 gives a separate
  option for casters with ties to the fey. Keep the comparison with celestial and
  infernal familiars and the restriction to living creatures.
- **e** · Apply each marked alignment to the caster. The specific conditions below
  take precedence over the general one-step allowance for these choices.
- **n** · *Bestiary 4*, p. 220 gives the true neutral, 7th-level Improved Familiar route.
  *Plane-Hopper's Handbook*, p. 16 describes the duskwalker's fledgling and when to
  use nosoi statistics. Link to Personal Chronicler for its own level and repeat-feat
  conditions. A duskwalker with another way to obtain a familiar can qualify at level
  5. Without one, the feat can be taken a second time from level 7.
- The separate pyrausta summary in **p** follows *Legacy of Dragons*, p. 27.
  Keep the loss of both fast healing and heart of flame.

| Familiar marked **e** | Caster | Source |
|---|---|---|
| Sootwing bat | Evil, level 5 | *Monster Codex*, p. 88 |
| Isitoq | Evil, level 5 | *Bestiary 4*, p. 159 |
| Seru | Evil, arcane caster level 7 | *Monster Codex*, p. 208 |
| Shadow drake | Evil, level 7 | *Bestiary 4*, p. 80 |
| Pooka | Non-lawful, level 7 | *Bestiary 4*, p. 216 |
| Nehushtan | Good, level 7 | *Scourge of the Godclaw*, pp. 86–87 |
| Familiar automaton | Lawful, level 7 | *Construct Handbook*, p. 24 |

#### Faith and other rules

| Entry and footnote | Printed page | Disposition |
|---|---|---|
| Gozreh, w | *Inner Sea Gods*, p. 75 | Choose water transmission when preparing whispering wind. The prior line described recipients instead. |
| Iapholi, m | *Midwives to Death*, p. 75 | Limit the form to a magical beast. |
| Urgathoa, n | *Inner Sea Gods*, p. 163 | Preserve the necromancer requirement on the wizard rows. The sorcerer rows are separate. |
| Ydersius, s | *Sanctum of the Serpent God*, p. 71 | Preserve the snake or serpent limit on all three forms. |
| Miscellaneous Actions, 2 | *Core Rulebook*, p. 203 | Separate readying from performing the action. Only the latter can provoke. |
| Overland Movement, 1 | *Core Rulebook*, p. 174 | Correct the plural and supply the p. 171 carrying capacity reference. |
| The Cosmic Caravan, c | *Occult Mysteries*, p. 37 | Keep the reroll and both neighbors of the new result. |
| Detect Evil, e | *Core Rulebook*, p. 266 | Direct undead and outsiders to their own rows. |

#### Three short notes traced to print

The earlier review found these rules on Archives of Nethys. The summaries now follow
the printed passages below. These citations support the footnotes. They do not establish
all the class listings in the surrounding tables.

| Entry and marker | Printed source | Scope |
|---|---|---|
| Geryon, r | *Scourge of the Godclaw* (#107), p. 72 | The reptile restriction applies to both Speak with Animals and Animal Messenger. The passage names clerics. The warpriest listing comes from Archives of Nethys. |
| Shelyn, p | *Inner Sea Gods*, p. 147 | Charm Animal is a 2nd-level class spell for every priest of Shelyn. |
| Ydersius, f | *Sanctum of the Serpent God* (#42), p. 71 | Venomous Bolt changes the appearance of the arrow or bolt. The spell otherwise works as usual. |

#### Repeated legends

The 61 Acolyte of Apocrypha labels keep the trait requirement and link. *Divine
Anthology*, pp. 22–27 gives the trait and its subdomain conditions. *The Flooded
Cathedral*, pp. 72–73 marks Portal for Onos and Self-Realization for Scal. The 17 spellbook
legends identify spells from the creator's specialty school as described in *Ultimate
Magic*, p. 121. These are checks of the legends. They do not establish that every
individual deity or spell in the surrounding tables is correct.

### Package review still required

Verify the actual website and Prepared packages after the next corpus pin. The source
bundle needs a separate review. The append-only ledger retains 228 historical #109
rows marked `Text:`, plus other import excerpts. Some app research files also preserve
old wording. The compiler replaces ledger descriptions with public labels in the reader.
That filtering does not extend to the source trees. Keep the rebuild kit private until
its contents and any proposed host have been reviewed.

## Print checks against v1.2.2

30 December 2026 · [Data #724](https://github.com/phynics/cast-iron-data/issues/724)

* Boarded in Mediogalti begins on p. 9 of *Serpent’s Skull Player’s Guide*. Its poison
  explanation continues on p. 10. Keep the explanation.
* *Path of the Hellknight* p. 10 describes the Order of the Chain. The panel on p. 15
  names different orders in its heading and introduction. Retain the note explaining
  the discrepancy.
* *Inner Sea Faiths* p. 50 and *Inner Sea Gods* p. 177 restrict both Groetus confusion
  spells to clerics with the Madness or Void domain. *Pathfinder* #64 p. 73 agrees.
  The [Archives of Nethys spell rules](https://aonprd.com/DeityDisplay.aspx?ItemName=Groetus)
  list warpriests alongside clerics for Fear and give the cleric restriction on the other
  two spells. The warpriest reading of Fear comes from that listing. The checked print
  passages describe clerics.
* The introduction to Sorcerer Bloodlines follows *Core Rulebook* p. 71. *Ultimate Magic*
  p. 70 and the Stormborn entry spell the mutation name Aerial. Keep the existing
  Stormborn heading anchor so saved links still work.

These indexes combine material from several books. The citations identify the passages
behind each row. They do not establish that a book prints the assembled index.

## Hellknight Orders index

[Data #726](https://github.com/phynics/cast-iron-data/issues/726)

The fourteen descriptions in the earlier index match the
[Pf Data record](https://github.com/jasontankapps/pathfinder-data-1-e/blob/08ea71f24375908d0190c822fd1fd080797667a9/json/class_abilities2.json)
and the [Archives of Nethys index](https://aonprd.com/HellknightOrders.aspx) after
normalizing case and punctuation. Neither index establishes who wrote those summaries.
The comparison with *Inner Sea World Guide* and *Path of the Hellknight* found no complete
match for any of them. We replaced the descriptions with short reading aids based on the
individual orders. The entry keeps the imported record reference, order links and sequence.

* *Inner Sea World Guide* p. 279 provides class context. See *Path of the Hellknight*
  pp. 6 and 62 for disciplines and the reckoning for Hellknight Obedience.
* *Path of the Hellknight* describes Chain, Gate, Godclaw, Nail, Pyre, Rack and Scourge
  on pp. 10, 16, 22, 28, 34, 40 and 46 respectively.
* The same book covers Coil on p. 52, Crux and Glyph on p. 53, Pike and Scar on p. 54,
  and Torrent and Wall on p. 55.

## Sorcerer Bloodlines index

[Data #726](https://github.com/phynics/cast-iron-data/issues/726)

The introduction follows *Core Rulebook* p. 71. We summarized the Wildblooded rules
from *Ultimate Magic* p. 70. The imported index remains credited in the entry.

Of 51 descriptions, 47 match printed passages or extracts after accounting for
typography and punctuation. The prose for Imperious and Kobold Sorcerer also matches.
The index now identifies the racial sections where they appear. Placement alone
does not establish the wording of the imported “Only” labels. The linked entries
still list Human and Kobold as prerequisites. We rewrote the Daemon and Martyred
summaries from the cited entries. The martyr died for her own beliefs.

### Bloodline descriptions

* *Advanced Player's Guide* p. 136 for Aquatic, Boreal, p. 137 for Deep Earth, Dreamspun, p. 138 for Protean, Serpentine, p. 140 for Shadow, Starsoul, p. 141 for Stormborn, Verdant.
* *Advanced Race Guide* p. 75 for Imperious, p. 134 for Kobold Sorcerer.
* *Blood of Angels* p. 29 for Martyred.
* *Blood of Fiends* p. 29 for Daemon.
* *Blood of the Ancients* p. 6 for Vestige.
* *Blood of the Beast* p. 16 for Naga.
* *Champions of Balance* p. 21 for Impossible.
* *Core Rulebook* p. 72 for Aberrant, Abyssal, p. 73 for Arcane, p. 74 for Celestial, Destined, p. 75 for Draconic, Elemental, p. 76 for Fey, Infernal, p. 77 for Undead.
* *Distant Realms* p. 62 for Astral.
* *Dragon Empires Primer* p. 28 for Oni.
* *Elemental Master's Handbook* p. 6 for Salamander.
* *Haunted Heroes Handbook* p. 19 for Possessed.
* *Heroes of Golarion* p. 10 for Unicorn, p. 24 for Phoenix.
* *Legacy of the First World* p. 21 for Shapechanger.
* *Monster Codex* p. 80 for Ghoul.
* *Occult Adventures* p. 124 for Ectoplasm, p. 125 for Psychic.
* *Orcs of Golarion* p. 14 for Orc.
* *Pathfinder #29: Mother of Flies* p. 29 for Pestilence.
* *People of the River* p. 19 for Nanite.
* *People of the Sands* p. 23 for Div.
* *Potions and Poisons* p. 7 for Scorpion.
* *Qadira, Jewel of the East* p. 19 for Solar.
* *The Harrow Handbook* p. 28 for Harrow.
* *Ultimate Magic* p. 66 for Accursed, Djinni, p. 67 for Efreeti, Maestro, p. 68 for Marid, Rakshasa, p. 69 for Shaitan.

### Wildblooded mutations and their base bloodlines

Each name corresponds to a heading in the linked bloodline. Stormborn retains
the historical fragment `sec-arial-wildblooded-mutation` for Aerial.

* *Blood of the Elements* p. 15 for Lifewater (Elemental), Shahzada (Marid).
* *People of the River* p. 11 for Dark Fey (Fey), Retribution (Martyred).
* *Ultimate Magic* p. 70 for Brutal (Abyssal), Bedrock (Deep Earth), Anarchic (Protean), Aerial (Stormborn), p. 71 for Empyreal (Celestial), Karmic (Destined), Linnorm (Draconic), Pit-Touched (Infernal), Envenomed (Serpentine), Groveborn (Verdant), p. 72 for Seaborn (Aquatic), Sage (Arcane), Rime-Blooded (Boreal), Primal (Elemental), Sanguine (Undead), p. 73 for Warped (Aberrant), Visionary (Dreamspun), Sylvan (Fey), Umbral (Shadow), Void-Touched (Starsoul).
