# The release package

A release package carries one domain's release as a single folder. A person verifies it, reads it
and runs it with two tools: the inspector and a conforming runtime. This note fixes what the package
holds, how its root names each member, how the build makes it, and what the verifier checks.

## 1. What the package holds

**The snapshot holds what executes, and the package holds what explains it.**

```text
<release identity>/
├── release.json        the package root
├── snapshots/          the chain of seals, one folder per identity
├── requirements/       the domain's dossier, and the ledger template it answers
├── verification/       the run cases, the derivation record and any planted module
├── views/              a reading view of each artifact, written from its machine block
└── evidence/           the record of each seal, component check and run
```

- **`snapshots/`** holds the chain from the head back to the genesis. A domain seals three times,
  for policy, behavior and bindings, on the platform's genesis. The package holds all four, so the
  domain runs with nothing outside the folder. The head, the binding seal, is the snapshot that
  runs. The others prove how the head was reached.
- **`requirements/`** holds the files of the domain's `dossier/` folder byte for byte: its ledger,
  decision log, problem statement and change requests. Beside them sits the ledger template the
  ledger answers.
- **`verification/`** holds the domain's run cases and its derivation record, so anyone can rerun
  every case against the head. A run case that plants a defective module needs that module, so
  `verification/planted/` holds each one the build used, beside its case file.
- **`views/`** holds what `tools/checker/reading_views.py` writes from the domain's three
  proposals.
- **`evidence/`** holds the construction record of each of the domain's three seals, the record of
  each component check, and the record of the run cases.

**The package leaves out operational records, provider copies and credentials (RP9).** The builder
copies nothing from `state/` and no secrets file. It also skips any file whose name starts with a
dot, such as a Finder file. Acceptance and the verifier ignore those too.

## 2. The package root

**`release.json` lists every member by digest (RP5).** It is a canonical JSON mapping, in the form
the snapshot format fixes:

| Field | Holds |
|---|---|
| `format` | `pgc-ri2-release-v0` |
| `system` | the domain's namespace, such as `webmail` |
| `predecessor` | the previous release's identity, or `none` for the first |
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
python3 -I tools/build/build.py domain <domain folder> --platform <platform folder> --workspace <dir> --package <dir>
```

The build knows each record it caused, because construction and the checks print each one's digest.
It hands them to `tools/release/package.py`, with the head. The builder walks the chain from the head
through each root's `baseline`. Every other file follows from the domain's name. It reads no folder
it was not given, and writes `release.json` last.

## 4. The verifier

**The inspector verifies a package before anyone reads it.** `inspect --release <package>` checks,
in order:

1. **Identity.** The folder's name equals the SHA-256 of `release.json`, and those bytes are
   canonical.
2. **Members.** Each listed member exists, and its digest matches. An evidence member is digested
   on its determinative part.
3. **Totality.** The folder holds no file the root leaves out.
4. **Snapshots.** Each snapshot passes acceptance checks 1 to 5. The chain from `head` reaches each
   snapshot the package holds, and only those.
5. **Changed.** A first release lists every artifact of its head. A later release's list waits for
   the release chain.

The verifier refuses at the first failure and names the check and the member. It writes nothing.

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

`tools/tests/release_cases.py` runs on the packages the regression builds for webmail and Collatz:

- **The package verifies and runs from an empty folder.** The test copies the package into a new
  folder, verifies it, and reruns every run case against its head. All 19 webmail cases pass, and
  all 24 Collatz cases, with the planted module from the package.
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
  domain in the head: all 33 of webmail's, and all 14 of Collatz's.
- **An evidence record's observational part may change.** A copy that changes a record's time still
  verifies.
- **A rebuild reproduces the identity.** A second build of webmail into another folder gives the
  same release identity.

## 6. Left for later stages

- **A platform's own release.** The platform's chain is its genesis alone. Its package waits for P5.
- **P5:** each release names its predecessor, and construction refuses a second head (RP7, RP8).
  The verifier then checks `changed` against the predecessor.
- **P6:** the package lists each runtime it was tested on, with its results.
- **RP11 and RP12:** a signed tag publishes the identity, and a public copy may withhold decision logs
  and keep their digests.
