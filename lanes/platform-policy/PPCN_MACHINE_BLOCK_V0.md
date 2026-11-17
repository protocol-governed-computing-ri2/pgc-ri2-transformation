# PPCN_MACHINE_BLOCK_V0 — Constitution: the machine block

identity: `platform::PPCN_MACHINE_BLOCK_V0`

This constitution governs the one place in each artifact that the platform reads. A person reads the
prose. The platform reads only the machine block. Everything the platform determines about an
artifact comes from that block, so the block must be complete, unambiguous and closed.

| | |
|---|---|
| **Kind** | `PPCN`, constitution |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Machine Block (`2c`) |
| **Applies to** | Every artifact a snapshot admits, in every lane |

## What it holds

**Each artifact has exactly one machine block, and nothing outside it counts.** The title, the prose,
the tables, the filename and the folder determine nothing. A person can rewrite the prose without
changing what the platform does.

**Every machine block has two parts: an envelope and a declaration.** The envelope is the same for
every kind. It carries the identity, the version, the kind and the governance. The declaration
carries what this kind of artifact says, and its kind defines its shape.

**The envelope is closed.** It holds exactly the fields listed in the shape below. No kind can add a
field to it or give one of its fields a new meaning.

**The kind is stated once, in the envelope, and must be registered.** The platform never works out a
kind from a name, a prefix, a folder or the shape of the declaration. A kind missing from the kind
vocabulary `platform::PPKV_V0` is refused.

**Every field has exactly one owner.** An envelope field is owned by this constitution. A declaration
field is owned by the artifact's kind. A field that no one owns is refused. It is never ignored and
never passed through.

## The shape every machine block takes

```text
envelope:
  identity: <namespace>::<IDENTITY>       # declared, never derived
  version: <whole number>                 # declared; a _V0 suffix in the name is only a convention
  kind: <four-letter code>                # the only place the kind is stated
  governance:
    authority: <authority>
    governed_by: genesis | [<identity>, ...]
    proposed_by: <role>
    accepted_by: [<role>, ...]
    externality: <state>                  # only where an acceptance records one
declaration:
  <fields the kind defines>
```

`governed_by: genesis` is allowed only for kinds that constitute the platform at genesis. There, no
earlier snapshot exists to govern them. Every other artifact names what governs it.

## Why the platform needs this

A rule can govern only what the platform can see. If the platform read a heading, a filename or a
second block, a person editing prose or moving a file could change a determination without anyone
accepting the change. One closed block, with every field owned, means each thing the platform
determines comes from a field someone accepted.

The identity rules sit in the identity constitution, `platform::PPCN_IDENTITY_V0`. This constitution
only places identity in the envelope.

## Its invariants

| Invariant | Requirement | Rule |
|---|---|---|
| `platform::PPIV_SINGLE_BLOCK_V0` | MB-1, MB-2 | Each artifact has exactly one machine block, and nothing outside it counts |
| `platform::PPIV_ENVELOPE_CLOSED_V0` | MB-5, MB-11 | The envelope holds exactly its declared fields |
| `platform::PPIV_KIND_DECLARED_V0` | MB-8, MB-9 | Each block states one registered kind, in the envelope |
| `platform::PPIV_ELEMENT_OWNED_V0` | MB-4, MB-11 | Every declaration field is defined by its kind |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_MACHINE_BLOCK_V0
  version: 0
  kind: PPCN
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2c
  applies_to: every_admitted_artifact
  envelope_fields: [identity, version, kind, governance]
  governance_fields: [authority, governed_by, proposed_by, accepted_by, externality]
  kind_registry: platform::PPKV_V0
  invariants:
    - platform::PPIV_SINGLE_BLOCK_V0
    - platform::PPIV_ENVELOPE_CLOSED_V0
    - platform::PPIV_KIND_DECLARED_V0
    - platform::PPIV_ELEMENT_OWNED_V0
```
