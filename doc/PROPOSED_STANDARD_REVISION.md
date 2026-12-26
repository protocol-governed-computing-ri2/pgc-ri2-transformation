# Proposed standard revision `v2`

This proposal gathers every change RI-2 asks of the Open PGC Standard. It grows while RI-2 finishes
`web_mail`. When `web_mail` shows that RI-2 is ready for release, the owner cuts one revision, `v2`,
which supersedes `v1` and is fully aligned with RI-2. RI-2 then cites `v2`.

It is written in the form of the standard's `revisions.md`, so the owner can carry each change into
that record and into `spec/` as written. Changes 1 to 9 are drafted, and the standard's branch
`v2-draft` carries them, together with a restatement of Parts I to VII in plain, active wording that
changes no obligation. Change 19 is drafted here, and the branch does not carry it yet. §"Changes
still to draft" lists what RI-2 has found and not yet written up. Changes 20 to 23 wait there until
RI-2 implements its new model.

## Why

**Today every artifact carries a version.** The envelope requires a `version` field (`2c` §6). A
change of meaning must be a new identity (ID-5), so an artifact's name ends in `_V<n>`, and each
change makes a new name and a supersession (`4e`). In RI-2 that rule shows three costs:

- **Every change ripples through names.** Changing one kind definition renames it, and every artifact
  that names it must change too, though their meaning stays the same.
- **The version says less than the snapshot already says.** A sealed snapshot is immutable, and its
  identity covers every constituent (SN-1, SN-2). Inside one snapshot, an identity already names
  exactly one semantic object (ID-4, SN-3). The `_V<n>` suffix repeats what the snapshot pins.
- **A counter invites error.** KV-8 exists only to stop a version from rising without a change of
  meaning. Both RI-2 refusals behind it check a number against a canonical form that already decides
  the question.

**Changes 1 to 5.** An artifact keeps its identity when its meaning changes. The new meaning arrives
in a new snapshot. Each snapshot names the snapshot it replaces. A comparison of the two snapshots'
canonical forms determines which artifacts changed meaning. Any reference made from outside a
snapshot names that snapshot. The snapshot is then the one thing people version, as the standard's
own `VERSION` is for the family.

## `v2` supersedes `v1`

**Predecessor:** `v1`.

**In sum.** Six obligations are added: ID-16, SU-13, EX-19, EX-20, EX-21 and IB-16. Six
obligations change: ID-5, KV-8, SU-11, NP-9, EX-11 and the envelope rule of `2c` §6. Two definitions in
`1a` are corrected. The envelope loses one element, `version`. A claim discharged
against `v1` keeps standing against `v1` (SU-10, `0z` §5.1).

### Change 1 — an artifact keeps its identity when its meaning changes

**Documents:** `1a` (the terms *artifact* and *version*); `4c` §2.4 and §9 (ID-5 revised); `4e` §7
and §11 (SU-11 revised).

**Occasioned by** the cost of renaming every artifact on every change of meaning, and by the
snapshot already pinning each artifact's meaning.

**What changes.**

- ***Version* is redefined in `1a`:** "A declared identifier of a snapshot's content. A change of
  meaning in any artifact is a new snapshot. The artifact keeps its identity, and the snapshot that
  holds it fixes its meaning."
- **The term *artifact* in `1a` loses "versioned".** It reads: "Things are governed, superseded and
  referenced one artifact at a time, and versioned one snapshot at a time."
- **`4c` §2.4 becomes "Identity and snapshot".** An identity names an artifact across snapshots.
  Within one snapshot, it names exactly one semantic object (ID-4). Two snapshots may hold different
  semantic objects under one identity. Their canonical forms tell them apart.
- **ID-5 is revised:** "A change of declared semantics MUST arrive in a new snapshot, and that
  snapshot MUST name the snapshot it replaces (§2.4, SU-13)."
- **SU-11 is revised:** "An amendment MUST NOT change an artifact's declared semantics within one
  snapshot. Such a change MUST arrive in a new snapshot (§7, ID-5)."
- **`4e` §7 keeps both acts.** A designer still supersedes one identity with another when the old
  name must go, such as when one artifact splits in two. That supersession stays declared, and SU-1
  to SU-10 still govern it.

**What it invalidates.**

- **Nothing that a `v1` realization did becomes wrong in itself.** A realization may still give a
  changed artifact a new identity and supersede the old one. `v2` stops requiring it.
- **A claim that named an artifact by identity alone, from outside a snapshot,** no longer names one
  meaning. Change 4 closes that gap.

### Change 2 — the envelope carries no version

**Documents:** `2c` §6 (the envelope table) and §6.1.

**Occasioned by** Change 1. A version field would count changes the snapshot already records.

**What changes.**

- **The envelope carries identity, classification and the governance assertion.** The `version` row
  leaves the table.
- **MB-5 is unchanged:** the envelope stays closed. An envelope that still carries `version` holds an
  unrecognized element, and a realization refuses it (§11).

**What it invalidates.** Every artifact that declares `version` must drop it before a `v2` claim. A
`v1` claim is unaffected.

### Change 3 — a change of meaning is read from canonical forms, never from a counter

**Documents:** `2d` §8 and §10 (KV-8 revised).

**Occasioned by** Change 2. With no version field, KV-8 has nothing to guard. The rule behind it
stays: a representation change is not a semantic change.

**What changes.**

- **KV-8 is revised:** "A realization MUST determine whether an artifact's semantics changed by
  comparing its canonical forms in the two snapshots. A representation change leaves the canonical
  form, and so the semantics, unchanged (§8, MB-3)."
- **`2d` §8 drops the sentence about incrementing a version.** The paragraph on regenerating
  integrity values and attestations stays.

**What it invalidates.** Nothing. A realization that never raised a version without a change of
meaning already met the new KV-8.

### Change 4 — a reference from outside a snapshot names the snapshot

**Documents:** `4c` §6 and §9 (**ID-16** added); `6a` §9 and §12 (NP-9 revised); `0z` §2 (the Identity range
becomes ID-1 … ID-16).

**Occasioned by** Change 1. An identity alone names one meaning only inside one snapshot. Evidence,
claims and attestations live outside it.

**What changes.**

- **ID-16 is added:** "A reference from outside a snapshot to an artifact MUST name the snapshot
  that holds it, together with the artifact's identity (§6)."
- **NP-9 is revised:** "A profile MUST have an identity. A claim MUST name the profile together with
  the snapshot that holds it, so a change to the profile's obligations is a new claim target (§9)."
  `6a` §9 keeps its reason: a checker must be able to obtain exactly the profile a system claimed.
  The snapshot identity now carries that guarantee.

**What it invalidates.** A record or claim that names an artifact or profile without its snapshot
does not conform to `v2`. A realization whose records already name the snapshot, as RI-2's do,
conforms already.

### Change 5 — each snapshot names the snapshot it replaces

**Documents:** `4e` §3, §9 and §11 (**SU-13** added); `0z` §2 (the Supersession range becomes
SU-1 … SU-13).

**Occasioned by** Change 1. A change of meaning is now visible only between two snapshots, so the
relation between them must be declared, never inferred.

**What changes.**

- **SU-13 is added:** "A snapshot that replaces another MUST name it, and the relation MUST be
  declared on the successor. The artifacts whose canonical forms differ between the two MUST be
  determined from the two snapshots, never declared by hand (§3, §9)."
- **`4e` §9 gains one sentence:** "A snapshot supersedes the snapshot it replaces in the same way a
  revision of this family supersedes its predecessor."

**What it invalidates.** A realization that seals a later snapshot with no named predecessor does
not conform to `v2`.

### Change 6 — two definitions in `1a` agree with the rules

*PGC* reads "explicit, machine-consumable declarations, sealed into versioned snapshots", after
Change 1. *Construction* "admits" rather than "discovers", as GC-4 requires.

### Change 7 — a store declares its entities and their relations (laws S1 and S3)

**Documents:** `3a` §6.3 (new), **EX-19** and **EX-20** added; `6c` §5; `0z` §2.

- **EX-19:** "A governed store MUST declare each kind of entity it holds, with a closed set of typed
  fields and the fields that identify an entity. Every transition MUST leave those identifying
  fields unchanged."
- **EX-20:** "Each relation between stored entities MUST name the two declared kinds of entity it
  joins and state its cardinality."

### Change 8 — a declared lifecycle is coherent (law S4)

**EX-21:** "Where a store declares a lifecycle, every declared state MUST be reachable from an
initial state, and every state that is not final MUST have a declared transition out of it."

### Change 9 — authority reaches the record (law G3)

**Documents:** `5a` §6, **IB-16** added; `0z` §2.

**IB-16:** "Where an interaction names a record of governed state, its context requirements MUST
cover authority over that record, and execution MUST refuse a caller who lacks it."

### Changes 10 to 13 — a proposal names its principal, and admission rests on standing

**Documents:** `1a` §3.2 and §5 (*principal*, *standing*), `1b` (**SM-13**), `1c` (**AI-18**), `2e`
§3.6 (**CA-13**, CA-1 revised), `3e` §3.1 and §9 (EV-1 and EV-15 revised), `5a` §6, `5b` §11, `6a`
§7, `7b` §9 (**CD-18**).

**Occasioned by** RI-2's genesis. Its inspector answered any local process through `127.0.0.1`,
though the profile reads `operator_only`. `v1` held that reachability is not permission, and named
no principal and no rule for an established closure that supplies no rule.

**SM-13:** "Every proposal MUST name its principal. A realization MUST admit a proposal only where
its closure gives that principal standing. Otherwise the determination MUST be `refuse`."

### Considered, and left unchanged

- **K2** is already EX-8: every change to governed state is a transition the declarations determined.
- **N1** is a naming convention that kinds define and enforce, which `2c` §6.1 permits. It stays a
  property of RI-2's kind definitions.

## What RI-2 already does ahead of `v2`

RI-2 runs ahead of the standard. It implements Changes 1 to 3 before the cut. Changes 4 and 5
held already, and so did Changes 7 to 9, which state laws RI-2 enforced first. RI-2 implements
Changes 10 to 13 with them (D45).

| Area | Change |
|---|---|
| Names | No identity carries a `_V<n>` suffix: not in the registries, the generators or the lane map |
| Envelope | No envelope carries `version`. `PPCN_MACHINE_BLOCK` defines the envelope without it, and each kind definition states which changes change an artifact's meaning |
| Construction | A candidate that keeps a baseline identity with another canonical form is an amendment, and replaces that artifact. Construction then judges the whole resulting package again, and refuses the proposal when any artifact no longer holds |
| Refusals | `version_raised_without_semantic_change` and `identity_kept_while_canonical_form_changed` retired. `reference_to_superseded_identity` stays, because SU-5 still governs supersession between two identities |
| Constitutions | Rows ID-5, KV-8, SU-11 and NP-9 carry the gap `revised_in_v2`. Rows ID-16, SU-13, EX-19, EX-20, EX-21 and IB-16 carry the gap `added_in_v2`. Each row's reason names its change and states the rule RI-2 keeps |
| Standing | The profile declares `proposers` and `read_surface.readers` (A-24 to A-26). Construction refuses a proposer the profile leaves out (SM-13). The inspector refuses a reader without standing, and writes a `read` record of every read and refusal. Rows SM-13, AI-18 and CA-13 hold now, with no gap. CD-18 needs no row, since `7b` is not restated |
| Evidence | Every record already names its snapshot. A read record also names its reader's class and the field that gave it standing |

## What RI-2 changes when `v2` is cut

| Area | Change |
|---|---|
| Constitutions | Rows ID-5, KV-8, SU-11 and NP-9 restate the new text, and rows ID-16, SU-13, EX-19, EX-20, EX-21 and IB-16 drop their gap. The census reads the new ranges |
| Release | Each release lists the artifacts whose canonical forms differ from its predecessor's, and the verifier works out the same list (P3) |

## The cost

**Two meanings of one artifact can no longer sit in one snapshot.** Under `v1`, a domain could keep
using `PPKC_WORKFLOW_V0` while another moved to `PPKC_WORKFLOW_V1`. Under `v2`, the designer gives the
second meaning a new name and supersedes the first, or moves every user at once. RI-2 has never kept
two meanings side by side, and whole-package re-admission favors moving everyone at once.

### Changes 14 to 18 — composition across domains (to draft)

**Occasioned by** RI-2's slices 3 and 3g. `regression_suite` composes six domains through sealed
manifest versions, and three events cross between them. `v1` names federation only as a relation
among distinct authorities, and leaves open whether it is also a governed subject (`2b` §10, `2e` §9).

| Change | Documents | Rule RI-2 proposes |
|---|---|---|
| 14 · Composition and federation | `1a`, `2b` §7.2 and §10, `2e` §9, `6c` §7 | A **composition** joins domains through a sealed manifest. It becomes a **federation** when its members answer to distinct authorities, and each member's authority accepts the manifest. Each domain names in its own profile the federations that may compose it, so it seals before any manifest that lists it. This answers `2b` §10: federation stays a relation, and the manifest is the governed subject that records it. RI-2 holds it as F6, and counts the authorities. `regression_suite` answers to three: the domains authority, `web_wallet`'s and `web_shop`'s |
| 15 · A published event is a declaration | `6c` §7 (DP-8), `3a` | A domain that lets other members depend on an event MUST declare it published. A subscriber MUST depend only on a published event, and only on the values it declares it carries (RI-2's F3) |
| 16 · The manifest is the only path across | `1c`, `3a` §6.2 | An event MUST cross from one domain to another only along a subscription a sealed manifest lists. The receiving domain's own governance MUST authorize what the event starts. Reach never does (RI-2's F4 and the relay) |
| 17 · An erasable value never crosses | `3e`, `6c`, `3a` §8 | A change MUST declare the fields it erases. An event MUST NOT carry a field a change erases. The trail keeps every event, and an event crosses into other members' trails, so this rule keeps every erasable value in its source's record. Forgetting crosses only as an event that carries an identifier. RI-2 holds it as P1 and V4 |
| 18 · A manifest version is a snapshot with a predecessor | `4e`, Change 5 | Each manifest version MUST seal on the version it replaces, as each snapshot names its predecessor. RI-2 numbers a version by the federation's change, and refuses any other baseline (F5) |

**Found while building, and left to RI-2:** a constitution row's requirement is its position, so a
new rule renumbered rows that sealed behavior named. RI-2 bands the numbers (D96). A stable
requirement, assigned once and never reused, would fix the cause, in the spirit of Change 1.

### Change 19 — an event starts a run only along a declared path

**Documents:** `3a` §8 and §15 (EX-11 revised).

**Occasioned by** event paths. In RI-2 a workflow may declare that it waits on an event, and a grant
admits the start. `3a` §8 already lets later activity arise "from a declared interaction". EX-11
says, without that condition, that an event must not trigger execution. The two read as a conflict.

**What changes.**

- **EX-11 is revised:** "An event MUST NOT by itself trigger execution. A run MAY begin on an event
  only along a start path its receiver declares, under a grant the receiver's governance admits. The
  determination to start MUST rest on that path, that grant and the current governed state (§8)."
- **`3a` §8 replaces "No subscription exists by which recording something causes something else to
  happen"** with "Recording an event causes nothing. A subscription is a declared interaction. It
  delivers the event to a receiver, and the receiver's own governance decides whether a run starts."

**What stays.** An event is still evidential, and it still governs nothing. The reason in §8 holds:
history never becomes a rule. The event supplies the occasion and its declared values. The
receiver's declarations and the current state decide. EN-13 and EV-4 stay as they are, because no
determination reads the evidence record of an earlier one.

**What it invalidates.** Nothing that conforms to `v1`, where no event starts a run. Change 16 adds
the manifest's permission when an event crosses between members.

## Changes still to draft

Changes 7 to 9 give the coherence laws S1, S3, S4 and G3 their requirement text. K2 and N1 need
none. Four editorial changes wait to be drafted, from writing the constitution rows: one
requirement format in every part, a title on every requirement, a table of the decisions each part
leaves to a profile, and the evidence for the parked provenance ruling.

### Changes 20 to 23 — bindings, grants, the model's own rules, and the model itself (planned)

**RI-2 implements these first.** The drafting starts from what RI-2 then holds, so the standard changes
once. Until then, each rule RI-2 adds ahead of the standard is a constitution row that names its change
here.

| Change | Documents | What RI-2 will propose |
|---|---|---|
| 20 · A category for bindings | `1a`, `2b` §3 and §4, `3d` §6 | The standard describes two bindings: a contract to its realization, and a protocol to an operation. RI-2 also binds a caller to a principal, a start path to whoever may use it, and a claim to the records that prove it. Each element needs exactly one category (GO-1), and none of the six fits an element that only connects. RI-2 will propose a seventh, *binding*. A binding names what it connects and why the connection can be trusted, and it adds no meaning |
| 21 · A grant for every start | `1a`, `3a` §8, `5a` §6 | Change 19 relies on a *grant*, and the standard does not define one. A grant lets a principal or an event start a run along one declared path, within what governance allows. No run starts without one. A grant to a person or a role also names the facts about its caller that the platform must prove first, and an identification says which facts each way of signing in proves (D173, D174) |
| 22 · The model's own rules | Parts II to VI | About 50 rules of the model restate no requirement. They cover repeated requests, outside changes that may have happened, waiting and late events, roles kept apart, consent, disclosure, duties between members, and stopping a workflow. Each rule gets one answer: a new requirement, a requirement that already covers it, or a place in RI-2's own kinds, since the family requires no particular kind (KV-9) |
| 23 · The model and its terms | `1a`, `1b`, `1c`, `7b` | The model that RI-2 implements becomes the standard's own, as normative text. Its terms go to `1a`, the model and its formulas to `1b`, and its 26 invariants to `1c`, each with a number of its own and a test in `7b`. The examples stay non-normative |

**Change 23 turns the order around, this once.** Everywhere else the standard leads and RI-2 follows.
Here the model leads. Where `v1` and the model disagree, the standard takes the model's meaning, and
`revisions.md` records the change like any other. RI-2 keeps its own choices to itself: its kind codes
and counts, its lanes and file names, and WebAssembly.

**Four words carry two meanings today.** Two are settled:

- *Projection* keeps the standard's meaning. The model says *local copy* for what one member keeps of
  another's record.
- The standard's *capability contract* is the model's *component contract*. A *business capability* is
  what one workflow serves.

The draft compares the two meanings of *authority* and of *closure*, and gives each word one.

The text joins the `v2` draft once the rebaseline ends.
