# The release package

A release package carries one system's release as a single folder. A person verifies it, reads it
and runs it with two tools: the inspector and a conforming runtime. This note fixes what the package
holds, how its root names each member, how a builder makes it, and what the verifier checks.

## 1. What the package holds

**The snapshot holds what executes, and the package holds what explains it.** A package for one
system holds five things:

```text
<release identity>/
├── release.json        the package root
├── snapshots/          the sealed snapshots of this release, one folder per identity
├── requirements/       the system's dossier: ledger, decision log, change requests
├── views/              the reading views, written from the machine blocks
└── evidence/           the records about this release's seals and run cases
```

- **`snapshots/`** holds the release's chain of seals. A domain release seals three times, for
  policy, behavior and bindings, so it holds three snapshots. Each snapshot's root names its
  baseline. The chain ends at a baseline from another system, such as the platform's genesis, and
  the package holds that baseline too, so the system runs with nothing outside the folder.
- **`requirements/`** holds the files of the system's `dossier/` folder, byte for byte.
- **`views/`** holds what `reading_views.py` writes from the snapshot's proposals.
- **`evidence/`** holds one construction record per seal and one record per run case.

**The package leaves out operational records, provider copies and credentials (RP9).** The builder
copies nothing from `state/`, and nothing from a secrets file.

## 2. The package root

**`release.json` lists every member by digest (RP5).** It is a canonical JSON mapping, in the form
the snapshot format fixes:

| Field | Holds |
|---|---|
| `format` | `pgc-ri2-release-v0` |
| `system` | the system's namespace, such as `webmail` |
| `predecessor` | the previous release's identity, or `none` for the first |
| `head` | the identity of the last snapshot in the chain, the one that runs |
| `members` | one entry per file: `{path, digest}`, sorted by path |
| `changed` | the artifact identities that differ from the predecessor's head (RP14) |

**The release identity is the SHA-256 of the root's canonical bytes.** The folder takes that name.

**An evidence member's digest covers only the record's determinative part (RP6).** A record's
observational part holds the time and the machine, so it differs on every rebuild. The verifier
digests the determinative part of each evidence file. A rebuild from the same proposals then gives
the same release identity.

**The builder works out `changed` from two snapshot roots.** It compares each leaf's digest in the
new head with the predecessor's head, and lists each artifact added, removed or changed. The first
release lists every artifact.

## 3. The builder

**A tool builds the package from named inputs.** It reads no folder it was not given.

```text
python3 -I tools/release/package.py <system folder> <head snapshot> --snapshots <dir>
    --evidence <dir> --predecessor <release identity or none> --out <dir>
```

The builder walks the chain from the head through each root's `baseline` until it reaches a
snapshot of another system. It asks the inspector's `determinations_about` read for each seal's
records, rather than searching `evidence/`. It takes the run case records from the system's
`verification/` run. It writes the members, then writes `release.json` last.

## 4. The verifier

**The inspector verifies a package before it reads one.** `inspect --release <package>` checks, in
order:

1. The folder's name equals the SHA-256 of `release.json`'s bytes, and those bytes are canonical.
2. Each listed member exists, and its digest matches. An evidence member is digested on its
   determinative part.
3. The folder holds no file the root leaves out.
4. Each snapshot in `snapshots/` passes acceptance checks 1 to 5, and the chain from `head` reaches
   each of them.
5. `changed` equals the list the verifier works out from the head and the predecessor's head. The
   first release skips this check until P5 brings the chain.

The verifier refuses at the first failure and names the member and the check. It writes nothing.

## 5. Accepted when

- **A package verifies and runs from an empty folder.** A test copies the package into a new folder,
  verifies it, and reruns every run case against its head with a fresh `state/` folder. Each case
  passes.
- **Verification refuses any altered member.** A test makes four forged copies: one edits a member,
  one deletes a member, one adds an unlisted file and one edits `release.json`. The verifier refuses
  each one and names what it found.
- **A rebuild reproduces the identity.** Building the same release twice gives the same name.

## 6. Left for later stages

- **P4:** the inspector traces an artifact back to its ledger question.
- **P5:** each release names its predecessor, and construction refuses a second head (RP7, RP8).
  The verifier checks `changed` against the predecessor.
- **P6:** the package lists each runtime it was tested on, with its results.
- **RP11 and RP12:** a signed tag publishes the identity, and a public copy may withhold decision logs
  and keep their digests.
