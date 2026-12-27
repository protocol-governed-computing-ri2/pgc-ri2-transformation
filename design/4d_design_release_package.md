# Design 4d — The Release Package

A release package carries one domain release as a single folder. A person uses the inspector and
a conforming runtime to verify, inspect, and run it. This document defines the package contents, root
member names, build process, and verifier checks.

## 1. What the package holds

**The snapshot holds what runs, the package adds what proves it, and the inspector renders what
people read** (D63).

```text
<release identity>/
├── release.json        the package root
├── snapshots/          the chain of seals, each in the folder its name gives, and names.json
├── requirements/       the domain's dossier, and the ledger template it answers
├── verification/       the run cases, the derivation record and any planted module
├── evidence/           the record of each seal, component check and run
└── attestations/       each runtime the run cases ran on, with what it found
```

- **`snapshots/`** holds the chain from the head back to the genesis. A domain seals three times,
  for policy, behavior and binding, on the platform's genesis, which also seals three times. The
  package holds all six, so the domain runs without files outside the folder. Each sits in the folder
  its name gives (D42), such as `snapshots/signed_federated.0/web_shop/releases/0/binding/`, and
  `snapshots/names.json` binds each name to its identity. As in the store, each artifact and
  component sits once, in its governed unit's folder, under the release that first sealed it (D43, D61). The head, the binding seal, is the snapshot that
  runs. The others prove how the head was reached.
- **`requirements/`** holds the files that the domain's dossier index lists, byte for byte: its
  ledgers, decision log and change requests (D62). Beside them sits the index,
  cut at the release's change request, and the ledger template the ledger answers.
- **`verification/`** holds the domain's run cases and its derivation record, so anyone can rerun
  every case against the head. A run case that plants a defective component needs that component, so
  `verification/planted/` holds each one the build used, beside its case file.
- **`evidence/`** holds the construction record of each of the domain's three seals, the record of
  each component check, and the record of the run cases.

- **`attestations/`** holds one attestation per runtime, named by the SHA-256 of its binary
  (P6). It names the head the runtime ran, the record of the run cases by its determinative digest, and the
  record's result, such as `19_of_19_pass`. A runtime digest stays outside the snapshot, because one
  snapshot runs on many runtimes.

**The requirements stand at the release's change request.** A release for change request `n`
holds the index's files for each change request through `n`, plus the index's other files byte
for byte. It also holds the decision log as it stood at `n`. The log only grows, so it ends with
the last entry at or before change request `n`. The release's identity stays fixed as later change
requests arrive.

**The inspector draws reading views on demand.** `inspect --release <package> --view <identity>...` prints
the view of each artifact of the head, written from its leaf, as `tools/lanes/draw_reading_views.py`
writes it from the same block.

**The package holds only what people wrote and machines produced (RP9).** Operational records,
provider copies and credentials stay outside it: the builder copies only from the dossier, the store
and the evidence, and skips any file whose name starts with a dot, such as a Finder file. Acceptance
and the verifier skip the same files.

## 2. The package root

**`release.json` lists every member by digest (RP5).** It is a canonical JSON mapping, in the form
the snapshot format fixes:

| Field | Holds |
|---|---|
| `format` | `pgc-ri2-release-v0` |
| `domain` | the domain's namespace, such as `web_shop` |
| `name` | the release name, the head's name without its part, such as `web_shop.0@signed_federated.0` |
| `predecessor` | the previous release's identity, or `none` for the first |
| `predecessor_head` | the predecessor's head, only in a later release. The release's own chain passes through it |
| `head` | the identity of the snapshot that runs |
| `members` | one entry per file: `{path, digest}`, sorted by path |
| `changed` | the artifact identities that differ from the predecessor's head (RP14) |

**The release identity is the SHA-256 of the root's canonical bytes.** The folder takes that name.

**An evidence member's digest covers only the record's determinative part (RP6).** A record's
observational part holds the time and the machine, so it differs on every rebuild. The member's
file is named by that digest too. Two builds from the same proposals give the same release identity.

**The builder works out `changed` from two snapshot roots.** It compares each artifact's digest in
the new head with the predecessor's head, and lists each one added, removed or changed. The first
release lists every artifact of its head.

## 3. The builder

**The build packages a domain as its eighth stage.** `--package <dir>` writes the package into
`<dir>/<release identity>/` and prints `release <identity>`:

```text
python3 -I tools/build.py domain <domain folder> --platform <platform folder> --workspace <dir> --package <dir>
```

The build knows each record it caused, because construction and the checks print each one's digest.
It hands them to `tools/release/snapshot_to_package.py`, with the head, and the predecessor release when it
builds a change request (`--change`, `--predecessor`). The builder walks the chain from the head
through each root's `baseline`. Every other file follows from the domain's name. It reads only the
folders it was given, and writes `release.json` last.

## 4. The verifier

**The inspector verifies a package before anyone reads it.** `inspect --release <package>` checks,
in order:

1. **Identity.** The folder's name equals the SHA-256 of `release.json`, and those bytes are
   canonical.
2. **Members.** Each listed member exists, and its digest matches. An evidence member is digested
   on its determinative part.
3. **Totality.** The folder holds exactly the files the root lists.
4. **Snapshots.** Each snapshot the package's `names.json` lists passes acceptance checks 1 to 5.
   The root's `name` is the head's name without its part. The chain from `head` reaches each
   snapshot the package holds, and only those.
5. **Signatures.** On a platform whose profile asks for signed snapshots, each snapshot carries the
   operator's signature, in `snapshots/signatures/`, and one key signed them all. `--trust <public key
   file>` names the key the reader trusts. With none, the verifier prints the key that signed, for the
   reader to compare.
6. **Changed.** A first release lists every artifact of its head. A later release names its
   predecessor's head, which must lie on its own chain. It lists each artifact whose leaf differs
   between the two heads.
7. **Attestations.** The package attests at least one runtime. Each attestation is named by its
   runtime's digest, names the head, and names a record of the run cases that the package holds. That record ran
   against the head and found what the attestation says.
8. **Predecessor.** A later release needs the releases before it beside it, each in a folder named
   by its identity. The verifier verifies the predecessor first, and so the whole chain back to the
   first release. The predecessor releases the same domain, and its head is the one this release
   names. So altering any past release breaks every release after it (P5).

The verifier refuses at the first failure and names the check and the member. It only reads.

**A public copy may withhold the decision logs (RP12).** A decision log holds people's names and
their own words. `tools/release/package_to_public_copy.py` copies a package and removes each
requirement whose header declares a decision log. It lists the removed paths in `withheld.json`
beside the root.

The copy keeps `release.json` byte for byte, so it keeps the release identity. The root still lists
each withheld log by digest, so anyone holding the full package can show that a withheld log is the
one the release names.

The verifier accepts an absent member only when `withheld.json` names it, and only under
`requirements/`. A trace from a public copy still names each question, and says that its
confirmation is withheld.

**The inspector traces an artifact back to the ledger (P4).** `inspect --release <package> --trace
<identity>` verifies the package first. Then it reads the artifact's `provenance` in the head:
- for a domain artifact, each answer by question and digest;
- for a platform artifact, the seed and its items.

For each answer it shows:
- the question's heading in the packaged ledger;
- who confirmed the answer, and how;
- the designer's own words, from the packaged decision log.

It finds the ledger and the decision log by the identity each one's header declares. It refuses an
answer that no decision entry confirms. Every generated domain artifact carries its provenance, the
domain constitution included, which names one answer per rule of O-2.

## 5. What the tests show

`tools/tests/release_cases.py` runs on a package the regression builds:

- **The package verifies and runs from an empty folder.** The test copies the package into a new
  folder, verifies it, and reruns every run case against its head. Every case passes.
- **Verification refuses each altered member.** Each forged copy fails exactly one check:

  | Forged copy | Refused under |
  |---|---|
  | a member's bytes changed | members |
  | a member deleted | members |
  | an evidence record's determinative part changed | members |
  | a file the root does not list | totality |
  | the root's bytes changed | identity |
  | a snapshot of the chain removed, and the root rewritten without it | snapshots |
  | the root rewritten to leave an artifact out of `changed` | changed |

- **Every domain artifact traces to a confirmed answer.** The test traces each artifact of the
  domain in the head.
- **The package attests the runtime that reran it.** The attestation named by the `run-cases`
  binary's digest is in the package. A forged attestation that claims a result its record does not
  hold is refused under `attestations`.
- **A public copy verifies and keeps the identity.** Its trace names each question, with the
  confirmation withheld. A copy that withholds a snapshot file, or that names a log withheld and
  still holds it, is refused under `withheld`.
- **An evidence record's observational part may change.** A copy that changes a record's time still
  verifies.
- **A rebuild reproduces the identity.** A second build of a release into another
  folder gives the same release identity.

## 6. The published identity

**A signed tag publishes each release's identity outside the package (RP11).**
`tools/release/package_to_tag.py <release> <conformance repository>` checks that the folder carries its identity.
It prints one command, `git tag -s release/<domain>/cr-<n>`, whose message holds the release
identity and its predecessor. The owner runs it and signs with their own key. Anyone who rewrites a
past release changes its identity, so the published tag no longer matches.

## 7. Left for later stages

- **A platform's own release.** The platform's chain is its genesis alone. Its package and its own
  change requests wait for the platform to leave development.
- **A second runtime.** The package attests the one runtime it was built with. Another conforming
  runtime adds its own attestation once it exists.
